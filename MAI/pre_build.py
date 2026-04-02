"""
Build node embeddings file from individual graph embedding files.

Reads .pt files from ROOT_PATH/embedding/{dataset}.embedding/ directory,
merges them according to train_days specified in config.py, and creates
a node_embeddings.pkl file for FAISS similarity search.

Also provides functionality to load CSV alerts into PostgreSQL database.
"""

import argparse
import csv
import logging
import os
import pickle
import sys
from pathlib import Path
from typing import Dict, List, Any, Optional


import torch

import psycopg2
from psycopg2 import sql

from config import DATASET_DEFAULT_CONFIG


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger(__name__)


def load_env_file(path: str = ".env") -> None:
    """Load environment variables from .env file."""
    env_path = Path(path)
    if not env_path.exists():
        logger.warning(f".env file not found at {path}")
        return
    
    with env_path.open("r", encoding="utf-8") as handle:
        for line in handle:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            key = key.strip()
            value = value.strip()
            # Only set if not already set
            if key and not os.getenv(key):
                os.environ[key] = value
    
    logger.info("Loaded environment variables from .env file")


def load_pt_file(file_path: Path) -> Dict[str, Any]:
    """
    Load a single .pt file containing graph embeddings.
    
    Expected structure:
    {
        'graph_name': str,
        'nodes': [
            {
                'node_uuid': str,
                'node_type': str,
                'label': str,
                'embedding': tensor/list
            },
            ...
        ],
        'metadata': {...}
    }
    """
    if torch is None:
        raise RuntimeError("PyTorch is required to load .pt files. Install it with 'pip install torch'.")
    
    try:
        data = torch.load(file_path, map_location='cpu')
        logger.info(f"Loaded {file_path.name}: {len(data.get('nodes', []))} nodes")
        return data
    except Exception as exc:
        logger.error(f"Failed to load {file_path}: {exc}")
        return {}


def extract_embeddings_from_pt(pt_data: Dict[str, Any]) -> Dict[str, List[float]]:
    """
    Extract node_uuid -> embedding mapping from a loaded .pt file.
    
    Args:
        pt_data: Dictionary loaded from .pt file
        
    Returns:
        Dictionary mapping node_uuid to embedding vector (as list of floats)
    """
    embeddings = {}
    nodes = pt_data.get('nodes', [])
    
    for node in nodes:
        node_uuid = node.get('node_uuid')
        embedding = node.get('embedding')
        
        if not node_uuid:
            logger.warning("Skipping node without node_uuid")
            continue
            
        if embedding is None:
            logger.warning(f"Skipping node {node_uuid} without embedding")
            continue
        
        # Convert tensor to list if needed
        if torch is not None and torch.is_tensor(embedding):
            embedding = embedding.cpu().numpy().tolist()
        elif hasattr(embedding, 'tolist'):  # numpy array
            embedding = embedding.tolist()
        elif not isinstance(embedding, list):
            logger.warning(f"Unexpected embedding type for {node_uuid}: {type(embedding)}")
            continue
        
        embeddings[node_uuid] = embedding
    
    return embeddings


def build_embeddings(
    dataset: str,
    root_path: str = "./",
    output_path: str = None,
    force_days: List[int] = None,
) -> str:
    """
    Build node_embeddings.pkl from individual graph .pt files.
    
    Args:
        dataset: Dataset name (e.g., 'theia_e3')
        root_path: Root path where embedding folder is located
        output_path: Output path for node_embeddings.pkl (default: result/{dataset}/node_embeddings.pkl)
        force_days: Force specific days instead of using train_days from config
        
    Returns:
        Path to the created node_embeddings.pkl file
    """
    # Determine which days to load
    if force_days is not None:
        days = force_days
        logger.info(f"Using forced days: {days}")
    elif dataset in DATASET_DEFAULT_CONFIG:
        days = DATASET_DEFAULT_CONFIG[dataset].get('train_days', [])
        logger.info(f"Using train_days from config for {dataset}: {days}")
    else:
        logger.error(f"Dataset '{dataset}' not found in DATASET_DEFAULT_CONFIG and no forced days provided")
        return ""
    
    if not days:
        logger.error("No days specified to process")
        return ""
    
    # Construct embedding directory path
    root = Path(root_path)
    embedding_dir = root / "embedding" / f"{dataset}.embedding"
    
    if not embedding_dir.exists():
        logger.error(f"Embedding directory not found: {embedding_dir}")
        return ""
    
    logger.info(f"Reading embeddings from: {embedding_dir}")
    
    # Merge embeddings from all specified days
    merged_embeddings: Dict[str, List[float]] = {}
    loaded_files = 0
    
    for day in days:
        pt_file = embedding_dir / f"graph_{day}.pt"
        
        if not pt_file.exists():
            logger.warning(f"File not found (skipping): {pt_file}")
            continue
        
        pt_data = load_pt_file(pt_file)
        if not pt_data:
            continue
        
        day_embeddings = extract_embeddings_from_pt(pt_data)
        
        # Merge embeddings (later files overwrite earlier ones if same node_uuid)
        for node_uuid, embedding in day_embeddings.items():
            if node_uuid in merged_embeddings:
                logger.debug(f"Overwriting embedding for {node_uuid} from graph_{day}")
            merged_embeddings[node_uuid] = embedding
        
        loaded_files += 1
        logger.info(f"Merged {len(day_embeddings)} embeddings from graph_{day}.pt (total: {len(merged_embeddings)})")
    
    if not merged_embeddings:
        logger.error("No embeddings were loaded from any file")
        return ""
    
    logger.info(f"Successfully loaded {loaded_files} files with {len(merged_embeddings)} unique node embeddings")
    
    # Determine output path
    if output_path is None:
        output_path = f"result/{dataset}/node_embeddings.pkl"
    
    output_file = Path(output_path)
    output_file.parent.mkdir(parents=True, exist_ok=True)
    
    # Save merged embeddings as pickle
    with output_file.open('wb') as f:
        pickle.dump(merged_embeddings, f)
    
    logger.info(f"Saved node embeddings to: {output_file}")
    logger.info(f"Total nodes: {len(merged_embeddings)}")
    
    # Show sample embedding dimensions
    if merged_embeddings:
        sample_uuid = next(iter(merged_embeddings))
        sample_embedding = merged_embeddings[sample_uuid]
        logger.info(f"Embedding dimension: {len(sample_embedding)}")
    
    return str(output_file)


def get_postgres_connection(database: str = None, auto_create_db: bool = False):
    """
    Create a PostgreSQL connection using credentials from environment variables.
    
    Args:
        database: Database name to connect to. If None, uses pg_database from env.
        auto_create_db: If True, create the database if it doesn't exist.
    """
    if psycopg2 is None:
        logger.error("psycopg2 is not installed; cannot connect to PostgreSQL.")
        return None

    user = os.getenv("pg_user") or os.getenv("PG_USER")
    password = os.getenv("pg_password") or os.getenv("PG_PASSWORD")
    host = os.getenv("pg_host") or os.getenv("PG_HOST")
    port = os.getenv("pg_port") or os.getenv("PG_PORT")
    target_database = database or os.getenv("pg_database") or os.getenv("PG_DATABASE")

    missing = []
    if not user:
        missing.append("pg_user")
    if not password:
        missing.append("pg_password")
    if not host:
        missing.append("pg_host")
    if not port:
        missing.append("pg_port")
    if not target_database:
        missing.append("pg_database")
    
    if missing:
        logger.error("Missing PostgreSQL credentials: %s", ", ".join(missing))
        return None

    try:
        return psycopg2.connect(
            user=user,
            password=password,
            host=host,
            port=port,
            dbname=target_database,
        )
    except psycopg2.OperationalError as exc:
        if auto_create_db and "database" in str(exc) and "does not exist" in str(exc):
            logger.info(f"Database '{target_database}' does not exist. Creating it...")
            # Connect to default 'postgres' database to create the target database
            try:
                conn = psycopg2.connect(
                    user=user,
                    password=password,
                    host=host,
                    port=port,
                    dbname='postgres',  # Connect to default database
                )
                conn.autocommit = True
                cursor = conn.cursor()
                # Create the database
                cursor.execute(sql.SQL("CREATE DATABASE {}").format(sql.Identifier(target_database)))
                cursor.close()
                conn.close()
                logger.info(f"Successfully created database '{target_database}'")
                
                # Now connect to the newly created database
                return psycopg2.connect(
                    user=user,
                    password=password,
                    host=host,
                    port=port,
                    dbname=target_database,
                )
            except Exception as create_exc:
                logger.error(f"Failed to create database '{target_database}': {create_exc}")
                return None
        else:
            logger.error("Failed to connect to PostgreSQL: %s", exc)
            return None
    except Exception as exc:
        logger.error("Failed to connect to PostgreSQL: %s", exc)
        return None


def ensure_alert_table_exists(connection, table_name: str = "alert") -> bool:
    """
    Ensure the alert table exists in the database. Create it if it doesn't.
    
    Args:
        connection: PostgreSQL connection
        table_name: Name of the table to create
        
    Returns:
        True if table exists or was created successfully, False otherwise
    """
    try:
        with connection.cursor() as cursor:
            # Check if table exists
            cursor.execute(
                """
                SELECT EXISTS (
                    SELECT FROM information_schema.tables 
                    WHERE table_name = %s
                )
                """,
                (table_name,)
            )
            exists = cursor.fetchone()[0]
            
            if exists:
                logger.info(f"Table '{table_name}' already exists")
                return True
            
            # Create the table
            logger.info(f"Creating table '{table_name}'...")
            create_table_sql = sql.SQL(
                """
                CREATE TABLE {table} (
                    id SERIAL PRIMARY KEY,
                    graph_name VARCHAR(100) NOT NULL,
                    node_uuid VARCHAR(200) NOT NULL,
                    node_type VARCHAR(50),
                    label TEXT,
                    result VARCHAR(50),
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    UNIQUE(graph_name, node_uuid)
                )
                """
            ).format(table=sql.Identifier(table_name))
            
            cursor.execute(create_table_sql)
            
            # Create index for faster queries
            cursor.execute(
                sql.SQL("CREATE INDEX {idx} ON {table} (graph_name)").format(
                    idx=sql.Identifier(f"idx_{table_name}_graph_name"),
                    table=sql.Identifier(table_name)
                )
            )
            
            connection.commit()
            logger.info(f"Successfully created table '{table_name}' with indexes")
            return True
            
    except Exception as exc:
        logger.error(f"Failed to create table '{table_name}': {exc}")
        connection.rollback()
        return False


def load_alerts_to_postgres(
    dataset: str,
    csv_path: str = None,
    table_name: str = "alert",
    clear_existing: bool = False,
) -> int:
    """
    Load subject alerts from CSV into PostgreSQL database.
    
    Args:
        dataset: Dataset name (e.g., 'theia_e3')
        csv_path: Path to CSV file (default: result/{dataset}/graph_detection_anomaly.csv)
        table_name: Target table name in PostgreSQL (default: 'alert')
        clear_existing: If True, delete existing records for this dataset before inserting
        
    Returns:
        Number of records inserted
    """
    if psycopg2 is None or sql is None:
        logger.error("psycopg2 is not installed. Install it with 'pip install psycopg2-binary'")
        return 0
    
    # Determine CSV path
    if csv_path is None:
        csv_path = f"result/{dataset}/graph_detection_anomaly.csv"
    
    csv_file = Path(csv_path)
    if not csv_file.exists():
        logger.error(f"CSV file not found: {csv_file}")
        return 0
    
    logger.info(f"Reading alerts from: {csv_file}")
    
    # Read CSV file
    alerts = []
    with csv_file.open('r', encoding='utf-8', newline='') as f:
        reader = csv.DictReader(f)
        for row in reader:
            # Only process subject type nodes
            if row.get('node_type', '').strip().lower() == 'subject':
                alerts.append({
                    'graph_name': row.get('graph_name', '').strip(),
                    'node_uuid': row.get('node_uuid', '').strip(),
                    'node_type': row.get('node_type', '').strip(),
                    'label': row.get('label', '').strip(),
                    'result': row.get('result', '').strip(),
                })
    
    if not alerts:
        logger.warning("No subject alerts found in CSV file")
        return 0
    
    logger.info(f"Found {len(alerts)} subject alerts in CSV")
    
    # Connect to PostgreSQL with auto-create database
    connection = get_postgres_connection(auto_create_db=True)
    if not connection:
        logger.error("Failed to connect to PostgreSQL")
        return 0
    
    # Ensure the alert table exists
    if not ensure_alert_table_exists(connection, table_name):
        logger.error(f"Failed to ensure table '{table_name}' exists")
        connection.close()
        return 0
    
    inserted = 0
    
    try:
        with connection:
            with connection.cursor() as cursor:
                # Optionally clear existing records for this dataset
                if clear_existing:
                    # Extract unique graph names from alerts
                    graph_names = set(alert['graph_name'] for alert in alerts if alert['graph_name'])
                    if graph_names:
                        delete_sql = sql.SQL(
                            "DELETE FROM {table} WHERE graph_name = ANY(%s)"
                        ).format(table=sql.Identifier(table_name))
                        cursor.execute(delete_sql, (list(graph_names),))
                        deleted = cursor.rowcount
                        logger.info(f"Deleted {deleted} existing records for graphs: {graph_names}")
                
                # Insert new records
                insert_sql = sql.SQL(
                    """
                    INSERT INTO {table} (graph_name, node_uuid, node_type, label, result)
                    VALUES (%s, %s, %s, %s, %s)
                    ON CONFLICT (graph_name, node_uuid) DO UPDATE
                    SET node_type = EXCLUDED.node_type,
                        label = EXCLUDED.label,
                        result = EXCLUDED.result
                    """
                ).format(table=sql.Identifier(table_name))
                
                for alert in alerts:
                    try:
                        cursor.execute(
                            insert_sql,
                            (
                                alert['graph_name'],
                                alert['node_uuid'],
                                alert['node_type'],
                                alert['label'],
                                alert['result'],
                            )
                        )
                        inserted += cursor.rowcount
                    except Exception as exc:
                        logger.warning(f"Failed to insert alert {alert['graph_name']}/{alert['node_uuid']}: {exc}")
                        continue
                
                connection.commit()
                logger.info(f"Successfully inserted/updated {inserted} alert records")
    
    except Exception as exc:
        logger.error(f"Failed to load alerts to PostgreSQL: {exc}")
        connection.rollback()
    finally:
        connection.close()
    
    return inserted


def main():
    # Load environment variables from .env file first
    load_env_file()
    
    parser = argparse.ArgumentParser(
        description="Build node embeddings file from individual graph embedding files and/or load alerts to PostgreSQL."
    )
    
    # Subcommands
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # Build embeddings command
    build_parser = subparsers.add_parser('build-embeddings', help='Build node embeddings from .pt files')
    build_parser.add_argument(
        "--dataset",
        required=True,
        help="Dataset name (e.g., 'theia_e3', 'cadets_e3')",
    )
    build_parser.add_argument(
        "--root-path",
        default="./",
        help="Root path where embedding folder is located (default: ./)",
    )
    build_parser.add_argument(
        "--output",
        default=None,
        help="Output path for node_embeddings.pkl (default: result/{dataset}/node_embeddings.pkl)",
    )
    build_parser.add_argument(
        "--days",
        type=int,
        nargs='+',
        default=None,
        help="Force specific days instead of using train_days from config (e.g., --days 2 3 4 5)",
    )
    
    # Load alerts command
    load_parser = subparsers.add_parser('load-alerts', help='Load subject alerts from CSV to PostgreSQL')
    load_parser.add_argument(
        "--dataset",
        required=True,
        help="Dataset name (e.g., 'theia_e3')",
    )
    load_parser.add_argument(
        "--csv",
        default=None,
        help="Path to CSV file (default: result/{dataset}/graph_detection_anomaly.csv)",
    )
    load_parser.add_argument(
        "--table",
        default="alert",
        help="Target PostgreSQL table name (default: alert)",
    )
    load_parser.add_argument(
        "--clear",
        action="store_true",
        help="Clear existing records for this dataset before inserting",
    )
    
    # All-in-one command
    all_parser = subparsers.add_parser('all', help='Build embeddings and load alerts in one go')
    all_parser.add_argument(
        "--dataset",
        required=True,
        help="Dataset name (e.g., 'theia_e3')",
    )
    all_parser.add_argument(
        "--root-path",
        default="./",
        help="Root path where embedding folder is located (default: ./)",
    )
    all_parser.add_argument(
        "--days",
        type=int,
        nargs='+',
        default=None,
        help="Force specific days for embeddings (e.g., --days 2 3 4 5)",
    )
    all_parser.add_argument(
        "--clear",
        action="store_true",
        help="Clear existing alert records before inserting",
    )
    
    args = parser.parse_args()
    
    # Check if a command was provided
    if not args.command:
        parser.print_help()
        sys.exit(1)
    
    # Execute the appropriate command
    if args.command == 'build-embeddings':
        output_file = build_embeddings(
            dataset=args.dataset,
            root_path=args.root_path,
            output_path=args.output,
            force_days=args.days,
        )
        
        if output_file:
            print(f"\n✓ Successfully created: {output_file}")
            sys.exit(0)
        else:
            print("\n✗ Failed to create embeddings file")
            sys.exit(1)
    
    elif args.command == 'load-alerts':
        count = load_alerts_to_postgres(
            dataset=args.dataset,
            csv_path=args.csv,
            table_name=args.table,
            clear_existing=args.clear,
        )
        
        if count > 0:
            print(f"\n✓ Successfully loaded {count} subject alerts to PostgreSQL")
            sys.exit(0)
        else:
            print("\n✗ Failed to load alerts")
            sys.exit(1)
    
    elif args.command == 'all':
        # First build embeddings
        print("=" * 60)
        print("Step 1: Building embeddings...")
        print("=" * 60)
        output_file = build_embeddings(
            dataset=args.dataset,
            root_path=args.root_path,
            output_path=None,
            force_days=args.days,
        )
        
        if not output_file:
            print("\n✗ Failed to create embeddings file")
            sys.exit(1)
        
        print(f"✓ Embeddings created: {output_file}\n")
        
        # Then load alerts
        print("=" * 60)
        print("Step 2: Loading alerts to PostgreSQL...")
        print("=" * 60)
        count = load_alerts_to_postgres(
            dataset=args.dataset,
            csv_path=None,
            table_name="alert",
            clear_existing=args.clear,
        )
        
        if count > 0:
            print(f"\n{'=' * 60}")
            print("✓ All tasks completed successfully!")
            print(f"  - Embeddings: {output_file}")
            print(f"  - Alerts loaded: {count} records")
            print("=" * 60)
            sys.exit(0)
        else:
            print("\n✗ Failed to load alerts")
            sys.exit(1)


if __name__ == "__main__":
    main()
