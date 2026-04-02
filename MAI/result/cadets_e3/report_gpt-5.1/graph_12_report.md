## Graph graph_12 – Campaign Report

### 1. Executive Summary

- The observable campaign in **graph_12** is heavily pruned; many IOCs exist only as dangling alert references with no backing graph nodes, indicating **data integrity gaps and possible anti-forensics**.
- The most coherent narrative is a **mail- and POP3-based C2 and data channel**, likely complemented by **SSH-based access** and **tmux-based interactive post-exploitation**:
  - Early **reconnaissance / staging** via attacker-controlled or placeholder subjects (various `None test` / `None tr` / `None minions` / `None XIM` / `None ssh`).
  - **Installation & delivery** of a suspicious POP3 daemon (`None ipop3d`) to act as a **backdoor mail-retrieval service**.
  - **Interactive exploitation and execution** via tmux server/session (`None tmux-1002`) and a short‑lived helper (`None pwait`) to run commands with low forensic footprint.
  - **Command & Control and Actions on Objectives** using an abused local mail service (`None mail.local`) as a **covert C2/exfiltration channel**, exchanging commands and results via mail queues.
- A large number of IOCs are **referenced but missing from Neo4j**, including all key processes (tmux, ssh, ipop3d, mail.local, pwait), suggesting **pruning, ingestion failures, or deliberate deletion** that significantly obscure the true scope of compromise.

---

### 2. Timeline by Kill-Chain Phase

> Note: Due to missing telemetry, phases are inferred from labels, leader assessments, and investigator narratives rather than complete event chains.

#### Reconnaissance / Early Staging

- **`None ssh`** (`5DE4245E-3E7D-11E8-A5CB-3FA3753A265A`)
  - Phase: **Reconnaissance**
  - Likely an anomalous SSH client used for **probing and automated recon** across the environment. No graph neighbors; behavior inferred from context and label.
- **Placeholder / staging subjects** likely tied to early recon or environment probing:
  - `None test` / `None tr` / `None XIM` / `None minions`:
    - `47E61FFC-3E80-11E8-A5CB-3FA3753A265A` (None test) – suspected staging/test identity.
    - `2C8A8FE8-3E80-11E8-A5CB-3FA3753A265A` (None tr) – IOC with no events.
    - `2C8E3122-3E80-11E8-A5CB-3FA3753A265A` (None tr) – confirmed IOC, no telemetry.
    - `219DE547-3E7E-11E8-A5CB-3FA3753A265A` / `48289024-3E7E-11E8-A5CB-3FA3753A265A` (None XIM).
    - `327621AE-3E80-11E8-A5CB-3FA3753A265A`, `0001A528-3E80-11E8-A5CB-3FA3753A265A`, `DCBB8D5C-3E7F-11E8-A5CB-3FA3753A265A` (None test).
    - `17C4C0C3-3E7D-11E8-A5CB-3FA3753A265A`, `7B30E76D-3E7D-11E8-A5CB-3FA3753A265A` (None minions) – conceptually modeled as **botnet/minion controller** used for distributed recon.
    - `2C908D94-3E80-11E8-A5CB-3FA3753A265A` (None tr) – explicitly described as **attacker-controlled subject for early recon**.
  - These nodes have **no observable edges**; their presence plus missing telemetry suggests **out-of-band detection** and/or **subsequent data loss**.

#### Weaponization

- **No local weaponization artifacts** (e.g., exploit builders, dropped malware staging) are visible. Weaponization is presumed to occur off-host or outside the observed scope.

#### Delivery & Installation

- **POP3 backdoor service – `None ipop3d` (`8D6C33F4-3E75-11E8-A5CB-3FA3753A265A`)**
  - Catalog Reason(s): **Installation** / investigator narratives emphasize **Delivery and Installation**.
  - Interpreted as an **attacker-installed or reconfigured POP3 daemon** acting as a **mail-based backdoor** to deliver commands/payloads and to maintain persistence.
  - Anomalous label (`None ipop3d`), **no benign peers**, completely missing from graph – this combination strongly supports malicious installation rather than a standard mail daemon.

#### Exploitation & Execution

- **tmux server & session – `None tmux-1002`**
  - `C4F4FF22-3E7B-11E8-A5CB-3FA3753A265A` – tmux server.
  - `42E4A848-3E7C-11E8-A5CB-3FA3753A265A` – tmux session.
  - Phases used across sources: **Exploitation** (as the first stable post-exploit shell) and **Execution** (central interactive container).
  - Likely behavior: **post-exploitation interactive shell** under UID **1002**, used to run commands, stage tooling, and orchestrate follow‑on actions.
  - Both IOCs are **missing nodes** in Neo4j; detection exists only via alerts and leader metadata.

- **Short-lived helper – `None pwait` (`2C8550E7-3E80-11E8-A5CB-3FA3753A265A`)**
  - Phase: **Exploitation / Execution**.
  - Described as an **ephemeral post-exploitation helper** used to wait on or supervise other malicious processes; no backing node present.
  - The combination of `pwait` semantics and total absence from graph suggests purposeful use of **transient processes to reduce forensic footprint**.

- **Missing malicious subject – `None tr` (`2C953A19-3E80-11E8-A5CB-3FA3753A265A`)**
  - Phase: **Exploitation / anti-forensics**.
  - Previously confirmed malicious; now missing from graph, likely representing a **key exploit/installer process deliberately removed or lost**, consistent with **post-exploitation log tampering**.

#### Command & Control

- **Local mail service – `None mail.local` (`CE45E423-3E05-11E8-A5CB-3FA3753A265A`)**
  - Phases: **Command & Control** and **Actions on Objectives** across narratives.
  - Represents an **abused local mail delivery agent** used as a *covert C2 relay* by embedding commands/results in local mail flows (mail queues, aliases, messages).
  - Node is absent from Neo4j; anomaly is the **missing node + unusual label + no benign analogs**.

- **POP3 daemon – `None ipop3d` (IOC above)**
  - Acts as the external-facing side of **mail-based C2 & delivery**, retrieving queued commands or sending exfiltrated data over POP3.

#### Actions on Objectives

- Direct evidence of objectives (file theft, destructive actions, lateral movement) is **not present** in graph_12.
- Narratives infer the following likely but unproven objectives:
  - **Covert exfiltration** of data via **mail.local** messages.
  - Possible **lateral movement / recon** from tmux and ssh sessions.
  - Potential **log / graph tampering** as anti-forensics (numerous IOCs missing from Neo4j).

---

### 3. IOC Analysis Table

> Only IOCs from **graph_12** are shown. "Related IOC" follows the catalog (null where none given) and analytical linkage where helpful.

| Node UUID | Label | Event (summarized) | Phase / Reason | Related IOC | Key Evidence / Rationale |
| --- | --- | --- | --- | --- | --- |
| 5DE4245E-3E7D-11E8-A5CB-3FA3753A265A | None ssh | SSH client process likely used for external or automated reconnaissance; node missing from graph. | **Reconnaissance** | – | Unusual label; no benign peers; referenced only by alert; typical SSH-based probing; confirmed anomaly & recon in catalog and narratives. |
| 47E61FFC-3E80-11E8-A5CB-3FA3753A265A | None test | IOC with no behavior; node missing; likely placeholder/test entity for early staging. | **Reconnaissance (staging) / Unknown** | – | Dangling IOC; no events or neighbors; anomalous label; treated as early test/staging identity by leader. |
| 2C8A8FE8-3E80-11E8-A5CB-3FA3753A265A | None tr | Confirmed IOC, no observable events; node missing. | **Unknown (insufficient data)** | – | Alert references a non-existent node; no benign label matches; suggests missing or pruned telemetry. |
| 2C8E3122-3E80-11E8-A5CB-3FA3753A265A | None tr | Confirmed IOC, completely orphaned; no events/edges. | **Unknown (insufficient telemetry)** | – | Leader confirms IOC; graph has no context; likely external intel or pruned behavior. |
| 327621AE-3E80-11E8-A5CB-3FA3753A265A | None test | Incomplete/test entity with no data. | **Reconnaissance / Staging artifact** | – | Label suggests test; no neighbors; marked anomaly; likely staging or misconfigured ingest. |
| 0001A528-3E80-11E8-A5CB-3FA3753A265A | None test | IOC references a subject missing from graph. | **Unknown** | – | Dangling reference; no peers with same label; could be pruned malicious or test artifact. |
| DCBB8D5C-3E7F-11E8-A5CB-3FA3753A265A | None test | IOC node missing; no behavior. | **Unknown** | – | Same pattern as other `None test` nodes; anomaly due to missing node & no benign analog. |
| 219DE547-3E7E-11E8-A5CB-3FA3753A265A | None XIM | Confirmed IOC; node absent; no events. | **Unknown (insufficient data)** | – | Out-of-distribution label; no benign peers; referenced only in alerts; indicates missing telemetry. |
| 48289024-3E7E-11E8-A5CB-3FA3753A265A | None XIM | IOC; missing node and context. | **Unknown (pruned telemetry)** | – | Same XIM pattern; likely placeholder for external malicious entity whose events are stored elsewhere or lost. |
| 17C4C0C3-3E7D-11E8-A5CB-3FA3753A265A | None minions | Coordinating subject for distributed/botnet-style recon; no backing node. | **Reconnaissance (botnet/minion cluster)** | – | Label implies minion group; leader/narratives map to organized recon; missing node indicates conceptual/group IOC or pruned entity. |
| 7B30E76D-3E7D-11E8-A5CB-3FA3753A265A | None minions | Second "minions" IOC; node missing. | **Reconnaissance / Unknown** | – | Duplicate minion concept; anomaly due to missing graph node and no benign analogs. |
| 2C908D94-3E80-11E8-A5CB-3FA3753A265A | None tr | Placeholder for attacker-controlled account/process used in early recon; no telemetry. | **Reconnaissance** | – | Explicitly described as attacker-controlled recon subject; anomalous label; missing node. |
| 8D6C33F4-3E75-11E8-A5CB-3FA3753A265A | None ipop3d | Attacker-installed/reconfigured POP3 daemon used as backdoor channel; node missing. | **Installation & Delivery** | – | Unusual ipop3d presence; no benign peers; leader and narratives describe POP3 backdoor for command delivery/persistence. |
| C4F4FF22-3E7B-11E8-A5CB-3FA3753A265A | None tmux-1002 | tmux server under UID 1002 used as interactive post-compromise shell; missing from graph. | **Exploitation / Execution** | – | tmux abused post-exploit is standard tradecraft; confirmed IOC; missing node suggests removed or unlogged process tree. |
| 42E4A848-3E7C-11E8-A5CB-3FA3753A265A | None tmux-1002 | tmux session acting as execution container immediately after exploitation. | **Exploitation / Execution** | – | Described as attacker’s execution container; anomalies in graph; ties directly to post-exploitation interactive access. |
| 2C8550E7-3E80-11E8-A5CB-3FA3753A265A | None pwait | Ephemeral helper process used to supervise or chain malicious processes; node missing. | **Exploitation / Execution** | – | Short-lived, no benign analog; leader notes post-exploit helper semantics; likely used to coordinate other tools. |
| 2C953A19-3E80-11E8-A5CB-3FA3753A265A | None tr | Previously confirmed malicious subject now deleted/suppressed from graph; suspected anti-forensics. | **Exploitation (with anti-forensics)** | – | Confirmed IOC then missing; narratives emphasize data destruction/anti-forensics; suggests removal of key exploit/payload context. |
| CE45E423-3E05-11E8-A5CB-3FA3753A265A | None mail.local | Abused local mail delivery process used as covert C2 and exfiltration channel; node missing. | **C2 & Actions on Objectives** | – | Structurally unusual label; no benign peers; leader explicitly calls out mail.local C2 + exfil; missing node indicates pruned activity. |

*(Other alert-only nodes like `5CD609A7-3E7F-11E8-A5CB-3FA3753A265A` and `2C92F9B8-3E80-11E8-A5CB-3FA3753A265A` are noted but not further characterized due to lack of determinations.)*

---

### 4. Attack Flow Diagram (Mermaid)

```mermaid
graph TD
  classDef recon fill=#fff3cd,stroke=#856404,stroke-width=1px;
  classDef delivery fill=#cce5ff,stroke=#004085,stroke-width=1px;
  classDef exploit fill=#f8d7da,stroke=#721c24,stroke-width=1px;
  classDef c2 fill=#d4edda,stroke=#155724,stroke-width=1px;
  classDef infra fill=#e2e3e5,stroke=#6c757d,stroke-width=1px;

  Attacker[Attacker]:::infra
  SSH_None_ssh[None ssh<br>5DE4245E-...]:::recon
  Recon_Minions[None minions<br>17C4C0C3-...]:::recon
  Recon_Placeholder[Recon placeholders<br>None test/tr/XIM]:::recon

  POP3_ipop3d[None ipop3d<br>8D6C33F4-...]:::delivery
  TMUX_Server[None tmux-1002<br>C4F4FF22-...]:::exploit
  TMUX_Session[None tmux-1002<br>42E4A848-...]:::exploit
  PWAIT_Helper[None pwait<br>2C8550E7-...]:::exploit
  Missing_Exploit[Missing exploit subject<br>2C953A19-...]:::exploit

  Mail_Local[None mail.local<br>CE45E423-...]:::c2
  C2_POP3[ip-based C2 via POP3<br>(inferred)]:::c2

  Attacker -->|Automated SSH recon| SSH_None_ssh
  Attacker -->|Botnet / distributed recon| Recon_Minions
  Recon_Minions -->|Orchestrate scanning| Recon_Placeholder

  Attacker -->|Deploy POP3 backdoor| POP3_ipop3d
  POP3_ipop3d -->|Retrieve commands via POP3| Mail_Local

  Attacker -->|Gain foothold (exploit/creds)| TMUX_Server
  TMUX_Server -->|Interactive shell panes| TMUX_Session
  TMUX_Session -->|Launch short-lived helper| PWAIT_Helper
  TMUX_Session -->|Run exploit/installer| Missing_Exploit

  Mail_Local -->|Mail-based C2 & exfil| C2_POP3
  TMUX_Session -->|Execute commands / data prep| Mail_Local
```

**Flow summary:** The attacker performs SSH- and botnet-style reconnaissance, installs a rogue POP3 daemon, establishes an interactive tmux-based post-exploitation shell, uses short-lived helpers and a now-missing exploit subject to run tooling, and then abuses `mail.local` plus POP3 as a covert mail-based C2 and data channel.

---

### 5. Recommended Next Steps / Containment Guidance

#### 5.1 Immediate Containment

1. **Host isolation & access control**
   - Identify and **isolate any hosts** suspected of running:
     - `ipop3d` POP3 services not part of approved mail infrastructure.
     - `tmux` sessions under unexpected users (especially UID 1002 or equivalent).
   - Temporarily **block inbound POP3/POP3S (110/995)** at perimeter and internal segmentation points where not strictly required.
   - Review and, if necessary, **disable suspicious or unused accounts** potentially mapped to `None tr` / `None ssh` / minions placeholders.

2. **Terminate malicious services / sessions**
   - On affected hosts, **stop and disable** any unauthorized `ipop3d` or equivalent POP3 daemons.
   - Enumerate and **kill suspicious tmux sessions** (particularly detached ones owned by non-admin or service accounts with unusual start times).
   - Block any observed C2 IPs/domains (if resolved from mail/POP3/netflow review) at firewalls and proxies.

3. **Preserve evidence**
   - Before cleanup, ensure **disk images and key logs** are preserved:
     - `/var/log/maillog`, `/var/log/mail.log`, MTA logs, `/var/log/auth.log`, systemd journals.
     - Mail queues & spools: `/var/spool/mail`, `/var/spool/mqueue`, any nonstandard mail/POP3 directories.
     - Process accounting / EDR telemetry around times tmux and ipop3d were active.

#### 5.2 Focused Forensics & Telemetry Gap Closure

Return to the leader follow-up requests and investigator clues; prioritize:

1. **Reconstruct SSH-based recon (`None ssh`)**
   - Pull **auth logs, SSH server logs, and netflow** around the time associated with `None ssh`:
     - Identify source IPs, targeted hosts, account names, brute-force patterns.
   - Correlate with any **unusual SSH logins to UID 1002** and other accounts later tied to tmux sessions.

2. **Investigate POP3 daemon (`None ipop3d`) – Installation & Use**
   - From host telemetry / config management:
     - Identify how `ipop3d` was **installed (package logs)** and **enabled (systemd/init)**.
     - Review **configuration files** for nonstandard ports, mail spools, or hard-coded C2 endpoints.
   - From **netflow/PCAP**:
     - Enumerate all **inbound POP3 connections** to affected hosts, noting remote IPs, timing, and any unusual patterns.

3. **Rebuild tmux-based execution chain (`None tmux-1002`, `None pwait`, missing subject)**
   - On suspected hosts (especially where UID 1002 exists):
     - Review **process creation logs** for `tmux` and `pwait`-like processes (or equivalent ephemeral helpers).
     - Capture **shell histories** (e.g., `~/.bash_history`) for UID 1002.
     - Reconstruct **parent/child process trees** around tmux and any short-lived helpers.
   - Look for evidence of:
     - Post-exploitation commands (recon, credential dumping, lateral tools).
     - Links between tmux and mail/ipop3d processes (e.g., scripts that pipe data into mail queues).

4. **Mail-based C2 / exfil via `mail.local`**
   - Analyze mail logs and queues for:
     - **High-entropy attachments**, odd subjects, or messages to/from unusual local aliases.
     - Repeated messages of similar size/content between the same internal/external endpoints.
   - Correlate message timestamps with:
     - Execution of tmux sessions and ipop3d activity.
     - Suspected data theft windows (database exports, file archive creation).

5. **Investigate data integrity issues / anti-forensics**
   - The large set of IOCs that do not exist in Neo4j suggests systemic problems:
     - Review **graph ingestion/ETL logs** for errors, deletions, or filters applied around the relevant timeframe.
     - Check for **manual edits or schema migrations** that could have purged malicious nodes.
   - If deliberate tampering is suspected, involve platform owners and consider **restoring from earlier graph snapshots** to recover missing edges.

#### 5.3 Hardening & Long-Term Improvements

1. **Logging & telemetry coverage**
   - Ensure **process, network, and mail server telemetry** is consistently collected and retained long enough to investigate campaigns of this length.
   - Add specific detections for:
     - Unauthorized POP3/IMAP daemons on non-mail hosts.
     - Long-lived `tmux`/`screen` sessions under service or rarely used accounts.
     - Anomalous local mail volume or odd `mail.local` invocation patterns.

2. **Mail and POP3 controls**
   - Restrict POP3 use to **designated mail servers**; monitor and alert on POP3 listeners elsewhere.
   - Implement **content and header inspection** for internal/external mail to detect encoded command blobs or exfil-like patterns.

3. **Identity & access hygiene**
   - Audit accounts, especially ones that could map to the placeholder IOCs (`None tr`, `None test`, `None minions`), for:
     - Unexpected group memberships, login sources, or SSO/VPN use.
   - Enforce **MFA**, strong passwords/keys, and **just-in-time access** for administrative accounts.

4. **Graph & SOC workflow improvements**
   - Treat **dangling IOCs (alerted UUIDs with missing graph nodes)** as first-class signals of collection or anti-forensic issues.
   - Implement validation checks in the pipeline to **alert when a confirmed IOC lacks backing nodes**, prompting immediate investigation of telemetry gaps.

5. **Threat hunting**
   - Use the patterns in this case (POP3 backdoor, mail-based C2, tmux persistence) to hunt across:
     - Other graphs and historical data sets for similar combinations.
     - Other hosts for unauthorized POP3 listeners and tmux under non-admin accounts.

These steps should both contain the likely intrusion and address the structural data gaps that currently hinder full reconstruction of the campaign in graph_12.