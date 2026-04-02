## Graph graph_6

### 1) Executive Summary (Attack Flow)

Host **128.55.12.73** shows a multi-step intrusion consistent with **web-entry → drop-and-execute → HTTP C2 → LOLBIN-driven follow-on comms and probing**.

- **Initial access / delivery:** A process labeled **nginx** accepted inbound HTTP on **:80** and relayed traffic to a local service **127.0.0.1:9000**, while also writing a suspicious executable-looking file **/tmp/vUgefal**.
- **Exploitation & execution:** **/tmp/vUgefal** was subsequently **executed** as process **vUgefal**, strongly indicating an attacker-controlled write-to-disk followed by execution.
- **C2 establishment:** **vUgefal** immediately performed **short-lived outbound HTTP check-ins** to **139.123.0.113:80** and **61.167.39.128:80**, and accessed **/dev/random** (likely for entropy/session IDs/crypto).
- **Sustained outbound activity via LOLBIN:** The host repeatedly executed **/usr/local/bin/links** (text-mode web client) and generated outbound HTTP to multiple external IPs, while creating/using `.links` artifacts (e.g., **/home/user/.links/links.h0**, **/home/user/.links/socket**).
- **Anomalous low-port probing/covert channel:** Multiple external destinations were contacted on **destination port 1** (e.g., **207.25.80.123:1**, **167.127.109.21:1**, **216.66.26.25:1**, **207.138.235.231:1**, **64.236.91.22:1**, **13.37.4.3:1**), consistent with probing, port-knocking, or a nonstandard beacon channel.
- **Potential data movement:** At least one outbound HTTP flow (**128.55.12.73:38169 → 207.138.235.231:80**) showed a **local READ → network WRITE** pattern, consistent with **C2 task output upload or exfiltration**, though file-level provenance is not fully resolved.

> Note on verdict confidence: Some individual netflows were labeled BENIGN in isolation by prior determinations, but **the combined chain** (web dropper → /tmp execution → immediate external HTTP + repeated links-driven external comms + port-1 probing) strongly supports **malicious campaign activity**.

---

### 2) Timeline (Kill-Chain Phases → Key IOCs)

> Ordered chronologically based on the observed campaign narrative.

1. **Delivery / Initial Access (web-facing service)**
   - **674D8313-390A-11E8-BF66-D9AA8AFF4A69 (None nginx)**: inbound HTTP on **128.55.12.73:80** relayed to **127.0.0.1:9000**, and writes **/tmp/vUgefal**.

2. **Exploitation (write-to-disk enabling exec)**
   - **F77E454D-CA07-6B5D-87CA-9EFDCD6BA3ED (/tmp/vUgefal)**: written by nginx and then executed (drop-and-execute).

3. **Installation / Execution (payload runtime setup)**
   - **D3822AFC-39AF-11E8-BF66-D9AA8AFF4A69 (None vUgefal)**: executes from **/tmp**, reads **/dev/random**, writes additional files (unresolved), then initiates external communications.

4. **Command & Control (HTTP over 80)**
   - **D384652A-39AF-11E8-BF66-D9AA8AFF4A69 (128.55.12.73:19857→139.123.0.113:80)**: bidirectional HTTP associated with vUgefal.
   - **323ED9A0-39B1-11E8-BF66-D9AA8AFF4A69 (128.55.12.73:17330→61.167.39.128:80)**: short-lived outbound HTTP consistent with beacon/check-in.

5. **Command & Control / Execution via LOLBIN (links)**
   - Repeated executions of **/usr/local/bin/links** with outbound HTTP to multiple external IPs:
     - **45D0AB76 / 46000973** → **207.138.235.231:80**
     - **5D2E78BD / 5D41C713** → **207.25.80.123:80**
     - **4C2CB21A / 4C40C094** → **64.236.91.22:80**
     - **6146F4D0 / 615C1E31** → **216.66.26.25:80**
     - **C4055AF1 / C417F977** → **167.127.109.21:80**
     - **DED1A465** → multiple sessions to **209.88.90.8:80** plus updates to **/home/user/.links/links.h0**

6. **Reconnaissance / Covert probing (destination port 1)**
   - Repeated outbound to external IPs on **port 1**, often preceded by UDP/53 activity:
     - **207.25.80.123:1** (e.g., **5D410EAF**, **5D415DC7**, **5D41369F**)
     - **167.127.109.21:1** (e.g., **6675FF52**, **C41709A1**)
     - **216.66.26.25:1** (e.g., **615B6469**, **615BB251**)
     - **207.138.235.231:1** (e.g., **45FEFE6F**, **45FF8800**)
     - **64.236.91.22:1** (e.g., **4C4049F3**, **4C3FFFF4**)
     - **13.37.4.3:1** (e.g., **5165A0CE**, **516548D2**)

7. **Actions on Objectives (suspected exfil / task output upload)**
   - **46000973 (128.55.12.73:38169→207.138.235.231:80)**: READ→WRITE→CLOSE pattern suggests possible data movement; requires content/volume correlation.

---

### 3) IOC Analysis Table

| Node UUID | Label | Event | Phase/Reason | Related IOC | Key Evidence / Malicious Rationale |
|---|---|---|---|---|---|
| 674D8313-390A-11E8-BF66-D9AA8AFF4A69 | None nginx | Accepted inbound HTTP on :80, relayed to 127.0.0.1:9000; wrote /tmp/vUgefal; outbound HTTP seen | **Delivery / C2 proxying** | DE7C9B73-39A6-11E8-BF66-D9AA8AFF4A69 (127.0.0.1→127.0.0.1:9000) | Web-facing process performing **relay to localhost service** + **drops /tmp payload** is consistent with exploitation/delivery chain. Outbound HTTP by nginx is atypical unless explicitly configured as proxy and should be validated. |
| F77E454D-CA07-6B5D-87CA-9EFDCD6BA3ED | /tmp/vUgefal | nginx wrote it; then executed as vUgefal | **Exploitation / Execution** | 674D8313-390A-11E8-BF66-D9AA8AFF4A69 (None nginx) | Strong **drop-and-execute** pattern from **/tmp** with random name; web server writing executable content is high-confidence malicious. |
| D3822AFC-39AF-11E8-BF66-D9AA8AFF4A69 | None vUgefal | Executed /tmp/vUgefal; read /dev/random; outbound HTTP to external IPs | **Installation / Execution** | F77E454D-CA07-6B5D-87CA-9EFDCD6BA3ED (/tmp/vUgefal) | Execution from /tmp + immediate network beacons + entropy reads is characteristic of malware initialization (IDs/crypto) and C2 bootstrap. |
| D384652A-39AF-11E8-BF66-D9AA8AFF4A69 | 128.55.12.73:19857→139.123.0.113:80 | vUgefal bidirectional HTTP session | **Command & Control** | D3822AFC-39AF-11E8-BF66-D9AA8AFF4A69 (None vUgefal) | Outbound HTTP from suspicious process context with send/recv semantics supports C2 callback/tasking over web ports. |
| 323ED9A0-39B1-11E8-BF66-D9AA8AFF4A69 | 128.55.12.73:17330→61.167.39.128:80 | vUgefal short-lived send/close | **Command & Control** | D3822AFC-39AF-11E8-BF66-D9AA8AFF4A69 (None vUgefal) | Short-lived outbound HTTP is consistent with beacon/check-in or lightweight staging; suspicious due to /tmp payload origin. |
| C939CE42-5CBC-D053-BC5C-0E6373D04654 | /usr/local/bin/links | Executed repeatedly (9) | **LOLBIN usage (Recon/C2 enabler)** | (various links subjects) | Legit binary can be dual-use; repeated executions in compromise context + paired outbound HTTP to many external IPs suggests abuse for retrieval/tasking. |
| 45D0AB76-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Spawned links; used /home/user/.links/socket; HTTP to 207.138.235.231:80 | **Command & Control** | 46000973-39AD-11E8-BF66-D9AA8AFF4A69 (128.55.12.73→207.138.235.231:80) | `links` used as network client to fixed external IP; `.links/socket` indicates possible automation/control channel. |
| 46000973-39AD-11E8-BF66-D9AA8AFF4A69 | 128.55.12.73:38169→207.138.235.231:80 | Outbound HTTP with READ→WRITE→CLOSE | **C2 / Suspected Exfil** | 45D0AB76-39AD-11E8-BF66-D9AA8AFF4A69 (None links) | READ then WRITE to external HTTP suggests sending collected output/task results; validate bytes out and preceding file reads for exfil confirmation. |
| 5D2E78BD-39AD-11E8-BF66-D9AA8AFF4A69 | None links | links execution + HTTP to 207.25.80.123:80 | **Command & Control** | 5D41C713-39AD-11E8-BF66-D9AA8AFF4A69 (128.55.12.73→207.25.80.123:80) | Scriptable browser generating direct-to-IP HTTP is consistent with C2/payload retrieval rather than ordinary user browsing. |
| 5D41C713-39AD-11E8-BF66-D9AA8AFF4A69 | 128.55.12.73:53984→207.25.80.123:80 | Outbound HTTP read/write/close | **Command & Control** | 5D2E78BD-39AD-11E8-BF66-D9AA8AFF4A69 (None links) | Completed HTTP exchange with data transfer semantics; suspicious endpoint and tooling context (links + other anomalies). |
| 4C2CB21A-39AD-11E8-BF66-D9AA8AFF4A69 | None links | links execution + HTTP to 64.236.91.22:80 | **Command & Control** | 4C40C094-39AD-11E8-BF66-D9AA8AFF4A69 (128.55.12.73→64.236.91.22:80) | Multiple external HTTP endpoints used by same tool suggests distributed infrastructure; verify host headers/URIs. |
| 4C40C094-39AD-11E8-BF66-D9AA8AFF4A69 | 128.55.12.73:50247→64.236.91.22:80 | Outbound HTTP with read/write | **Command & Control** | 4C2CB21A-39AD-11E8-BF66-D9AA8AFF4A69 (None links) | Bidirectional flow indicates actual app-layer exchange; suspicious in combination with port-1 probing elsewhere. |
| 6146F4D0-39AD-11E8-BF66-D9AA8AFF4A69 | None links | links execution + HTTP to 216.66.26.25:80 | **Command & Control** | 615C1E31-39AD-11E8-BF66-D9AA8AFF4A69 (128.55.12.73→216.66.26.25:80) | Another external HTTP endpoint used by links; suggests C2 rotation or staging.
| 615C1E31-39AD-11E8-BF66-D9AA8AFF4A69 | 128.55.12.73:20892→216.66.26.25:80 | Outbound HTTP read/write/close | **Command & Control / possible data transfer** | 6146F4D0-39AD-11E8-BF66-D9AA8AFF4A69 (None links) | Completed session with data exchange; investigate for periodicity and payload sizes. |
| C4055AF1-39AD-11E8-BF66-D9AA8AFF4A69 | None links | links execution + HTTP to 167.127.109.21:80 | **Command & Control** | C417F977-39AD-11E8-BF66-D9AA8AFF4A69 (128.55.12.73→167.127.109.21:80) | Multiple sessions to same external IP suggest recurring retrieval/beaconing.
| C417F977-39AD-11E8-BF66-D9AA8AFF4A69 | 128.55.12.73:57436→167.127.109.21:80 | Outbound HTTP read/write/close | **Command & Control / Delivery (staging)** | C4055AF1-39AD-11E8-BF66-D9AA8AFF4A69 (None links) | Request/response-like behavior with close; could be payload retrieval or task polling.
| 58A3BD0B-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Repeated UDP/53 exchanges to 128.55.12.10 | **C2 support (DNS)** | 58A5B29F-39AD-11E8-BF66-D9AA8AFF4A69 (localhost→128.55.12.10:53) | Multiple send/recv cycles to a specific resolver can support beaconing/tunneling; confirm via DNS logs (domains, record types, entropy). |
| DEE34F1D-39AD-11E8-BF66-D9AA8AFF4A69 | localhost:-1→209.88.90.8:1 | Outbound to port 1 then closed | **C2 / probing** | DEE00AB7-39AD-11E8-BF66-D9AA8AFF4A69 (None links) | Destination **port 1** is anomalous; short-lived/close-only telemetry fits reachability test or covert channel attempt. |
| 5D410EAF-39AD-11E8-BF66-D9AA8AFF4A69 | localhost:-1→207.25.80.123:1 | Outbound to port 1 | **C2 / probing** | 5D3EED61-39AD-11E8-BF66-D9AA8AFF4A69 (None links) | Repeated port-1 attempts to a host also contacted on :80 suggests dual-channel probing or custom beacon handshake.
| C41709A1-39AD-11E8-BF66-D9AA8AFF4A69 | localhost:-1→167.127.109.21:1 | Outbound probe then close | **Reconnaissance** | C413D852-39AD-11E8-BF66-D9AA8AFF4A69 (None links) | Port-1 traffic is consistent with probe/scan-like activity; validate transport (TCP/UDP), packet counts, and whether it precedes :80 sessions.

---

### 4) Mermaid Diagram (Key IOC Relationships)

```mermaid
graph TD
  Attacker[Attacker<br>External]:::attacker
  NginxProc[NginxProc<br>nginx_masq]:::process
  LocalSvc[LocalService<br>127_0_0_1_9000]:::service
  DropFile[MaliciousFile<br>tmp_vUgefal]:::malware
  Payload[MalwareProcess<br>vUgefal]:::malware
  C2_1[C2_Server1<br>139_123_0_113_80]:::c2
  C2_2[C2_Server2<br>61_167_39_128_80]:::c2
  LinksProc[LOLBIN_Process<br>links]:::process
  C2_HTTPA[C2_HTTPA<br>207_138_235_231_80]:::c2
  C2_HTTPB[C2_HTTPB<br>167_127_109_21_80]:::c2
  Probe[Port1_Probing<br>dst_port_1]:::probe

  Attacker -->|HTTP requests to :80| NginxProc
  NginxProc -->|Relays traffic| LocalSvc
  NginxProc -->|Drops file| DropFile
  DropFile -->|Executes| Payload
  Payload -->|HTTP beacon| C2_1
  Payload -->|HTTP beacon| C2_2
  Payload -->|Spawns/Drives| LinksProc
  LinksProc -->|HTTP sessions| C2_HTTPA
  LinksProc -->|HTTP sessions| C2_HTTPB
  LinksProc -->|Connectivity tests| Probe

  classDef attacker fill:#111827,color:#fff,stroke:#111827;
  classDef process fill:#e5e7eb,color:#111827,stroke:#374151;
  classDef service fill:#dbeafe,color:#111827,stroke:#1d4ed8;
  classDef malware fill:#fee2e2,color:#111827,stroke:#b91c1c;
  classDef c2 fill:#ffedd5,color:#111827,stroke:#c2410c;
  classDef probe fill:#fef3c7,color:#111827,stroke:#b45309;
```

This diagram summarizes the observed campaign: external HTTP traffic enters via an nginx-like service, drops and executes **/tmp/vUgefal**, which beacons over HTTP and drives additional `links`-based outbound C2 and port-1 probing.

---

### 5) Recommended Next Steps / Containment Guidance

**Immediate containment (high priority):**
1. **Isolate host 128.55.12.73** from the internet (or at minimum block outbound to listed external IOCs) to stop C2/exfil.
2. **Block/monitor egress** to:
   - **139.123.0.113:80**, **61.167.39.128:80**
   - **207.138.235.231:80**, **207.25.80.123:80**, **64.236.91.22:80**, **216.66.26.25:80**, **167.127.109.21:80**, **209.88.90.8:80**
   - **Any outbound to destination port 1** (especially to **207.25.80.123**, **167.127.109.21**, **216.66.26.25**, **207.138.235.231**, **64.236.91.22**, **13.37.4.3**, **209.88.90.8**)

**Host triage / forensics (confirm compromise & scope):**
1. **Acquire and analyze `/tmp/vUgefal`**:
   - Hashes (SHA256), strings, file type, compile metadata, YARA scan.
   - Timestamps and ownership; verify which **nginx user/worker** created it.
2. **Validate nginx legitimacy vs masquerade:**
   - Process executable path, hash, command line, parent, loaded modules.
   - Confirm whether nginx is configured as a reverse proxy to **127.0.0.1:9000** and whether that upstream is expected.
3. **Identify the listener on `127.0.0.1:9000`:**
   - Map PID → binary path → parent chain; check if it is a backdoor or unexpected service.
4. **Inspect `.links` artifacts**:
   - Review contents and timeline of **/home/user/.links/links.h0**; extract visited URLs.
   - Investigate **/home/user/.links/socket** usage and whether another process was controlling links.
5. **Check for persistence and follow-on payloads:**
   - Cron/systemd units, `/etc/rc*`, user shell profiles, `~/.ssh/authorized_keys`, web roots.
   - Search for additional `/tmp/*` executables and recently modified binaries under `/usr/local/bin`.

**Network validation (C2 vs benign web):**
1. Pull HTTP metadata (Host header, URI, User-Agent, bytes in/out) for the key flows:
   - vUgefal → **139.123.0.113:80**, **61.167.39.128:80**
   - links → **207.138.235.231:80**, **167.127.109.21:80**, **207.25.80.123:80**, etc.
2. Confirm whether **port-1 traffic** is real (TCP vs UDP, flags, bytes/packets) vs telemetry artifact.
3. Validate DNS traffic to **128.55.12.10:53**:
   - Domains queried, record types, entropy/length distributions, response sizes.

**Detection engineering / hunting:**
- Alert on **web server processes writing executables in /tmp** and subsequent exec.
- Alert on **execution from /tmp** with immediate outbound HTTP.
- Alert on **`/usr/local/bin/links`** used non-interactively or spawning repeated external HTTP sessions.
- Block/alert on outbound connections to **destination port 1**.

---

### Analyst Notes (Gaps / What’s Missing)

- **Weaponization** is not visible in host telemetry (expected).
- **Actions on Objectives** are suggested (READ→WRITE HTTP), but **explicit exfil targets** are not identified due to unresolved `file::None` artifacts; resolving those file nodes and correlating to netflow bytes is required to confirm data theft.
