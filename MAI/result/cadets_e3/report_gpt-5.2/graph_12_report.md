## Graph graph_12 — Web-server compromise with multi-stage /tmp payloads, C2, and internal recon

### 1) Executive summary (attack flow)
- A process labeled **`nginx`** on **128.55.12.73:80** behaved as a **delivery/staging conduit**: it accepted inbound HTTP and proxied to a localhost backend (**127.0.0.1:9000**), then **wrote multiple executable-like artifacts into `/tmp`**.
- The dropped artifacts **`/tmp/XIM`**, **`/tmp/minions`**, and **`/tmp/tmux-1002`** were **executed shortly after being written**, establishing on-host code execution from a world-writable directory (high-confidence staging pattern).
- **`/tmp/XIM` executed and initiated outbound HTTP C2** to **53.158.101.118:80** (two distinct flows/ports observed) and **wrote to `/var/log/netlog`**, indicating likely **beaconing plus log/audit interference**.
- A separate staged payload **`/tmp/test`** was written by **XIM**, executed repeatedly, and one execution instance performed **broad internal service probing** across multiple **128.55.12.x** hosts and common lateral-movement ports (SSH/RDP/SMB/RPC/Kerberos/LDAP/DNS), indicating **internal discovery/lateral movement preparation**.
- **ipop3d** activity (DNS + POP3 session writes) appears **anomalous** but **is not proven** to be in the nginx→/tmp payload chain given missing direct linkage.

---

### 2) Timeline (kill-chain phases → related IOCs)

> Note: times are not provided in the dataset; ordering is derived from causal edges (write→execute→network) and analyst phase assignments.

**Delivery / Initial Access (Web-tier entrypoint)**
- **None nginx (11C64B2C-...)** — inbound HTTP on **128.55.12.73:80**, proxying to **127.0.0.1:9000**, and dropping `/tmp` artifacts.
  - Rationale: web-facing service acting as a dropper/proxy; atypical nginx behavior includes writing executables to `/tmp`.

**Installation / Staging (Drop-and-execute from /tmp)**
- **/tmp/XIM (5026C48F-...)** written by nginx and executed twice (spawns XIM subjects).
- **/tmp/minions (74D78344-...)** written by nginx and executed twice.
- **/tmp/tmux-1002 (5453C813-...)** written by nginx and executed twice.
- **/tmp/main (4DA445A7-...)** written by XIM and executed.
- **/tmp/test (84D440C2-...)** written by XIM and executed repeatedly (4 executions).

**Command & Control (External HTTP beacons/callbacks)**
- **None XIM (219DE547-...)** executes `/tmp/XIM`, reads `/dev/random`, sends HTTP to **53.158.101.118:80**.
- **None XIM (48289024-...)** executes `/tmp/XIM`, writes `/var/log/netlog`, and communicates with **53.158.101.118:80**.
- Netflows:
  - **128.55.12.73:60746→53.158.101.118:80 (21A20E29-...)**
  - **128.55.12.73:39242→53.158.101.118:80 (482AD2B6-...)**

**Reconnaissance / Discovery (Internal scanning)**
- **None test (47E61FFC-...)** executes `/tmp/test` and performs multi-host, multi-port probing in **128.55.12.0/24**, plus outbound HTTP to **192.113.144.28:80**.

**Actions on Objectives (Audit impairment / stealth support)**
- **/var/log/netlog (E5F1BC5B-...)** written by XIM — suspicious log modification consistent with defense evasion/audit impairment.

**Concurrent / Unlinked anomaly (needs correlation)**
- **None ipop3d (8D6C33F4-...)** executes `/usr/local/libexec/ipop3d`, does DNS to **128.55.12.10:53** and writes to POP3 netflow **128.55.12.73:110→128.55.12.110:57284**.
  - Status: anomalous, but chain linkage to nginx/XIM not proven by related_ioc references.

---

### 3) IOC analysis table

| Node UUID | Label | Event | Phase / Reason | Related IOC | Key Evidence (why malicious / suspicious) |
|---|---|---|---|---|---|
| 11C64B2C-3DC3-11E8-A5CA-3FA3753A265A | None nginx | Accepted inbound HTTP on 128.55.12.73:80, proxied to 127.0.0.1:9000, dropped `/tmp` artifacts | **Delivery** — web entrypoint/dropper proxy behavior | DD0A7BAF-... (127.0.0.1→127.0.0.1:9000) | Web-facing service writing executables to `/tmp` + subsequent exec chain is strongly consistent with web exploitation → staging. |
| 5026C48F-56BA-3E5B-BA56-DD382B3EC82B | /tmp/XIM | nginx wrote /tmp/XIM; executed twice | **Installation** — drop-and-execute | 11C64B2C-... (None nginx) | Concrete write-by-nginx then EXECUTE edges; `/tmp` execution is high-signal malicious staging. |
| 219DE547-3E7E-11E8-A5CB-3FA3753A265A | None XIM | Executed `/tmp/XIM`, read `/dev/random`, initiated outbound HTTP to 53.158.101.118:80 | **C2 / Execution** | 5026C48F-... (/tmp/XIM) | Execution from `/tmp` followed by direct socket send to external IP:80; entropy reads plausibly support crypto/sessioning for C2. |
| 21A20E29-3E7E-11E8-A5CB-3FA3753A265A | 128.55.12.73:60746->53.158.101.118:80 | Outbound HTTP sendto from XIM | **Command & Control** | 219DE547-... (None XIM) | Process-attributed flow to raw external IP; lacks benign browser/wget context and occurs immediately post-execution. |
| 48289024-3E7E-11E8-A5CB-3FA3753A265A | None XIM | Executed `/tmp/XIM`, wrote temp/log files, outbound HTTP to 53.158.101.118:80 | **C2 / Execution** | 5026C48F-... (/tmp/XIM) | Combines `/tmp` execution + external HTTP + writes into `/var/log` and `/tmp` (staging and likely evasion). |
| 482AD2B6-3E7E-11E8-A5CB-3FA3753A265A | 128.55.12.73:39242->53.158.101.118:80 | Outbound HTTP flow tied to XIM | **Command & Control** | 48289024-... (None XIM) | Bidirectional send/recv context without benign download tooling signature; external IP is stable C2 candidate. |
| E5F1BC5B-052D-3F5F-AD05-928A8F3FF746 | /var/log/netlog | XIM opened and wrote the file | **Actions on Objectives / Defense Evasion** — log tampering/audit impairment | 48289024-... (None XIM) | Unexpected process (“XIM”) is sole writer; log-like location under `/var/log` suggests concealment/poisoning rather than normal operation. |
| 84D440C2-4E50-4A5C-904E-C4772C4ACD5A | /tmp/test | Written and executed repeatedly (4x) | **Installation / Execution** — staged tool | 48289024-... (None XIM) | Write-then-execute pattern in `/tmp`, repeated invocation consistent with tool/loop/launcher behavior. |
| 47E61FFC-3E80-11E8-A5CB-3FA3753A265A | None test | Executed `/tmp/test`, scanned internal 128.55.12.x services, outbound HTTP to 192.113.144.28:80 | **Reconnaissance** — internal discovery/service scanning | 47EA0B5C-... (128.55.12.73→192.113.144.28:80) | Multi-host/multi-port probing including SMB/RPC/RDP/Kerberos/LDAP; very high file-handle churn suggests automation. |
| 4DA445A7-56DB-D353-9B56-AD9CD3D373D6 | /tmp/main | Written then executed as “main” | **Installation / Execution** | 48289024-... (None XIM) | Generic “main” in `/tmp` is typical of ad-hoc compiled payloads; write→execute sequence confirms code staging. |
| 74D78344-4A18-265B-984A-8D22BB26DDCF | /tmp/minions | nginx wrote and it was executed twice | **Installation / Execution** | 11C64B2C-... (None nginx) | nginx writing executable in `/tmp` followed by execution is a classic web exploitation staging chain. |
| 5453C813-1A0E-4359-8E1A-41B40943CDC5 | /tmp/tmux-1002 | nginx wrote and it was executed twice | **Installation** — masquerading tool | 11C64B2C-... (None nginx) | `/tmp` + “tmux-*” naming suggests masquerade; drop-and-execute by nginx suggests attacker tooling for interactive control. |
| 8D6C33F4-3E75-11E8-A5CB-3FA3753A265A | None ipop3d | Executed ipop3d, DNS to 128.55.12.10:53 and POP3 writes | **C2 (Anomalous / Unlinked)** | C0673518-... (/usr/local/libexec/ipop3d) | Unusual DNS+POP3 activity and high unlabeled file churn; however, may also reflect legitimate mail operations—requires integrity/time correlation with nginx/XIM chain. |

---

### 4) Mermaid diagram (key IOC relationship)

```mermaid
graph TD
  Attacker[Attacker<br>External Operator]:::attacker
  NginxProc[NginxProc<br>11C64B2C...]:::proc
  Backend[LocalBackend<br>127_0_0_1_9000]:::net

  FileXIM[MaliciousFile<br>tmp_XIM]:::file
  ProcXIM[MalProcess<br>XIM]:::proc
  C2Flow1[C2Flow<br>53_158_101_118_80]:::net
  LogNetlog[LogArtifact<br>var_log_netlog]:::file

  FileTest[StagedTool<br>tmp_test]:::file
  ProcTest[TestProcess<br>tmp_test_exec]:::proc
  Recon[InternalRecon<br>128_55_12_x]:::net

  Attacker -->|Exploit/HTTP delivery| NginxProc
  NginxProc -->|Proxy/Forward| Backend
  NginxProc -->|Drop payload| FileXIM
  FileXIM -->|Execute| ProcXIM
  ProcXIM -->|HTTP beacon| C2Flow1
  ProcXIM -->|Write/Tamper logs| LogNetlog
  ProcXIM -->|Write tool| FileTest
  FileTest -->|Execute repeatedly| ProcTest
  ProcTest -->|Scan services| Recon

  classDef attacker fill:#111827,stroke:#111827,color:#ffffff;
  classDef proc fill:#fde68a,stroke:#92400e,color:#111827;
  classDef file fill:#bfdbfe,stroke:#1d4ed8,color:#111827;
  classDef net fill:#fecaca,stroke:#991b1b,color:#111827;
```

Attack flow explanation: attacker-controlled HTTP traffic hits a compromised nginx-like process that proxies locally, drops `/tmp` payloads (XIM/test), XIM beacons to external C2 and tampers with logs, and `/tmp/test` performs internal reconnaissance.

---

### 5) Recommended next steps / containment guidance

**Immediate containment (high priority)**
- **Isolate host 128.55.12.73** from outbound internet access (at least block **53.158.101.118:80**) and restrict east-west traffic while preserving evidence.
- **Quarantine or collect** the dropped artifacts before cleanup (disk + memory):
  - `/tmp/XIM`, `/tmp/minions`, `/tmp/tmux-1002`, `/tmp/test`, `/tmp/main` (hash, file type, timestamps, permissions, extended attributes).
- **Stop/contain the suspicious nginx instance** only after evidence capture (process image path, cmdline, parent PID, open files, listening sockets); consider snapshotting VM if available.

**Investigation / scoping**
- Reconstruct **initial access**:
  - Identify inbound HTTP clients and requests that preceded `/tmp` writes (web access logs, reverse proxy logs, WAF logs). Focus on **128.55.12.122** and **128.55.12.110** as seen inbound peers.
  - Confirm whether the “nginx” process is legitimate: validate binary path, package integrity, loaded modules, and unexpected child processes.
- Validate **C2**:
  - Extract HTTP metadata (URI/Host/User-Agent) and timing for connections to **53.158.101.118:80**; check for beacon periodicity.
  - Hunt for other internal hosts contacting **53.158.101.118**.
- Investigate **lateral movement**:
  - Pivot to targeted internal systems (e.g., **128.55.12.10, .55, .67, .141, .110, .1**) for corroborating auth logs, SMB/RPC session logs, RDP/SSH session creation, and new process/service creation.

**Eradication / recovery**
- After triage, remove malicious artifacts and consider **rebuild** of the web server if integrity is uncertain.
- Rotate credentials potentially exposed via the web server (service accounts, SSH keys, application secrets). Review AD logs if Kerberos/LDAP were touched.
- Add detections:
  - Alert on **nginx (or any web service) writing executable files into `/tmp`** and subsequent execution.
  - Alert on **execution from `/tmp`** combined with outbound HTTP to raw IPs.
  - Alert on unexpected writers to **`/var/log/*`** (especially uncommon process names like XIM).

**ipop3d thread (parallel validation)**
- Verify whether **ipop3d** execution is expected on 128.55.12.73 (service manager context, baseline). If not expected, treat as potential second foothold.
- Validate `/usr/local/libexec/ipop3d` integrity (hash vs package), and review POP3/DNS logs for anomalous patterns.
