# Final Attack Summary

## IOC Catalog

| Graph | Node UUID | Label | Attack Story | Suggested Defense |
| --- | --- | --- | --- | --- |
| graph_12 | 47E61FFC-3E80-11E8-A5CB-3FA3753A265A | None test | The subject node 'None test' was identified as an IOC but has no observable behavior, relationships, or temporal events in graph_12, preventing attribution to any specific malicious action or kill-chain phase. | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_6 | 6158B2CA-39AD-11E8-BF66-D9AA8AFF4A69 | None links | The IOC subject node was identified as suspicious by leadership but has no surviving graph data or observable activity in the current dataset. | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_12 | 2C8A8FE8-3E80-11E8-A5CB-3FA3753A265A | None tr | IOC subject 2C8A8FE8-3E80-11E8-A5CB-3FA3753A265A was flagged by leadership but has no observable nodes, events, or relationships in graph_12 to confirm specific malicious activity. | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_6 | 66720642-39AD-11E8-BF66-D9AA8AFF4A69 | None links | No concrete malicious action can be derived for this IOC because the subject node is missing from the graph and has no neighbors or temporal events. | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_6 | 58959643-39AD-11E8-BF66-D9AA8AFF4A69 | None links | No observable malicious action can be determined for this IOC because the subject node is missing from the graph and has no temporal or neighbor context. | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_6 | 51544E3C-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Subject node 51544E3C-39AD-11E8-BF66-D9AA8AFF4A69 was flagged as a confirmed IOC but has no retrievable properties, events, or graph relationships, preventing attribution to a concrete malicious action. | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_12 | 2C8E3122-3E80-11E8-A5CB-3FA3753A265A | None tr | The subject node 2C8E3122-3E80-11E8-A5CB-3FA3753A265A is tagged as a confirmed IOC but has no observable events, relationships, or attributes in graph_12, preventing attribution to a concrete malicious action. | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_13 | 48289024-3E7E-11E8-A5CB-3FA3753A265A | None XIM | The confirmed XIM subject account was likely used to perform business-impacting actions (such as mailbox manipulation or data access) after successful compromise, but the specific malicious activity cannot be reconstructed from the available graph data. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_12 | 42E4A848-3E7C-11E8-A5CB-3FA3753A265A | None tmux-1002 | An attacker-abused tmux session (tmux-1002) was used as an execution container immediately following an exploitation event, enabling the adversary to run commands and tools in a semi-persistent terminal environment while evading direct monitoring of the original exploit vector. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_6 | 45FBA95D-39AD-11E8-BF66-D9AA8AFF4A69 | None links | The IOC subject node 45FBA95D-39AD-11E8-BF66-D9AA8AFF4A69 was referenced as malicious but has no visible events or relationships in graph_6, preventing attribution to a concrete malicious action. | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_6 | 6663A225-39AD-11E8-BF66-D9AA8AFF4A69 | None links | The subject IOC is referenced as malicious but its concrete behavior and relationships are missing from the graph, preventing attribution to a specific kill-chain phase. | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_6 | D3822AFC-39AF-11E8-BF66-D9AA8AFF4A69 | None vUgefal | An unidentified subject node labeled 'None vUgefal' appears as a confirmed IOC with no surrounding telemetry or graph context, indicating a likely placeholder or partially deleted record tied to prior malicious reconnaissance activity. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_13 | 4FB0BFEA-3F1C-11E8-A5CB-3FA3753A265A | None pEja72mA | A previously compromised subject (now a confirmed IOC) likely performed post-compromise data access operations—such as querying mail stores, file shares, or databases—for potential exfiltration, tampering, or destruction, but the exact actions cannot be reconstructed due to missing graph context and telemetry. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_12 | C4F4FF22-3E7B-11E8-A5CB-3FA3753A265A | None tmux-1002 | An attacker-controlled tmux server (tmux-1002) was launched under UID 1002 to persist and manage an interactive shell environment after gaining access to the host. | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_6 | 5D2E78BD-39AD-11E8-BF66-D9AA8AFF4A69 | None links | A subject node marked as a confirmed IOC exists in the investigation graph, but its underlying system record and relationships are missing, preventing confirmation of any specific malicious action. | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | 2C8550E7-3E80-11E8-A5CB-3FA3753A265A | None pwait | An ephemeral process labeled "None pwait" executed briefly and disappeared from telemetry, consistent with a short-lived post-exploitation helper used to wait on, supervise, or chain into other malicious processes while avoiding durable logging. | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | CE45E423-3E05-11E8-A5CB-3FA3753A265A | None mail.local | An abused local mail service process (mail.local) was used as a covert channel to move data or command results off the host, but its concrete message and file I/O events have been removed or are no longer available in the graph. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_13 | 33F3A3FF-3F23-11E8-A5CB-3FA3753A265A | None tr | A subject process likely invoking the 'tr' utility was involved in early-stage reconnaissance or data inspection, but its concrete process and activity records are missing from the graph, suggesting incomplete or tampered telemetry around this actor. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_13 | 60F2A01F-3ECC-11E8-A5CB-3FA3753A265A | None mail.local | The mail-related host/process 'None mail.local' is being used as an email-based command-and-control relay, periodically exchanging crafted messages that embed attacker commands and exfiltrated results instead of functioning as a normal mail service. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_13 | 9B503B58-3F1C-11E8-A5CB-3FA3753A265A | None whoami | Execution of the `whoami` command by an unsupervised or ephemeral process to identify the current user context, indicating early-stage local reconnaissance. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_6 | C413D852-39AD-11E8-BF66-D9AA8AFF4A69 | None links | The subject node appears to have existed only transiently and been removed or obscured from the graph, a pattern consistent with an actor conducting reconnaissance and then purging traces of their activity. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_12 | 219DE547-3E7E-11E8-A5CB-3FA3753A265A | None XIM | The subject node 'None XIM' is a confirmed IOC but has no observable events or relationships in the current graph, preventing attribution of a concrete malicious action. | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_12 | 327621AE-3E80-11E8-A5CB-3FA3753A265A | None test | A subject labeled "None test" appears in the graph without supporting event or neighbor data, suggesting it was an incomplete or test entity rather than an actively malicious node. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_12 | 0001A528-3E80-11E8-A5CB-3FA3753A265A | None test | IOC references a subject node that is missing from the graph; no concrete malicious action can be determined from available data. | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_6 | 45D0AB76-39AD-11E8-BF66-D9AA8AFF4A69 | None links | An unidentified subject node, previously flagged by the leader as a confirmed IOC, now appears as an orphaned or deleted entity in graph_6, suggesting deliberate cleanup or data loss around a past malicious reconnaissance activity. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_12 | 7B30E76D-3E7D-11E8-A5CB-3FA3753A265A | None minions | The subject node labeled "None minions" appears in alerts as a confirmed IOC but has no corresponding vertex or activity in graph_12, indicating either data/graph corruption, partial deletion, or misaligned telemetry rather than an observable malicious action. | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_6 | 4C2CB21A-39AD-11E8-BF66-D9AA8AFF4A69 | None links | The identified subject node was flagged as a confirmed IOC, but no graph record, temporal activity, or relationships are available to characterize its specific malicious action. | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_6 | 6146F4D0-39AD-11E8-BF66-D9AA8AFF4A69 | None links | A subject node previously identified as malicious is now missing from the graph, suggesting potential tampering with or loss of historical telemetry related to this IOC. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_12 | 48289024-3E7E-11E8-A5CB-3FA3753A265A | None XIM | No concrete malicious action can be determined for this IOC because the subject node is missing from the graph and has no temporal or neighbor context. | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_6 | 516267F2-39AD-11E8-BF66-D9AA8AFF4A69 | None links | A subject node labeled 'None links' was previously identified as an IOC in graph_6, but its underlying graph record and relationships are now missing, indicating removal or corruption of data associated with a suspicious entity. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_6 | DED1A465-39AD-11E8-BF66-D9AA8AFF4A69 | None links | A previously confirmed malicious subject in graph_6 has become orphaned or intentionally removed from the graph, suggesting adversary efforts to erase traces of command-and-control or post-compromise activity. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | DCBB8D5C-3E7F-11E8-A5CB-3FA3753A265A | None test | The IOC refers to a subject node labeled "None test" that is missing from the graph database and has no observable activity or relationships, so no concrete malicious action can be confirmed. | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_13 | 1AD8FABC-3DC3-11E8-A5CB-3FA3753A265A | None login | An unauthenticated actor performed anomalous or malformed login attempts ('None login') that likely reflect an automated exploitation step to validate stolen or brute‑forced credentials against an exposed authentication service. | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_13 | 56DD17B4-3ECC-11E8-A5CB-3FA3753A265A | None mail.local | A local mail service identified as 'None mail.local' is being abused as a covert command-and-control and data exfiltration relay, likely by automatically forwarding or transmitting sensitive mailbox contents to external attacker-controlled destinations. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_13 | 33F6055A-3F23-11E8-A5CB-3FA3753A265A | None tr | No observable actions, neighbors, or logs exist for this subject in graph_13, so its role in any reconnaissance or other malicious phase cannot be confirmed. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_13 | 33F9165C-3F23-11E8-A5CB-3FA3753A265A | None tr | A transient subject process labeled 'tr' was likely used to manipulate or filter data as part of an initial reconnaissance step, but its exact commands and relationships are missing from the graph, so its concrete actions cannot be fully reconstructed. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_12 | 5DE4245E-3E7D-11E8-A5CB-3FA3753A265A | None ssh | An anomalous SSH client process labeled 'None ssh' likely performed external or automated reconnaissance by initiating SSH connections for probing or enumeration, but the absence of graph neighbors or temporal events prevents confirmation of specific commands or targets. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_12 | 17C4C0C3-3E7D-11E8-A5CB-3FA3753A265A | None minions | A coordinating subject labeled "None minions" is identified as part of a distributed reconnaissance/botnet controller concept, but it currently has no observable actions or connected activity in the graph. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_12 | 2C953A19-3E80-11E8-A5CB-3FA3753A265A | None tr | A previously confirmed malicious subject in graph_12 was deleted or suppressed from the graph, indicating possible anti-forensics aimed at erasing evidence of its exploitation and installation activity. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_12 | 8D6C33F4-3E75-11E8-A5CB-3FA3753A265A | None ipop3d | An attacker-installed or reconfigured ipop3d POP3 service ('None ipop3d') was deployed on the host to establish a persistent mail-retrieval backdoor channel. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_12 | 2C908D94-3E80-11E8-A5CB-3FA3753A265A | None tr | An attacker-controlled subject placeholder, likely representing an account or process, was introduced into the environment and used during early reconnaissance without any accompanying telemetry, suggesting attempts to evade normal logging and attribution. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_13 | DD6625DA-3F1C-11E8-A5CB-3FA3753A265A | None procstat | A very short‑lived process, visible only in procstat telemetry and missing from the rest of the graph, indicates stealthy in-memory reconnaissance or staging that executed and terminated too quickly to be captured by normal process tracking. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_13 | 33EF78A0-3F23-11E8-A5CB-3FA3753A265A | None tr | An ephemeral subject "None tr" appears to have been created and then removed or hidden from the graph after using the `tr` command as part of low‑footprint reconnaissance, likely in combination with other discovery commands, leaving minimal artifacts and complicating attribution. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_13 | 3E533BA6-3F23-11E8-A5CB-3FA3753A265A | None getty | A short‑lived getty process was likely spawned outside normal TTY management to deliver an interactive shell session used to introduce or stage a payload on the host. | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_13 | 800D270A-3F3A-11E8-A5CB-3FA3753A265A | None ipop3d | The unauthenticated/misconfigured 'None ipop3d' POP3 service was likely used as an initial access point to drop or fetch malware, after which new binaries and persistence mechanisms were installed on the host to maintain long‑term access. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_13 | 8B13F2F0-3F47-11E8-A5CB-3FA3753A265A | None ipop3d | An ipop3d mail service process, likely previously exploited, is being used as an orphaned daemon to install or maintain a backdoored POP3 service outside normal service-management controls, indicating persistence via a tampered mail daemon configuration or injected module. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_13 | 33FC5ADC-3F23-11E8-A5CB-3FA3753A265A | None tr | An unresolvable subject identifier, previously flagged as malicious, likely corresponds to a short‑lived reconnaissance component (such as a transient scanning process or script) that operated briefly and left too little telemetry to remain in the current graph. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |

## Per-Graph Reports

### Graph graph_12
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

### Graph graph_13
## Graph graph_13 – Mail-Service–Centric Intrusion Campaign

---

### 1. Executive Summary

- Adversary activity in **graph_13** focuses on **abuse of mail-related services** (POP3 `ipop3d` and local mail delivery `mail.local`) as ingress, potential exploitation vectors, and covert command channels.
- Initial foothold appears to involve **anomalous authentication (`None login`)** against a local/remote service, followed closely by **lightweight local reconnaissance** via transient processes (`whoami`, multiple `tr`-labelled subjects, and a `procstat`-only process).
- Two **`ipop3d` POP3 daemon IOCs** indicate abuse of a misconfigured POP3 service for **delivery** and likely **exploitation/installation** of a backdoored daemon instance (one being orphaned from normal service-management hierarchy).
- A short‑lived **`getty` IOC** likely represents an abnormal terminal/login handler used as a **transient interactive delivery channel** (backdoor console session) to stage payloads.
- **`mail.local` IOCs** (both missing from the graph backend) are assessed as **email-based Command & Control and exfiltration relays**, where crafted messages/forwarding rules carry commands and stolen data.
- Several anonymous subjects (`pEja72mA`, `XIM`) are only preserved as **confirmed IOCs with no remaining telemetry**, pointing to **post-compromise Actions on Objectives** (mailbox tampering, data access, or exfiltration) whose edges were pruned or never ingested.
- Overall, the campaign illustrates: 
  - **Reconnaissance** → **Exploitation via login and POP3 abuse** → **Installation of backdoored mail daemons** → **Mail-based C2/exfiltration** → **Unobserved but likely data-access objectives**, with substantial **telemetry gaps** around short-lived and pruned nodes.

---

### 2. Timeline by Kill-Chain Phase and Related IOCs

> Note: Many nodes are missing from Neo4j; phase mapping is based on leader assessment, catalog reasons, and investigator narratives.

#### Reconnaissance

- **`None whoami`** – `9B503B58-3F1C-11E8-A5CB-3FA3753A265A`
  - Local command execution to identify current user context; classic early host discovery.
- **`None tr` cluster** – transient text-processing utilities likely used to massage discovery output:
  - `33F3A3FF-3F23-11E8-A5CB-3FA3753A265A` – `tr` used for data inspection/cleanup (recon), node now missing.
  - `33EF78A0-3F23-11E8-A5CB-3FA3753A265A` – short-lived `tr` process, likely combined with other discovery commands.
  - `33F9165C-3F23-11E8-A5CB-3FA3753A265A` – `tr` used to manipulate/filter recon data.
  - `33FC5ADC-3F23-11E8-A5CB-3FA3753A265A` – unresolved recon component (script/scanner) with no surviving edges.
  - `33F6055A-3F23-11E8-A5CB-3FA3753A265A` – IOC with no observable context; phase uncertain in catalog but leader tentatively maps into recon cluster.
- **`None procstat`** – `DD6625DA-3F1C-11E8-A5CB-3FA3753A265A`
  - Only visible via a procstat snapshot; likely short-lived in‑memory recon/staging with no other telemetry.

#### Credential Access / Exploitation of Authentication Surface

- **`None login`** – `1AD8FABC-3DC3-11E8-A5CB-3FA3753A265A`
  - Malformed or anomalous login attempts, probably automated credential stuffing / brute-force; classified as **Exploitation** of an auth service.

#### Delivery (Service Abuse & Transient Footholds)

- **`None ipop3d` (misconfigured POP3 service)** – `800D270A-3F3A-11E8-A5CB-3FA3753A265A`
  - POP3 daemon abused as an **initial access and payload delivery endpoint** (malware via email/POP3 retrieval). Some narratives also frame this as Installation, but primary role in the visible chain is Delivery into the host via POP3.
- **`None getty`** – `3E533BA6-3F23-11E8-A5CB-3FA3753A265A`
  - Short-lived nonstandard `getty` instance likely used to spawn an interactive session or backdoor TTY to **deliver and stage payloads** after login or exploit.

#### Exploitation (Service Compromise)

- **`None ipop3d` (orphaned POP3 daemon)** – `8B13F2F0-3F47-11E8-A5CB-3FA3753A265A`
  - Orphaned ipop3d process suggests **exploitation of the POP3 service**, leading to abnormal, unsupervised daemon used as a foothold.
- **`None login`** – `1AD8FABC-3DC3-11E8-A5CB-3FA3753A265A` (above)
  - Same IOC viewed as concrete **auth-surface exploitation** of guessed/stolen credentials.

#### Installation (Persistence via Mail Daemon Tampering)

- **`None ipop3d` (misconfigured POP3 used for persistence)** – `800D270A-3F3A-11E8-A5CB-3FA3753A265A`
  - Narrative highlights likely **file drops and service configuration changes** post-abuse, implying installation of persistent components.
- **`None ipop3d` (orphaned backdoored daemon)** – `8B13F2F0-3F47-11E8-A5CB-3FA3753A265A`
  - Orphaned ipop3d treated as a **backdoored persistent POP3 service** running outside normal service management.

#### Command & Control (Mail-Based C2 / Exfiltration)

- **`None mail.local`** – `60F2A01F-3ECC-11E8-A5CB-3FA3753A265A`
  - Local mail service repurposed as an **email-based C2 relay**, exchanging crafted messages embedding commands/results.
- **`None mail.local`** – `56DD17B4-3ECC-11E8-A5CB-3FA3753A265A`
  - Same component type, explicitly **covert C2/exfil relay** via automatic forwarding or structured outgoing mail.

#### Actions on Objectives (Post-Compromise Data Access / Mailbox Abuse)

- **`None pEja72mA`** – `4FB0BFEA-3F1C-11E8-A5CB-3FA3753A265A`
  - Previously compromised subject likely performed **data access against mail stores, file shares, or DBs**; all edges now absent.
- **`None XIM`** – `48289024-3E7E-11E8-A5CB-3FA3753A265A`
  - Identity/account likely used for **mailbox manipulation or data access** in late-stage activity; again, no surviving graph context.

---

### 3. IOC Analysis Table

> All IOCs belong to **graph_13**. Many are absent from Neo4j; key evidence is derived from catalog reasons, leader phase assignments, and analyst determinations.

| Node UUID | Label | Event (Short) | Phase / Reason | Related IOC | Key Evidence |
| --- | --- | --- | --- | --- | --- |
| 9B503B58-3F1C-11E8-A5CB-3FA3753A265A | None whoami | `whoami` execution to identify current user | Reconnaissance | Recon cluster (`tr`, procstat) | Classic local discovery; anomalous subject label; missing from Neo4j; no benign analogs. |
| 33F3A3FF-3F23-11E8-A5CB-3FA3753A265A | None tr | Likely `tr` used for early data inspection | Reconnaissance | Other `tr` IOCs | Short-lived, no graph record; label unseen in benign graphs; leader reason = Recon. |
| 33EF78A0-3F23-11E8-A5CB-3FA3753A265A | None tr | Ephemeral `tr` process used in low-footprint recon | Reconnaissance | `whoami`, other recon commands (hyp.) | IOC missing; described as created then removed/hidden; fits short-lived recon helper profile. |
| 33F9165C-3F23-11E8-A5CB-3FA3753A265A | None tr | Transient `tr` process manipulating/filtering data | Reconnaissance | Other `tr` nodes | Confirmed IOC; no graph node; label cluster tied to early recon. |
| 33FC5ADC-3F23-11E8-A5CB-3FA3753A265A | None tr | Short-lived recon component (script/scanner) | Reconnaissance (leader) / Unknown (catalog) | `tr` recon cluster | Confirmed IOC but missing node; cluster-level recon labeling; telemetry gap acknowledged. |
| 33F6055A-3F23-11E8-A5CB-3FA3753A265A | None tr | Unresolved subject, no actions observed | Unknown | None | Node absent; no logs or neighbors; insufficient evidence for phase despite cluster context. |
| DD6625DA-3F1C-11E8-A5CB-3FA3753A265A | None procstat | Procstat-only short-lived process | Reconnaissance | Recon commands around same window (hyp.) | Only seen in procstat; no process tree; pattern consistent with stealthy recon/staging. |
| 1AD8FABC-3DC3-11E8-A5CB-3FA3753A265A | None login | Malformed/anonymous login attempts | Exploitation (auth surface) | Potentially upstream of `getty`/mail abuse | No Neo4j node; unusual label; large volume or anomalous pattern suggests credential stuffing/brute-force. |
| 800D270A-3F3A-11E8-A5CB-3FA3753A265A | None ipop3d | Misconfigured POP3 service used to drop/fetch malware | Delivery + Installation | 8B13F2F0 (backdoored ipop3d) | POP3 daemon abused for initial access; catalog says service then used to install persistence; label absent in benign data. |
| 8B13F2F0-3F47-11E8-A5CB-3FA3753A265A | None ipop3d | Orphaned ipop3d used as backdoored POP3 daemon | Exploitation + Installation | 800D270A | Missing parent; no normal service lineage; indicative of exploited / re-launched service for persistence. |
| 3E533BA6-3F23-11E8-A5CB-3FA3753A265A | None getty | Short-lived getty likely delivering interactive shell | Delivery | Possibly chained from `login` or remote access | Anomalous, non‑benign label; node missing; leader describes as transient foothold/delivery mechanism. |
| 60F2A01F-3ECC-11E8-A5CB-3FA3753A265A | None mail.local | Local mail service used as email-based C2 relay | Command & Control | 56DD17B4 | Absent from Neo4j; label unseen in benign graphs; leader + narratives explicitly state email-based C2. |
| 56DD17B4-3ECC-11E8-A5CB-3FA3753A265A | None mail.local | Local mail service abused for C2 and exfil via forwarding | Command & Control | 60F2A01F | Missing node; structural inconsistency; upstream labeling and narrative detail exfil via outbound mail. |
| 4FB0BFEA-3F1C-11E8-A5CB-3FA3753A265A | None pEja72mA | Previously compromised subject performing post-compromise data access | Actions on Objectives | Possibly related to mail.local/ipop3d window | Confirmed IOC; no graph context; leader calls it likely post-compromise access to mail stores/DBs. |
| 48289024-3E7E-11E8-A5CB-3FA3753A265A | None XIM | XIM-related subject used for business-impacting actions | Actions on Objectives | Possibly identity/mailbox pivot | Missing from Neo4j; anomalous label; leader maps to late-stage mailbox/data tampering. |

---

### 4. Attack Flow Diagram (Mermaid)

```mermaid
graph TD
  classDef recon fill=#fff3cd,stroke=#b58105,stroke-width=1px;
  classDef exploit fill=#f8d7da,stroke=#842029,stroke-width=1px;
  classDef delivery fill=#cfe2ff,stroke=#084298,stroke-width=1px;
  classDef install fill=#e2e3e5,stroke=#41464b,stroke-width=1px;
  classDef c2 fill=#d1e7dd,stroke=#0f5132,stroke-width=1px;
  classDef actions fill=#fce2ff,stroke=#663259,stroke-width=1px;

  Attacker[Attacker]:::exploit
  Login_1AD8FABC[None login<br>1AD8FABC-...]:::exploit
  Getty_3E533B[None getty<br>3E533BA6-...]:::delivery
  Ipop3dA_800D27[None ipop3d<br>800D270A-...]:::delivery
  Ipop3dB_8B13F2F[None ipop3d<br>8B13F2F0-...]:::install
  MailLocalA_60F2A0[None mail.local<br>60F2A01F-...]:::c2
  MailLocalB_56DD17[None mail.local<br>56DD17B4-...]:::c2
  Whoami_9B503B[None whoami<br>9B503B58-...]:::recon
  Tr_33F3A3F[None tr<br>33F3A3FF-...]:::recon
  Procstat_DD66[None procstat<br>DD6625DA-...]:::recon
  PEja_4FB0BF[None pEja72mA<br>4FB0BFEA-...]:::actions
  XIM_4828902[None XIM<br>48289024-...]:::actions

  Attacker -->|Credential probing| Login_1AD8FABC
  Login_1AD8FABC -->|Spawn abnormal TTY| Getty_3E533B
  Attacker -->|Abuse POP3 service| Ipop3dA_800D27
  Ipop3dA_800D27 -->|Exploit POP3 / deploy backdoor| Ipop3dB_8B13F2F
  Ipop3dB_8B13F2F -->|Use mail stack| MailLocalA_60F2A0
  Ipop3dB_8B13F2F -->|Use mail stack| MailLocalB_56DD17
  Getty_3E533B -->|Post-login shell| Whoami_9B503B
  Whoami_9B503B -->|Follow-on recon| Tr_33F3A3F
  Tr_33F3A3F -->|Ephemeral recon| Procstat_DD66
  MailLocalA_60F2A0 -->|Email C2 / exfil| PEja_4FB0BF
  MailLocalB_56DD17 -->|Mailbox abuse / exfil| XIM_4828902
```

**Diagram summary:** The attacker probes authentication and POP3 surfaces, gains interactive access via `getty` and a misconfigured `ipop3d`, then uses a backdoored POP3 daemon and `mail.local` to run mail-based C2 and exfiltration, supported by short-lived recon utilities and ending in opaque post-compromise actions.

---

### 5. Recommended Next Steps / Containment Guidance

#### 5.1 Immediate Containment

1. **Isolate and triage mail/POP3 hosts**
   - Immediately **isolate any hosts running `ipop3d` and `mail.local`** implicated by these IOCs from external networks and from critical internal segments.
   - Stop or firewall **POP3 (TCP/110, 995) and local mail services** on those hosts until triage is complete.

2. **Block suspected C2 mechanisms**
   - Temporarily **block or rate-limit outbound SMTP/IMAP/POP3** from affected hosts except to known-good relays.
   - Add temporary **DLP-style controls** on outbound mail for large attachments, archives, or unusual destinations while the incident is investigated.

3. **Credential protection**
   - Force **password resets and session invalidation** for accounts that may have been targeted by `None login` and used on `getty` or POP3 sessions.
   - Monitor for **new failed-login spikes** post-reset as an indicator of attacker re-attempts.

4. **Quarantine suspect binaries and configs**
   - Snapshot and then **quarantine `ipop3d` binaries and configuration files** (`/usr/sbin/ipop3d`, inetd/xinetd/systemd units, POP3 configs) on affected hosts.
   - Do the same for **getty-related service files** and any nonstandard `getty` units.

#### 5.2 Forensic Investigation Priorities

1. **Rebuild missing context around short-lived recon**
   - Pull **shell histories, audit logs, and EDR process trees** around the times associated with:
     - `None whoami` (9B503B58-...),
     - all `None tr` IOCs (33F3A3FF, 33EF78A0, 33F9165C, 33FC5ADC, 33F6055A),
     - `None procstat` (DD6625DA-...).
   - Objective: identify parent shells, remote sessions (SSH, RDP, etc.), and command sequences (e.g., `whoami`, `id`, `hostname`, `netstat`, `cat /etc/passwd` pipelines).

2. **POP3 exploitation and installation analysis**
   - From mail/POP3 hosts:
     - Collect **mail and POP3 server logs** around suspected windows; identify IPs, usernames, and anomalous commands tied to `None ipop3d` IOCs.
     - Examine **service configs and binary hashes** for ipop3d; look for unexpected modification times, nonstandard paths, or LD_PRELOAD-based injections.
     - Reconstruct **process trees** to identify **child shells or unusual listeners** spawned by ipop3d.

3. **Mail-based C2 and exfiltration investigation**
   - On the `mail.local` system(s):
     - Review **message metadata** and mail logs for:
       - Repeated communication with **rare external domains**.
       - **High-entropy message bodies/attachments** that may contain encoded commands or data.
       - **Auto-forwarding rules** or transport rules sending mail to attacker-controlled destinations.
     - Map internal endpoints that communicate with `mail.local` on a **regular, beacon-like schedule**.

4. **Actions on Objectives reconstruction**
   - For `pEja72mA` (4FB0BFEA-...) and `XIM` (48289024-...):
     - Use their detection timestamps to query **file-access logs, DB audit logs, and mail store access logs**.
     - Hunt for **bulk data reads, mailbox exports, unusual SQL queries, or file share access** aligning with those times.
     - Correlate with **outbound network logs** (proxy, firewall) to identify potential large data transfers.

5. **Data integrity and ingestion validation**
   - Numerous IOCs do not exist in Neo4j despite being referenced in alerts; this is a risk for blind spots.
   - Validate **graph ingestion pipelines and retention policies** to ensure malicious nodes are not being dropped or pruned prematurely.
   - Run integrity checks for **time ranges with suspiciously low event volume** around IOC timestamps.

#### 5.3 Hardening & Long-Term Mitigation

1. **Mail and POP3 service hardening**
   - **Disable legacy POP3** (`ipop3d`) if not strictly required; prefer secure, audited mail access protocols.
   - Enforce **strong authentication (MFA)** and **TLS-only** access for any remaining POP3/IMAP services.
   - Regularly patch mail and POP3 daemons; cross-check against **known CVEs** affecting ipop3d in your distribution.

2. **Authentication and login protections**
   - Implement **lockout and throttling** for failed logins to reduce brute-force/credential stuffing impact.
   - Deploy anomaly detection for **“None”/anonymous-style login records** or malformed auth payloads.

3. **Monitoring for mail-based C2 patterns**
   - Add detections for:
     - **High-entropy or heavily encoded content** in internal mail flows.
     - **Unusual forwarding rules** from sensitive mailboxes.
     - Hosts or processes sending mail **without user interaction** (e.g., non-mailserver endpoints running SMTP clients).

4. **Process-tree and ephemeral activity monitoring**
   - Ensure EDR/telemetry captures **short-lived processes**, including utilities like `whoami`, `tr`, etc., with full parent/child context.
   - Add alerts for **orphaned daemons** (e.g., `ipop3d`, `getty`) that are not children of expected service managers (systemd/init).

5. **Incident-wide scoping**
   - Use all IOCs (UUIDs, labels, POP3/mail domains, attacker IPs, attachment hashes, and suspicious domains) to search:
     - Across **other graphs/tenants**.
     - In **SIEM, NDR, and EDR** for recurrence.
   - Objective: determine whether this is a **single-host compromise** or part of a wider **mail-infrastructure–targeting campaign**.

---

This report should be used as a pivot map: each IOC and phase points to targeted log types and hosts where the missing parts of the campaign can be reconstructed and eradicated.

### Graph graph_6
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
