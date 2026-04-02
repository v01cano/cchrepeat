from __future__ import annotations

import os
from pathlib import Path
from typing import Dict, Tuple
import re
import time

from neo4j import GraphDatabase, Driver
from neo4j.exceptions import Neo4jError

# 判定什么样的neo4j dbname是不合法的
SAFE_NEO4J_DBNAME_REGEX = r'[^A-Za-z0-9\-]'
# 不合法的字符替换为哪个字符
NEO4J_REGEX_REPLACE_CHAR = '-'

# REQUIRED_ENV_KEYS = ("NEO4J_URI", "NEO4J_USER", "NEO4J_PASSWORD")


# def _parse_env_file(env_path: Path) -> Dict[str, str]:
#     """Minimal .env parser that supports KEY=VALUE pairs and ignores comments."""

#     if not env_path.exists():
#         raise FileNotFoundError(f"Missing .env file at {env_path}")

#     parsed: Dict[str, str] = {}
#     for raw_line in env_path.read_text(encoding="utf-8").splitlines():
#         line = raw_line.strip()
#         if not line or line.startswith("#"):
#             continue
#         if "=" not in line:
#             continue
#         key, value = line.split("=", 1)
#         parsed[key.strip()] = value.strip()
#     return parsed


# def load_env_settings(env_file: str = ".env") -> Dict[str, str]:
#     """Load Neo4j connection settings from .env and inject them into os.environ."""

#     env_path = Path(env_file)
#     parsed = _parse_env_file(env_path)

#     missing = [key for key in REQUIRED_ENV_KEYS if key not in parsed]
#     if missing:
#         raise KeyError(f"Missing required keys in {env_file}: {', '.join(missing)}")

#     for key in REQUIRED_ENV_KEYS:
#         os.environ.setdefault(key, parsed[key])
#     return {key: parsed[key] for key in REQUIRED_ENV_KEYS}


# def create_neo4j_driver(env_file: str = ".env") -> Tuple[Driver, str]:
#     """Create a Neo4j driver using credentials stored in env_file."""

#     cfg = load_env_settings(env_file)
#     driver = GraphDatabase.driver(cfg["NEO4J_URI"], auth=(cfg["NEO4J_USER"], cfg["NEO4J_PASSWORD"]))
#     return driver


# 确保neo4j数据库存在
def ensure_database_exists(driver, database_name: str, allow_create: bool, wait_seconds: int = 15) -> bool:
    safe_dbname = re.sub(SAFE_NEO4J_DBNAME_REGEX, NEO4J_REGEX_REPLACE_CHAR, database_name)
    if not safe_dbname or not safe_dbname[0].isalpha():
        raise RuntimeError(f"Failed to create or ensure Neo4j database '{database_name}' exist: db name illegal.")
    try:
        with driver.session(database="system") as session:
            rec = session.run(
                "SHOW DATABASES YIELD name WHERE name = $db RETURN name",
                db=database_name,
            ).single()
            if rec:
                return

            if not allow_create:
                raise RuntimeError(f"Database '{database_name}' does not exist and creation is not allowed.")

            print(f'Creating neo4j database {database_name} ...')
            session.run(f"CREATE DATABASE `{database_name}`")

            # 等待数据库上线
            deadline = time.time() + wait_seconds
            while time.time() < deadline:
                status = session.run(
                    "SHOW DATABASES YIELD name, currentStatus "
                    "WHERE name = $db RETURN currentStatus",
                    db=database_name,
                ).single()
                if status and str(status["currentStatus"]).lower() == "online":
                    return
    except Neo4jError as exc:
        driver.close()
        raise RuntimeError(f"Failed to create or ensure Neo4j database '{database_name}' exist: {exc}") from exc
        


def create_neo4j_driver(neo4j_cfg: list, dataset_name: str, allow_create: bool = False, db_suffix: str = "") -> Tuple[Driver, str]:
    """Create a Neo4j driver using credentials, judge database name and replace its invalid characters, create database when necessary."""
    driver = GraphDatabase.driver(neo4j_cfg["NEO4J_URI"], auth=(neo4j_cfg["NEO4J_USER"], neo4j_cfg["NEO4J_PASSWORD"]))
    database_name = dataset_name + db_suffix
    # ensure database name legal
    database_name = re.sub(SAFE_NEO4J_DBNAME_REGEX, NEO4J_REGEX_REPLACE_CHAR, database_name)
    # Neo4j database names are case-sensitive, normalize to lowercase
    database_name = database_name.lower()
    ensure_database_exists(driver, database_name, allow_create)

    return driver, database_name