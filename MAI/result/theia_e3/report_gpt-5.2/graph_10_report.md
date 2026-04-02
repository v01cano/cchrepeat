# Incident Report — graph_10 (Host 128.55.12.110)

## 1) Executive summary (attack flow)

- **Initial execution / masquerade:** A suspicious binary named **`firefox`** executed from a user Downloads directory (**`/home/admin/Downloads/firefox/firefox`**), an atypical location for a trusted browser install and consistent with a trojanized/portable bundle.
- **Stage-1 C2 / delivery:** The fake Firefox process established repeated **HTTP/80** sessions to **`146.153.68.151:80`** (netflows **`128.55.12.110:44354->146.153.68.151:80`** and **`128.55.12.110:44411->146.153.68.151:80`**), consistent with **beaconing and/or staged retrieval** of follow-on content.
- **Discovery and host profiling:** During execution, the stage-1 process accessed **`/etc/passwd`** and **`/etc/group`** (account/group enumeration) and entropy sources (e.g., **`/dev/urandom`**), consistent with implant initialization and discovery.
- **Stage-2 payloads dropped and executed:** The stage-1 binary **wrote and launched** two follow-on executables in the admin home directory: **`/home/admin/profile`** and **`/home/admin/clean`** (classic *drop-and-execute* chain).
- **Stage-2 C2 / exfil channel:** Both stage-2 payloads established HTTP communications to a second external endpoint **`161.116.88.72:80`** (netflows **`128.55.12.110:45668->161.116.88.72:80`** and **`128.55.12.110:45226->161.116.88.72:80`**), consistent with **tasking and potential exfiltration**.
- **Actions on objectives:** `/home/admin/clean` accessed **`/root`** and **`/root/Documents`** and then transmitted data over HTTP to **`161.116.88.72:80`**, strongly indicating **collection and possible exfiltration** from privileged locations.
- **Defense evasion / anti-forensics:** Multiple subject instances appear as **`(deleted)`** (e.g., `/home/admin/clean (deleted)` and `/home/admin/profile (deleted)`), consistent with **unlink-after-exec / cleanup** tradecraft. `/home/admin/profile (deleted)` also wrote to **`/var/log/xdev`**, likely to **masquerade attacker state as a log artifact**.
- **Privileged host change observed:** `sudo` executed `sysctl` and modified **`/proc/sys/vm/dirty_ratio`** (kernel VM tunable). This could be benign admin action, but in this intrusion context may represent **attacker “environment shaping”**.

---

## 2) Timeline by kill-chain phase (with key IOCs)

> Note: Exact timestamps are not present in the provided telemetry; ordering is reconstructed from causal relationships (write→execute, process lineage) and phase assignments.

### Phase: Exploitation / Execution (initial on-host activation)
- **IOC:** `/home/admin/Downloads/firefox/firefox` executed and began abnormal activity.
  - Related IOCs: **`80370C6E-42AD-...`**, **`80370C6E-7BAD-...`**

### Phase: Delivery (HTTP-based staging)
- **Netflow:** **`128.55.12.110:44354->146.153.68.151:80`** (C2/delivery)
  - IOC: **`80370C6E-42AD-9299-4497-500000000040`**
- **Netflow:** **`128.55.12.110:44411->146.153.68.151:80`** (repeated HTTP transactions)
  - IOC: **`80370C6E-7BAD-9299-4497-500000000040`**

### Phase: Reconnaissance / Discovery (local enumeration & profiling)
- Stage-1: `firefox` reads **`/etc/passwd`**, **`/etc/group`** (account/group discovery)
  - IOC examples: **`5818FF2A-...`**, **`5318F12A-...`**, **`EB1F2430-...`**
- Stage-2: `profile` and `clean` read **`/sys/devices/system/cpu/online`** (host profiling)
  - IOC examples: **`FC1F9E30-...`**, **`6918A92B-...`**

### Phase: Weaponization (on-host staging of second-stage payloads)
- `firefox` drops and executes:
  - **`/home/admin/profile`** — IOC: **`0100D00F-5EC5-0600-0000-0000697C471C`**
  - **`/home/admin/clean`** — IOC: **`0100D00F-44C5-0600-0000-00006E15B00E`**

### Phase: Command & Control (primary external control channels)
- Stage-1 C2:
  - **`146.153.68.151:80`** via stage-1 `firefox`
    - IOCs: **`80370C6E-42AD-...`**, **`80370C6E-7BAD-...`**
- Stage-2 C2:
  - **`161.116.88.72:80`** via `profile` and `clean`
    - IOCs: **`80370C6E-64B2-...`**, **`80370C6E-AAB0-...`**

### Phase: Actions on Objectives (collection / suspected exfiltration)
- `clean (deleted)` opens **`/root`** and **`/root/Documents`**, then sends data to **`161.116.88.72:80`**
  - IOC: **`7D18A12C-...`** (opens `/root/Documents` + transmits)

### Phase: Installation / Environment shaping (privileged modification)
- `sudo` runs `sysctl` and writes **`/proc/sys/vm/dirty_ratio`**
  - IOC: **`D241214E-...`**

### Phase: Defense evasion / Anti-forensics
- Self-deletion / deleted execution contexts:
  - `/home/admin/clean (deleted)` and `/home/admin/profile (deleted)` maintain network traffic while deleted.
- Suspicious log-path write:
  - `/home/admin/profile (deleted)` writes **`/var/log/xdev`**
    - IOC: **`26200C31-...`** and file IOC **`0100D00F-1D12-...`**

---

## 3) IOC analysis table

| Node UUID | Label | Event | Phase/Reason | Related IOC | Key Evidence (why malicious) |
|---|---|---|---|---|---|
| 5818FF2A-0000-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | Reads `/etc/passwd` and `/etc/group`; connects HTTP to 146.153.68.151:80 | Recon (user/group discovery) + C2 prep | 80370C6E-42AD-... (44354→146.153.68.151:80) | **Masquerade path** (Downloads), **account enumeration**, then **external HTTP** to fixed IP:80. |
| 80370C6E-42AD-9299-4497-500000000040 | 128.55.12.110:44354->146.153.68.151:80 | Outbound HTTP send/recv by Downloads `firefox` | Delivery / C2 | /home/admin/Downloads/firefox/firefox | Concrete **external HTTP/80** tied to suspicious executable; repeated sends suggest beaconing/tasking. |
| 80370C6E-7BAD-9299-4497-500000000040 | 128.55.12.110:44411->146.153.68.151:80 | Repeated HTTP transactions by Downloads `firefox` | Delivery (stage retrieval) | /home/admin/Downloads/firefox/firefox | **Repeated HTTP** from nonstandard “firefox” suggests **payload delivery** or C2 polling. |
| 0100D00F-5EC5-0600-0000-0000697C471C | /home/admin/profile | Dropped by Downloads `firefox` and executed | Weaponization (staged payload) | F71F9730-... (/Downloads/firefox/firefox) | **Write→execute chain** from suspicious launcher; filename resembles benign “profile” but is executed. |
| FB1F9E30-0000-0000-0000-000000000020 | /home/admin/profile | Executes; forks; reads `/dev/urandom`; HTTP to 161.116.88.72:80 | C2 / Execution | 80370C6E-64B2-... (45668→161.116.88.72:80) | Home-directory executable establishes **bidirectional HTTP**; `/dev/urandom` suggests session/crypto material; clone bursts align with implant behavior. |
| 80370C6E-64B2-A174-5848-500000000040 | 128.55.12.110:45668->161.116.88.72:80 | HTTP send/recv for `/home/admin/profile` | Command & Control | /home/admin/profile | External IP:80 plus repeated send activity and **deleted subject instances** strongly indicate C2/exfil channel. |
| 26200C31-0000-0000-0000-000000000020 | /home/admin/profile (deleted) | Writes `/var/log/xdev` and sends HTTP to 161.116.88.72:80 | C2 + Defense Evasion | 0100D00F-1D12-... (/var/log/xdev) | **Deleted executable** performing **log-path masquerade write** and external comms: consistent with stealth state/staging and anti-forensics. |
| 0100D00F-1D12-1E00-0000-00009F8F0C12 | /var/log/xdev | Open/write by `/home/admin/profile (deleted)` | Installation / Defense Evasion | 26200C31-... | Nonstandard log name; written by deleted home-directory payload (not system logger) → likely attacker state/staging artifact. |
| 0100D00F-44C5-0600-0000-00006E15B00E | /home/admin/clean | Dropped by Downloads `firefox` and executed | Weaponization (staged tool) | 64189C2B-... (/Downloads/firefox/firefox) | Another **write→execute** chain; name “clean” suggests cleanup utility; later behavior confirms. |
| 6818A92B-0000-0000-0000-000000000020 | /home/admin/clean | Executes; forks many processes; C2 to 161.116.88.72:80 | C2 | 80370C6E-AAB0-... (45226→161.116.88.72:80) | Home-directory binary initiating **external HTTP** with many short-lived clones; consistent with beacon/worker architecture. |
| 80370C6E-AAB0-A174-5848-500000000040 | 128.55.12.110:45226->161.116.88.72:80 | HTTP send/recv tied to `/home/admin/clean` | Command & Control | /home/admin/clean | Repeated sends from **`/home/admin/clean (deleted)`** instances (x16) suggests automated beacon/exfil loop + anti-forensics. |
| 7D18A12C-0000-0000-0000-000000000020 | /home/admin/clean (deleted) | Opens `/root/Documents` and transmits to 161.116.88.72:80 | Actions on Objectives | 80370C6E-AAB0-... | **Sensitive path access** under `/root` followed by **external HTTP egress**; deleted process indicates concealment after collection. |
| 79188C2C-0000-0000-0000-000000000020 | /home/admin/clean (deleted) | Opens `/root` and initiates outbound HTTP | Actions on Objectives / Defense Evasion | 80370C6E-AAB0-... | Privileged directory access by deleted home-directory tool + outbound comms → collection + reporting/exfil. |
| D241214E-0000-0000-0000-000000000020 | /usr/bin/sudo | Executes `sysctl`; writes `/proc/sys/vm/dirty_ratio` | Installation (privileged config change) | /sbin/sysctl, /proc/sys/vm/dirty_ratio | Kernel tunable modification under sudo in intrusion window; could support throughput/impact; needs validation via logs/argv. |

---

## 4) Graph scope

## Graph graph_10

### Campaign narrative (condensed)
1. **User-context execution** of a suspicious Firefox-labeled binary from **`/home/admin/Downloads/firefox/firefox`**.
2. **Stage-1 HTTP comms** to **`146.153.68.151:80`** (two flows), alongside **user/group enumeration** via `/etc/passwd` and `/etc/group`.
3. **Drop-and-execute** of stage-2 payloads: **`/home/admin/profile`** and **`/home/admin/clean`**.
4. **Stage-2 HTTP comms** to **`161.116.88.72:80`** from both payloads.
5. **Collection from privileged locations** (`/root`, `/root/Documents`) by `clean`, followed by outbound HTTP traffic to the stage-2 endpoint.
6. **Defense evasion**: processes appear as **(deleted)** during/after network activity; **`/var/log/xdev`** written as a stealth artifact.
7. **Privileged tuning**: `sudo` modifies `vm.dirty_ratio`.

**Benign context callouts:** Several LOCAL:0→NA:0 socket flows and desktop daemons were determined BENIGN; the malicious narrative primarily relies on **concrete external IP netflows** (146.153.68.151:80 and 161.116.88.72:80) and the **write→execute staging chain**.

---

## 5) Mermaid relationship diagram (key IOCs)

```mermaid
graph TD
  Attacker[Attacker<br>Unknown]:::actor

  FirefoxDropper[MaliciousProcess<br>Downloads_firefox]:::proc
  C2Stage1[C2_Server1<br>146_153_68_151_80]:::c2

  DropProfile[MaliciousFile<br>home_admin_profile]:::file
  ProcProfile[MaliciousProcess<br>home_admin_profile]:::proc

  DropClean[MaliciousFile<br>home_admin_clean]:::file
  ProcClean[MaliciousProcess<br>home_admin_clean]:::proc

  C2Stage2[C2_Server2<br>161_116_88_72_80]:::c2

  RootDocs[SensitiveData<br>root_Documents]:::data
  LogXdev[StealthArtifact<br>var_log_xdev]:::file
  SudoSysctl[PrivilegedAction<br>sudo_sysctl_dirty_ratio]:::priv

  Attacker -->|User delivers trojanized bundle| FirefoxDropper
  FirefoxDropper -->|HTTP beacon / retrieve tasks| C2Stage1
  FirefoxDropper -->|Drop and execute| DropProfile
  DropProfile -->|Execute| ProcProfile
  FirefoxDropper -->|Drop and execute| DropClean
  DropClean -->|Execute| ProcClean
  ProcProfile -->|HTTP C2| C2Stage2
  ProcProfile -->|Write masquerade log| LogXdev
  ProcClean -->|Access sensitive data| RootDocs
  ProcClean -->|HTTP exfil / C2| C2Stage2
  ProcClean -->|Anti-forensics delete on disk| ProcClean
  ProcProfile -->|Anti-forensics delete on disk| ProcProfile
  ProcClean -->|Possible environment shaping| SudoSysctl

  classDef actor fill:#f7f7f7,stroke:#333,stroke-width:1px;
  classDef proc fill:#ffe6e6,stroke:#b30000,stroke-width:1px;
  classDef file fill:#fff2cc,stroke:#b38600,stroke-width:1px;
  classDef c2 fill:#e6f2ff,stroke:#005a9c,stroke-width:1px;
  classDef data fill:#f0e6ff,stroke:#5a2ca0,stroke-width:1px;
  classDef priv fill:#e6ffe6,stroke:#1f7a1f,stroke-width:1px;
```

Attack flow explanation: a trojanized Firefox executed from Downloads beacons to **146.153.68.151**, drops **profile/clean** stage-2 payloads that communicate with **161.116.88.72**, access privileged data (e.g., `/root/Documents`), write a stealth log artifact (`/var/log/xdev`), and delete artifacts for evasion.

---

## 6) Recommended next steps / containment guidance

### Immediate containment (high priority)
- **Isolate host 128.55.12.110** from the network (or at minimum block egress) to prevent continued C2/exfil.
- **Block/denylist outbound traffic** to:
  - **146.153.68.151:80**
  - **161.116.88.72:80**
  at perimeter firewalls/proxies and host-based controls.
- **Quarantine artifacts** (if still present):
  - `/home/admin/Downloads/firefox/firefox`
  - `/home/admin/profile`
  - `/home/admin/clean`
  - `/var/log/xdev`

### Forensic validation & scoping
- **Recover deleted binaries** (`profile`, `clean`, and the trojanized `firefox`) from:
  - EDR file cache, filesystem journal, backups/snapshots, or unallocated space.
  - Compute hashes, run strings/YARA, and identify hardcoded URLs/paths.
- **Inspect HTTP metadata** (proxy/pcap) for both external endpoints:
  - Host header / URI, User-Agent, response sizes, timing periodicity.
  - Confirm whether responses from **146.153.68.151** contain payload bytes that map to `/home/admin/profile` and `/home/admin/clean`.
  - Compare bytes-out vs bytes-in on **161.116.88.72** flows to estimate exfil.
- **Determine what was accessed under `/root/Documents`**:
  - Enumerate file open/read events, correlate file sizes with outbound bytes on **`80370C6E-AAB0-...`**.
- **Investigate `/var/log/xdev`**:
  - Check file ownership, permissions, timestamps, and contents (high entropy/config blobs).
  - Search for references to `xdev` in cron/systemd/shell init scripts to confirm persistence/state usage.
- **Validate the privileged sysctl change**:
  - Review `/var/log/auth.log` (sudo) and shell history (if available) for the exact command line.
  - Check current `vm.dirty_ratio` and whether it was reverted.

### Enterprise-wide hunting
- Hunt for the same indicators across endpoints:
  - Execution from `~/Downloads/firefox/firefox`-like paths.
  - Files named `profile` or `clean` executed from home directories.
  - Connections to **146.153.68.151:80** and **161.116.88.72:80**.
  - Writes to **`/var/log/xdev`** or similar nonstandard log filenames.

### Remediation
- If compromise confirmed, perform **credential reset** for accounts present/used on the host (especially `admin` and any accounts with sudo access).
- Rebuild/reimage the host if integrity cannot be assured (given self-deletion and potential privileged changes).
