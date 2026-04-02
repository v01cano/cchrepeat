## Graph graph_13 — Web-server–centric intrusion with temp-drop execution and HTTP C2

### 1) Executive summary (attack flow)
- **Initial access via web service:** A process labeled **nginx** on **128.55.12.73:80** handled inbound HTTP traffic and then **wrote a randomly named executable into `/tmp`** (`/tmp/pEja72mA`). This dropper-like behavior is atypical for standard nginx operations.
- **Drop-and-execute:** The dropped file **`/tmp/pEja72mA` was executed** as a process labeled **`pEja72mA`**, strongly indicating successful code execution in the web-server context (classic post-exploitation staging).
- **Command & Control:** The `pEja72mA` process established **outbound HTTP** to **53.158.101.118:80** (bidirectional send/receive), consistent with **beaconing/tasking or payload retrieval**.
- **Post-exploitation tooling indicators:** `pEja72mA` accessed **`/dev/random`** (entropy generation) and wrote **`/tmp/injectLog.txt`**, a high-signal artifact name suggesting **process injection workflow logging** (defense evasion / credential access / execution in another process).
- **Additional suspicious service channel:** Two separate **ipop3d** executions serviced external POP3 sessions to **128.55.12.118** while also performing DNS requests to **128.55.12.10:53**. This may be legitimate POP3 usage, but in this intrusion context it can also represent **service abuse for data movement/exfiltration** or attacker-enabled remote access.

---

### 2) Timeline (kill-chain phases → IOCs)
> Note: Exact timestamps are not provided; ordering is inferred from causal/graph relationships.

1. **Delivery (Web entry)**
   - **IOC:** `11C65665-...` (None nginx)
   - **Observed:** Inbound HTTP on **128.55.12.73:80** and near-immediate write of `/tmp/pEja72mA`.

2. **Exploitation (Dropper staged + executed)**
   - **IOC:** `E5A15412-...` (`/tmp/pEja72mA`)
   - **Observed:** File written by nginx and then executed (spawned/associated with `pEja72mA`).

3. **Command & Control (HTTP egress)**
   - **IOC:** `4FB0BFEA-...` (None pEja72mA)
   - **IOC:** `4FB30E44-...` (128.55.12.73:63341→53.158.101.118:80)
   - **Observed:** Outbound HTTP session with bidirectional traffic tied directly to `pEja72mA`.

4. **Actions on Objectives (Injection-oriented logging / likely stealth execution)**
   - **IOC:** `44CE72F2-...` (`/tmp/injectLog.txt`)
   - **Observed:** `pEja72mA` wrote a dedicated injection-themed log in `/tmp`.

5. **Potential secondary channel / data movement (POP3 service)**
   - **IOC:** `800D270A-...` (None ipop3d) + POP3 flow `128.55.12.73:110→128.55.12.118:45299`
   - **IOC:** `8B13F2F0-...` (None ipop3d) + POP3 flow `128.55.12.73:110→128.55.12.118:55490`
   - **Observed:** External POP3 sessions plus DNS activity; suspicious in isolation and noteworthy given confirmed web compromise.

**Missing/unclear phases (from leader report):** Reconnaissance, Weaponization, Installation/persistence (no explicit persistence artifacts captured).

---

### 3) IOC analysis table

| Node UUID | Label | Event | Phase/Reason | Related IOC | Key Evidence (why malicious / suspicious) |
|---|---|---|---|---|---|
| 11C65665-3DC3-11E8-A5CA-3FA3753A265A | None nginx | Web-facing nginx handled inbound :80, wrote `/tmp/pEja72mA`, and showed outbound HTTP to external IPs | **Delivery** (web service used to deliver/drop payload) | `E5A15412-...` `/tmp/pEja72mA` | **High-signal dropper pattern:** web server writing a random executable into `/tmp` followed by execution chain; outbound external HTTP from nginx context increases compromise likelihood. |
| E5A15412-68E0-FD54-A068-DD6114FD9040 | /tmp/pEja72mA | nginx wrote the file and it was executed as `pEja72mA` | **Exploitation** (drop-and-execute from `/tmp`) | `11C65665-...` None nginx | `/tmp` + random name + direct execute edge → classic post-exploitation staging; bridges web process to attacker code execution. |
| 4FB0BFEA-3F1C-11E8-A5CB-3FA3753A265A | None pEja72mA | Executed `/tmp/pEja72mA`, read `/dev/random`, wrote `/tmp/injectLog.txt`, and initiated outbound HTTP | **C2 / Installation-like init** (implant startup + egress) | `E5A15412-...` `/tmp/pEja72mA` | **Combined indicators:** execution from `/tmp` + entropy reads + injection log write + outbound HTTP to external IP; aligns with active implant behavior. |
| 4FB30E44-3F1C-11E8-A5CB-3FA3753A265A | 128.55.12.73:63341->53.158.101.118:80 | Outbound HTTP session to external IP (bidirectional traffic) tied to `pEja72mA` | **Command & Control** | `4FB0BFEA-...` None pEja72mA | Raw-IP HTTP egress + explicit process linkage (send/recv) → typical C2 channel. |
| 44CE72F2-30C7-E55C-8730-450E5CE558AE | /tmp/injectLog.txt | `pEja72mA` wrote an injection-themed log to `/tmp` | **Actions on Objectives** (injection workflow evidence) | `4FB0BFEA-...` None pEja72mA | Filename strongly suggests process injection activity; single-purpose temp artifact written by suspicious process. |
| 800D270A-3F3A-11E8-A5CB-3FA3753A265A | None ipop3d | Executed ipop3d, DNS to 128.55.12.10:53, POP3 session 128.55.12.73:110→128.55.12.118:45299 | **Actions on Objectives** (possible data movement via POP3) | `800D0FE9-...` POP3 netflow | External POP3 session plus service execution is not inherently malicious, but in context of confirmed compromise can indicate mailbox access/exfil or attacker-enabled access channel. |
| 8B13F2F0-3F47-11E8-A5CB-3FA3753A265A | None ipop3d | Executed ipop3d, DNS to 128.55.12.10:53, POP3 session 128.55.12.73:110→128.55.12.118:55490 | **Actions on Objectives** (possible exfil/interactive access) | `C0673518-...` `/usr/local/libexec/ipop3d` | Similar to prior ipop3d instance; repeated external POP3 sessions can be legitimate but merit validation for anomalous client/source and mailbox access patterns. |

---

### 4) Key IOCs (prioritized)
**High confidence malicious/suspicious (core intrusion chain)**
- **Host/Service:** 128.55.12.73 (nginx on :80)
- **Dropped executable:** `/tmp/pEja72mA` (UUID `E5A15412-...`)
- **Executed payload/process:** `pEja72mA` (UUID `4FB0BFEA-...`)
- **C2 netflow:** `128.55.12.73:63341 -> 53.158.101.118:80` (UUID `4FB30E44-...`)
- **Injection artifact:** `/tmp/injectLog.txt` (UUID `44CE72F2-...`)

**Secondary/needs validation (possible service abuse channel)**
- **External client:** 128.55.12.118 (POP3 client connecting to 128.55.12.73:110)
- **Service binary path:** `/usr/local/libexec/ipop3d` (presented as benign in file-node neighborhood but still important to integrity-check in this incident context)

---

### 5) Mermaid diagram (key IOC relationships)
```mermaid
graph TD
  classDef attacker fill:#ffd7d7,stroke:#b30000,stroke-width:1px;
  classDef proc fill:#e8f0ff,stroke:#1f4acc,stroke-width:1px;
  classDef file fill:#fff7db,stroke:#8a6d00,stroke-width:1px;
  classDef net fill:#e7fff1,stroke:#0b6b2a,stroke-width:1px;
  classDef host fill:#f2f2f2,stroke:#555,stroke-width:1px;

  Attacker[Attacker]:::attacker
  VictimHost[VictimHost<br>128_55_12_73]:::host
  NginxProc[NginxProc<br>nginx_11C6566]:::proc
  DropFile[MaliciousFile<br>tmp_pEja72mA]:::file
  PayloadProc[PayloadProc<br>pEja72mA_4FB0BFE]:::proc
  InjectLog[Artifact<br>tmp_injectLog]:::file
  C2Server[C2Server<br>53_158_101_118_80]:::net
  Pop3Svc[Pop3Service<br>ipop3d_800D270]:::proc
  Pop3Client[Pop3Client<br>128_55_12_118]:::net

  Attacker -->|Exploit via HTTP_80| VictimHost
  VictimHost -->|Web service context| NginxProc
  NginxProc -->|Write dropper| DropFile
  DropFile -->|Execute| PayloadProc
  PayloadProc -->|HTTP beacon_tasking| C2Server
  PayloadProc -->|Write injection log| InjectLog
  Pop3Client -->|POP3 session to 110| Pop3Svc
  Pop3Svc -->|Possible data movement| Pop3Client
```
**Flow explanation:** Attacker traffic reaches the nginx service on 128.55.12.73, which drops and executes `/tmp/pEja72mA` (pEja72mA), leading to HTTP C2 with 53.158.101.118 and injection-related logging, with separate ipop3d POP3 sessions potentially used for data access/exfiltration.

---

### 6) Recommended next steps / containment guidance

**Immediate containment (priority)**
1. **Isolate host 128.55.12.73** from the internet (or at least block egress) to prevent continued C2/exfil.
2. **Block network indicators** at perimeter and EDR:
   - `53.158.101.118:80` (C2)
   - Consider temporary monitoring/controls on POP3 traffic between `128.55.12.73:110` and `128.55.12.118` until legitimacy is confirmed.
3. **Quarantine artifacts** (preserve for forensics before deletion):
   - `/tmp/pEja72mA`
   - `/tmp/injectLog.txt`

**Investigation / verification (high value pivots)**
1. **Collect and analyze `/tmp/pEja72mA`:** hash, file type (ELF/script), strings, packer indicators; detonate in sandbox if allowed.
2. **Retrieve `/tmp/injectLog.txt` contents:** identify target PIDs/process names, success/failure codes, and any harvested material markers.
3. **Pull nginx access/error logs** around the drop time to identify the **delivering request** (URI, method, source IP, user-agent) and confirm the initial vector.
4. **Obtain HTTP telemetry** for the C2 flow (Host header, URIs, user-agent, response sizes, periodicity) to classify beacon vs download vs exfil.
5. **Validate ipop3d legitimacy vs abuse:**
   - Confirm whether POP3 is expected on this host.
   - Review authentication logs / mailbox access patterns for sessions from `128.55.12.118`.
   - Integrity-check `/usr/local/libexec/ipop3d` (hash/mtime/package provenance).

**Eradication / recovery**
- If compromise is confirmed: rotate credentials potentially exposed via injection or mailbox access; rebuild the web server from known-good images; patch/mitigate the vulnerable web entry point (nginx module/app backend on localhost:9000 if applicable).
- Add detections for: **nginx writing executables to `/tmp`**, **execution from `/tmp`**, and **raw-IP HTTP egress from non-browser processes**.
