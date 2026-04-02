## Graph graph_6 – IOC Data-Loss / Telemetry-Gap Campaign

### 1. Executive Summary

- Multiple entities were promoted to **confirmed IOCs by the “leader” source** but now have **no surviving node record, edges, or events** in `graph_6`.
- All observable IOCs are **subject-type placeholders** with abnormal labels (e.g., `None links`, `None vUgefal`), strongly suggesting **ingestion gaps, pruning, or potential telemetry tampering** rather than a fully reconstructable attack chain.
- Kill-chain placement is largely **inferred** from narrative context:
  - Several IOCs are assessed as **Reconnaissance** (short-lived or pruned early-stage activity).
  - One IOC is associated with **Command and Control** (post-compromise foothold that has gone dark).
  - Others remain **Unknown / unplaced** due to missing telemetry.
- There is **no direct event-level evidence** (process, file, network, auth) remaining in the graph; the primary risk signal is the **systematic disappearance** of confirmed IOCs from the investigative datastore.
- Recommended priority is to **rebuild missing context from external logs, historical graph snapshots, and ingestion/audit logs**, and to treat referenced hosts/accounts as potentially impacted until cleared.

---

### 2. Timeline & Kill-Chain Mapping

Because all IOCs are missing from the live graph and have no timestamps, the timeline is **logical/phase-based** rather than time-based.

#### Reconnaissance Phase

Likely early-stage probing, enumeration, or short-lived agents whose artifacts were removed or never fully ingested.

- **C413D852-39AD-11E8-BF66-D9AA8AFF4A69 (None links)**  
  - Narrative: Transient node, now removed/obscured; pattern aligned with recon actor that purged traces.  
  - Analyst determination: ANOMALY.  
  - Rationale: Confirmed IOC with zero graph context; described as consistent with reconnaissance and log pruning.

- **45D0AB76-39AD-11E8-BF66-D9AA8AFF4A69 (None links)**  
  - Narrative: Confirmed IOC, now orphaned; explicitly interpreted as recon-stage subject (probing/discovery, then cleanup).  
  - Analyst determination: ANOMALY.  
  - Rationale: Confirmed IOC + missing node + upstream story pointing to reconnaissance.

- **6146F4D0-39AD-11E8-BF66-D9AA8AFF4A69 (None links)**  
  - Narrative: Confirmed IOC, no longer present; safest interpretation is earlier-stage activity such as recon/initial staging.  
  - Analyst determination: ANOMALY.  
  - Rationale: Leader-confirmed malicious + absent graph telemetry; story aligns with early kill-chain.

- **516267F2-39AD-11E8-BF66-D9AA8AFF4A69 (None links)**  
  - Narrative: Confirmed IOC whose node and edges disappeared; interpreted as early-stage malicious subject, likely recon/tooling setup.  
  - Analyst determination: ANOMALY.

- **D3822AFC-39AF-11E8-BF66-D9AA8AFF4A69 (None vUgefal)**  
  - Narrative: Confirmed IOC with random-like label; described as tied to prior malicious reconnaissance, with all context stripped.  
  - Analyst determination: ANOMALY.

#### Command and Control Phase

Evidence for C2 is inferential and based on the leader’s rationale rather than surviving edges.

- **DED1A465-39AD-11E8-BF66-D9AA8AFF4A69 (None links)**  
  - Narrative: Confirmed IOC, previously tied to post-compromise activity; now missing, consistent with purged C2 or actions-on-objectives.  
  - IOC Catalog explicitly tags reason as **Command and Control**.  
  - Analyst determination: ANOMALY.

#### Unspecified / Unknown Phase

These IOCs are confirmed malicious by the leader but cannot be placed in the kill chain given current data.

- **6158B2CA-39AD-11E8-BF66-D9AA8AFF4A69 (None links)** – Confirmed IOC, no remaining properties; reason: Unknown.  
- **66720642-39AD-11E8-BF66-D9AA8AFF4A69 (None links)** – Confirmed IOC, missing node; reason: Unknown / Insufficient Data.  
- **58959643-39AD-11E8-BF66-D9AA8AFF4A69 (None links)** – Confirmed IOC, missing node; reason: Unknown.  
- **51544E3C-39AD-11E8-BF66-D9AA8AFF4A69 (None links)** – Confirmed IOC, missing node; reason: Unknown.  
- **5D2E78BD-39AD-11E8-BF66-D9AA8AFF4A69 (None links)** – Confirmed IOC, missing node; reason: Unknown.  
- **4C2CB21A-39AD-11E8-BF66-D9AA8AFF4A69 (None links)** – Confirmed IOC, unknown phase (likely earlier stage such as Initial Access / Execution per narrative).  
- **6663A225-39AD-11E8-BF66-D9AA8AFF4A69 (None links)** – Confirmed IOC, missing node; reason: Unknown (data loss).

Benign/Non-IOC anomaly references (e.g., FD151564-..., 4C3D2E47-..., etc.) are considered **data-quality issues only** and excluded from the attack flow.

---

### 3. IOC Analysis Table

> Only confirmed leader IOCs from the IOC Catalog are listed; all are in `graph_6` and currently have **no surviving graph node**.

| Node UUID | Label | Event (Condensed) | Phase / Reason | Related IOC | Key Evidence / Rationale |
| --- | --- | --- | --- | --- | --- |
| 6158B2CA-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Flagged as confirmed IOC; subject node missing; no graph data or activity. | Unknown (insufficient data) | – | Leader designates as IOC; `node_metadata` returns 0 rows; treated as malicious but with fully missing telemetry. |
| 66720642-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Confirmed IOC; no node, edges, or temporal events; orphaned reference. | Unknown / Insufficient Data | – | Alert/IOC exists; Neo4j has no node; indicates ingestion gap or deletion; no behavior to classify. |
| 58959643-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Confirmed IOC, but subject node absent; no temporal or neighbor context. | Unknown (insufficient data to map to kill-chain) | – | Analyst queries show 0 rows; anomalous label `None links` with no benign peers; complete loss of structure. |
| 51544E3C-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Confirmed IOC; node flagged as malicious but has no retrievable properties or relationships. | Unknown (insufficient data) | – | Leader-confirmed; Neo4j node missing; upstream narratives indicate dangling IOC with no edges. |
| 45FBA95D-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Referenced as malicious; no visible events or relationships in `graph_6`. | Unknown (insufficient data) | – | Alert references missing node; label has no benign peers; considered structural anomaly with unknown phase. |
| 6663A225-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Referenced as malicious; behavior and relationships missing; appears lost due to data loss. | Unknown (data loss – cannot place) | – | Cypher lookup returns 0 rows; non-standard label; narrative explicitly ties to data loss preventing kill-chain placement. |
| D3822AFC-39AF-11E8-BF66-D9AA8AFF4A69 | None vUgefal | Confirmed IOC placeholder; no telemetry; likely tied to prior malicious recon. | Reconnaissance | – | Random-looking label, no benign peers; IOC catalog and narrative explicitly map to recon with missing context. |
| 5D2E78BD-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Confirmed IOC exists in investigation graph conceptually, but system record/relationships are missing. | Unknown (insufficient evidence) | – | Subject-type IOC; no node_metadata record; leader-confirmed but fully unbacked by graph telemetry. |
| C413D852-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Appears to have existed only transiently and been removed/obscured; pattern consistent with recon then cleanup. | Reconnaissance | – | Narrative: transient subject with erased traces; analyst determination: ANOMALY; catalog reason: Reconnaissance. |
| 45D0AB76-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Orphaned/deleted entity; suggests deliberate cleanup or data loss around past recon. | Reconnaissance | – | Missing node; non-standard label; narrative explicitly classifies as recon-stage subject. |
| 4C2CB21A-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Confirmed IOC; no record, activity, or relationships; likely earlier-stage node. | Unknown (likely Initial Access / Execution) | – | Catalog: “likely earlier kill-chain stage such as Initial Access or Execution”; analyst: anomaly, missing node. |
| 6146F4D0-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Previously malicious subject now missing; suggests tampering or loss of historical telemetry. | Reconnaissance | – | Confirmed IOC; orphaned reference; narrative: safest classification is recon given early-stage pattern and data loss. |
| 516267F2-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Confirmed IOC; node & edges removed; data corruption or pruning suspected; likely early-stage subject. | Reconnaissance | – | Leader-confirmed, no node, unusual label; narrative: probably early recon/tooling with removed context. |
| DED1A465-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Previously confirmed malicious subject, now orphaned/removed; suggests erased C2 or post-compromise activity. | Command and Control | – | Catalog reason explicitly C2; missing node despite IOC; narrative ties to C2/Actions on Objectives with purged artifacts. |

---

### 4. Campaign Diagram (Mermaid)

> The underlying graph has no concrete process/file/IP nodes; this diagram is a **logical abstraction** of how the leader-classified IOCs likely fit into a generic attack flow, focusing on recon vs C2 roles.

```mermaid
graph TD
  classDef recon fill=#fff2cc,stroke=#d6b656,stroke-width=1px;
  classDef c2 fill=#f8cecc,stroke=#b85450,stroke-width=1px;
  classDef unknown fill=#ddebf7,stroke=#4f81bd,stroke-width=1px;
  classDef infra fill=#e2efda,stroke=#76933c,stroke-width=1px;

  Attacker[Attacker<br>external]:::infra
  Recon_A[Recon IOC<br>C413D852-...]:::recon
  Recon_B[Recon IOC<br>45D0AB76-...]:::recon
  Recon_C[Recon IOC<br>6146F4D0-...]:::recon
  Recon_D[Recon IOC<br>516267F2-...]:::recon
  Recon_E[Recon IOC<br>D3822AFC-...]:::recon
  InitExec[Early Stage IOC<br>4C2CB21A-...]:::unknown
  C2_Subj[C2 IOC<br>DED1A465-...]:::c2
  Unknown1[Missing IOC<br>6158B2CA-...]:::unknown
  Unknown2[Missing IOC<br>66720642-...]:::unknown
  Unknown3[Missing IOC<br>58959643-...]:::unknown
  Unknown4[Missing IOC<br>51544E3C-...]:::unknown
  Unknown5[Missing IOC<br>5D2E78BD-...]:::unknown
  Unknown6[Missing IOC<br>6663A225-...]:::unknown

  Attacker -->|Scanning / probing| Recon_A
  Attacker -->|Enumeration| Recon_B
  Attacker -->|Short-lived agent| Recon_C
  Attacker -->|Tooling setup| Recon_D
  Attacker -->|Obfuscated probe| Recon_E

  Recon_A -->|Identifies entry point| InitExec
  Recon_B -->|Identifies entry point| InitExec

  InitExec -->|Establish foothold| C2_Subj

  C2_Subj -->|Hidden / purged activity| Unknown1
  C2_Subj -->|Hidden / purged activity| Unknown2
  C2_Subj -->|Hidden / purged activity| Unknown3
  Recon_C -->|Related missing IOC| Unknown4
  Recon_D -->|Related missing IOC| Unknown5
  Recon_E -->|Related missing IOC| Unknown6
```

Inferred flow: external attacker performs multiple reconnaissance attempts, transitions to an early-stage compromise, and then to a C2 foothold, while numerous confirmed IOCs have had their telemetry purged or lost.

---

### 5. Recommended Next Steps / Containment Guidance

Because **all IOCs are missing from the active graph**, containment must focus on **external telemetry and data integrity** rather than direct per-node remediation.

#### 5.1. Restore Missing Context

1. **Query historical graph snapshots / backups**
   - Search for all IOC UUIDs in historical `graph_6` snapshots:
     - `6158B2CA-...`, `66720642-...`, `58959643-...`, `51544E3C-...`, `45FBA95D-...`, `6663A225-...`, `5D2E78BD-...`, `C413D852-...`, `45D0AB76-...`, `4C2CB21A-...`, `6146F4D0-...`, `516267F2-...`, `D3822AFC-...`, `DED1A465-...`.
   - If found, export their neighbors and timelines (process, host, user, network) to reconstruct the attack chain.

2. **Correlate with SIEM / EDR / NetFlow logs**
   - Use IOC UUIDs and any available associated identifiers from upstream “leader” metadata to search:
     - Endpoint: process creation, binary hashes, command-lines.
     - Identity: logon/auth events, account usage anomalies.
     - Network: outbound connections, rare destinations around the suspected timeframe.
   - Prioritize IOC `DED1A465-...` (C2) and recon-tagged IOCs (`C413D852-...`, `45D0AB76-...`, `6146F4D0-...`, `516267F2-...`, `D3822AFC-...`).

3. **Collect metadata from the “leader IOC registry” / upstream detection system**
   - For each IOC, pull:
     - First/last seen timestamps.
     - Entity type (host, process, user, IP, domain).
     - Original rule/detector name and severity.
     - Any associated campaign or threat-intel tags.
   - Use this to prioritize which hosts/accounts to investigate and to determine actual kill-chain placement.

#### 5.2. Data-Integrity & Pipeline Hardening

4. **Investigate Neo4j ingestion / ETL pipeline**
   - Review ingestion and deletion logs for `graph_6` for:
     - Failed writes or partial batches involving these UUIDs.
     - Retention or pruning jobs that may have removed nodes but left IOC references.
     - Any manual or automated delete operations targeting subject-type nodes.
   - Confirm whether this is **systemic (affecting many alerts)** or localized to the leader IOC feed.

5. **Implement integrity checks**
   - Add periodic jobs to detect:
     - Alerts or IOCs referencing non-existent nodes.
     - Unusual labels like `None links` / `None vUgefal` with zero benign analogs.
   - Raise separate **data-quality alerts** and block/flag new analytics that rely on incomplete entities.

6. **Standardize labels and schemas**
   - Investigate why labels such as `None links` and `None vUgefal` appear:
     - If they are placeholders, enforce a schema that prevents them from reaching investigation graphs.
     - Map them to structured types (e.g., `process`, `user`, `host`, `connection`) so future IOCs retain analyzable semantics.

#### 5.3. Operational Containment & Hunting

7. **Host and account triage (based on recovered context)**
   - Once identifiers are recovered from logs or snapshots, perform:
     - **EDR sweeps** on implicated hosts for residual malware, persistence, or suspicious tools.
     - **Account hygiene** for involved users/service accounts (reset passwords, revoke tokens, review group memberships).
     - **Network containment** for any discovered C2 infrastructure (block IPs/domains, terminate sessions, rotate secrets).

8. **Focused hunt for C2-related artifacts**
   - Use the C2 IOC `DED1A465-...` as a pivot:
     - Hunt for rare outbound connections from time windows tied to this IOC.
     - Look for hosts with gaps in telemetry that coincide with its activity period.
   - Treat any host with missing logs around that time as **higher risk** and prioritize investigation.

9. **Document identified telemetry gaps as risk**
   - Record where evidence is permanently missing and where only partial reconstruction is possible.
   - Use this to inform:
     - Future detection engineering (e.g., duplicate logging into SIEM and graph to reduce single point of failure).
     - Retention and backup policy changes so that confirmed IOCs cannot be pruned before investigation completes.

#### 5.4. Longer-Term Improvements

10. **Tighten coupling between leader IOC registry and graph state**
    - Ensure that when a node is deleted or aged out, any leader IOC entries pointing to it are:
      - Either also retired, or
      - Augmented with a **frozen snapshot** of key attributes (host, process, hashes, IPs) for later analysis.

11. **Add ‘snapshot-on-confirmation’ behavior**
    - When an entity is promoted to a confirmed IOC, immediately snapshot its **full neighborhood** and persist it to durable storage (outside normal graph retention), so later pruning cannot erase critical forensics.

These steps focus on both **understanding the now-hidden malicious activity** and **ensuring future IOCs retain the telemetry necessary for effective investigation and containment**.