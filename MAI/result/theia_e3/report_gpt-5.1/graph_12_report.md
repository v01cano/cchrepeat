## Attack Report – graph_12

### 1. Executive Summary

- An admin desktop running **fluxbox** is used to launch a **non-standard Firefox binary** from `/home/admin/Downloads/firefox/firefox` instead of a system path. This trojanized Firefox is the *initial execution vehicle*.
- The downloaded Firefox abuses **Firefox native messaging** by installing two malicious helpers under `/etc/firefox/native-messaging-hosts/`:
  - **`pass_mgr`** – a password-stealing helper that reads/writes `passwordfile.dat`.
  - **`gtcache`** – a more capable backdoor/implant that executes shells, injects code, performs recon, and runs C2.
- `pass_mgr` and Firefox use **`passwordfile.dat`** to collect browser credentials, which Firefox then exfiltrates over HTTP to **141.43.176.203:80**.
- `gtcache` is installed as a persistent native host entry; it:
  - Spawns **`/bin/dash`** shells as non-interactive backdoors.
  - Deploys a shared object **`/tmp/memtrace.so`** and uses `/proc/*/maps` and `/proc/*/task` to inspect and likely instrument other processes (probable credential theft via memory scraping, especially around SSH).
  - Creates and uses a **pseudo-device** `/dev/glx_alsa_675` and custom log files `/var/log/wdev` and `/var/log/xdev` as covert IPC and staging channels.
  - Establishes primary C2 over HTTP: **128.55.12.110:49721→146.153.68.151:80** and secondary SSH-based C2 via multiple localhost connections **127.0.0.1:4xxxx→127.0.0.1:22**.
- A second-stage implant, **`/home/admin/profile`**, is dropped under the admin home directory; many instances run as **`/home/admin/profile (deleted)`** (file unlinked while process runs). These processes:
  - Perform extensive `/proc` scanning and `/etc/passwd` reads (host & account recon).
  - Read `/var/log` and custom logs `/var/log/wdev`, `/var/log/xdev`; write to `/var/log/mail` (which is later executed as a payload).
  - Communicate over HTTP **128.55.12.110:45668→161.116.88.72:80** (second C2 channel), apparently exfiltrating logs and host intel.
- A covert persistence/backchannel is maintained via **fluxbox** and the pseudo-device `/dev/glx_alsa_675`, tying together the GUI session, `gtcache`, and `profile` implants.
- Overall, the campaign spans **Delivery → Installation → Execution → Reconnaissance → Command & Control → Actions on Objectives (credential theft & log exfiltration)** using browser-native infrastructure, pseudo-devices, and deleted binaries for stealth.

---

## 2. Timeline & Kill-Chain Phases (graph_12)

### Delivery

- **Non-standard Firefox delivered & executed**
  - **`/home/admin/Downloads/firefox/firefox`** (B33501B6, CC3499B3, etc.)
    - Spawned by **`/usr/bin/fluxbox`** (BE6E0465, F534ECB3).
    - Network:
      - **128.55.12.110:38467→141.43.176.203:80** (80370C6E-4396-...) – likely initial malware/config delivery.
      - **128.55.12.110:38445→141.43.176.203:80** (80370C6E-2D96-...) – subsequent HTTP C2 / exfil.
    - Evidence: executed from `~/Downloads`, heavy cloning, interacts with native-messaging hosts – strongly non-standard.

### Installation

- **Malicious native hosts installed**
  - **`pass_mgr` manifest/binary** – `/etc/firefox/native-messaging-hosts/pass_mgr`
    - Node: 0100D00F-0A01-2800-0000-00006A2F0F27 (Installation)
    - Firefox from Downloads repeatedly executes and installs this host.
  - **`gtcache` manifest/binary** – `/etc/firefox/native-messaging-hosts/gtcache`
    - Node: 0100D00F-B700-2800-0000-00002BDE0334 (Installation)
    - Firefox creates/modifies this file and it is then executed via `/bin/dash`.

- **In-memory implant components**
  - **`/tmp/memtrace.so`** (0100D00F-A60F-2400-..., clue & 5336F2B8)
    - Repeatedly written and opened by `gtcache` – on-disk implant shared object for in‑memory tracing/injection.
  - **Pseudo-device** **`/dev/glx_alsa_675`** (05000000-1F32-...)
    - Created/used as a covert IPC channel by fluxbox, `gtcache`, and `profile`.

### Execution

- **Abuse of native-messaging hosts**
  - **`pass_mgr` execution chain**
    - `/home/admin/Downloads/firefox/firefox` → executes **`/etc/firefox/native-messaging-hosts/pass_mgr`** (B43501B6, CC3499B3, CD34A2B3, EF34BCB3, 3D3530B4, 68355DB4, 673559B4, 6D3588B4, 6C3584B4, 7235B0B4).
    - `pass_mgr` clones **`/bin/dash`** (B63501B6) as stealth shell with I/O to `/dev/null`.
  - **`gtcache` execution/injection**
    - `/bin/dash` executes/CLONEs **`gtcache`** dozens of times (B53501B6, C437B3BA, 7837F1B9, 903745BA, etc.).
    - `gtcache` opens `/tmp/memtrace.so`, `/proc/<pid>/maps`, `/proc/<pid>/task` and interacts with local SSH and HTTP C2.

- **Log-file execution**
  - `/var/log/mail` (0100D00F-A84B-1E00-0000-00008C1CB31C) is written by `/home/admin/profile (deleted)` and later executed as a subject – log-file as payload.

### Reconnaissance / Discovery

- **Host & account reconnaissance**
  - `gtcache`:
    - Nodes: B73501B6, BC353DB6, BD353EB6, C2357BB6
    - Reads `/sys/devices/system/cpu/online`, `/etc/passwd`, `/etc/group`, `/var/log`, `/proc/<pid>/cmdline`, `/proc/<pid>/maps`, `/proc/<pid>/task`.
  - `profile` (deleted):
    - Nodes: 980A5F85, 03000000-0100-..., 03000000-6615-..., 03000000-7E15-...
    - Extensive `/proc` scanning and `/etc/passwd` reads across many PIDs.

### Command & Control

- **Primary HTTP C2 – gtcache / dash**
  - Flow: **128.55.12.110:49721→146.153.68.151:80** (80370C6E-39C2-...) 
    - Tied to `/bin/dash` (B53501B6) and multiple `gtcache` subjects (C1357AB6, C6359FB6, C735BAB6, C835BAB6, C935BBB6, F135CDB7, F235D6B7, F335D6B7, 3536B9B8, 3F36C5B8, 8F3745BA, 9F376ABA, C337B3BA, CA35BBB6, CB37BFBA, CD37C5BA, CA37B9BA, A1377EBA, CA37B9BA, 01368CB8, 043694B8, 56361CB9, 5336F2B8, etc.).

- **Secondary HTTP C2 – profile**
  - Flow: **128.55.12.110:45668→161.116.88.72:80** (80370C6E-64B2-...) 
    - Used by `/home/admin/profile` and many `/home/admin/profile (deleted)` instances (7135AAB4, 0836A1B8, C43590B6, EB3597B7, EC3598B7, EE35ABB7, 07369EB8, 0A36B3B8, 23383FBC, 273847BC, 223838BC, 54387BBE, 55387DBE, D137D4BA, D237D6BA).

- **Local SSH-based C2 / tunneling – gtcache**
  - Flows:
    - **127.0.0.1:43165→127.0.0.1:22** (7F000001-9DA8-...),
    - **127.0.0.1:43653→127.0.0.1:22** (7F000001-85AA-...),
    - **127.0.0.1:43780→127.0.0.1:22** (7F000001-04AB-...),
    - **127.0.0.1:43471→127.0.0.1:22** (7F000001-CFA9-...).
  - Initiators: `gtcache` (CA35BBB6, 903745BA, 7837F1B9, C437B3BA).

### Actions on Objectives

- **Credential theft (browser passwords)**
  - File: **`/etc/firefox/native-messaging-hosts/passwordfile.dat`** (0100D00F-0D01-2800-...)
    - Repeatedly opened/read by non-standard Firefox and `pass_mgr` (B33501B6, CC3499B3, CD34A2B3, 3D3530B4, 68355DB4, 673559B4, 6D3588B4, 6C3584B4, 7235B0B4).
  - Exfil over:
    - **128.55.12.110:38445→141.43.176.203:80** and 128.55.12.110:38467→141.43.176.203:80.

- **Host & log data theft**
  - `gtcache` exfiltrates `/etc/passwd`, `/etc/group`, process info to 146.153.68.151:80 (C2357BB6, BC353DB6, BD353EB6).
  - `profile` exfiltrates `/etc/passwd` and `/var/log` contents to 161.116.88.72:80 (D037D3BA, ED35A9B7, 1D38E3BB, EC3598B7, EE35ABB7, D237D6BA, 273847BC, 223838BC, 980A5F85).

- **Covert log/IPC channels**
  - `/var/log/wdev` (0100D00F-A84B-1E00-0000-000049134A16): written by `profile (deleted)`, read by `gtcache` – file-based C2/staging.
  - `/var/log/xdev` (0100D00F-1D12-1E00-0000-00009F8F0C12): accessed by `gtcache` and `profile (deleted)` – log-focused exfil/tampering.
  - `/dev/glx_alsa_675` (05000000-1F32-...): shared pseudo-device for fluxbox, `gtcache`, and `profile` – covert IPC & persistence.

---

## 3. IOC Analysis Table (key IOCs)

> **Note:** This table highlights core IOCs; many have multiple nodes/instances. Phases map to dominant behavior for that IOC.

| Node UUID | Label | Event (summary) | Phase / Reason | Related IOC (UUID/Label) | Key Evidence |
| --- | --- | --- | --- | --- | --- |
| B33501B6 | `/home/admin/Downloads/firefox/firefox` | Non-standard Firefox executes `pass_mgr`, reads/writes `passwordfile.dat`, talks to 141.43.176.203:80 | Credential Access / Delivery | 0100D00F-0A01 / `pass_mgr`; 0100D00F-0D01 / `passwordfile.dat`; 80370C6E-4396 / netflow to 141.43.176.203 | Browser from Downloads, not /usr; abuses native-messaging to spawn pass_mgr and access passwordfile; external HTTP to suspicious IP. |
| 0100D00F-0A01 | `/etc/firefox/native-messaging-hosts/pass_mgr` | Firefox repeatedly executes pass_mgr as native host | Installation / Execution | B33501B6 / Firefox (Downloads) | Helper under /etc/native-messaging-hosts, launched by untrusted Firefox; name implies password manager; not seen in benign baselines. |
| 0100D00F-0D01 | `/etc/firefox/native-messaging-hosts/passwordfile.dat` | Repeated OPEN/READ/WRITE by Firefox from Downloads | Credential Access / Actions on Objectives | pass_mgr; Firefox (Downloads) | Password-themed file in native-messaging dir; accessed only by non-standard Firefox chain; likely credential store. |
| 80370C6E-4396 | `128.55.12.110:38467->141.43.176.203:80` | HTTP session initiated by Firefox (Downloads) | Delivery / C2 | B33501B6 / Firefox (Downloads) | Non-standard Firefox binary calling external IP:80; likely pulls config/payloads or exfiltrates credentials. |
| 80370C6E-2D96 | `128.55.12.110:38445->141.43.176.203:80` | Firefox (Downloads) HTTP flow after passwordfile access | C2 / Exfil | 7235B0B4 / Firefox (Downloads) | Tightly correlated with reading `passwordfile.dat` via pass_mgr; plausible credential exfil channel. |
| 0100D00F-B700 | `/etc/firefox/native-messaging-hosts/gtcache` | Firefox writes `gtcache` file; later executed via `/bin/dash` | Installation | B33501B6 / Firefox; B53501B6 / `/bin/dash` | Non-standard native host installed under /etc by untrusted Firefox, then used as executable backdoor. |
| B53501B6 | `/bin/dash` (C2 shell) | Shell spawned by native hosts; connects to 146.153.68.151:80, clones gtcache, uses /dev/null | Command & Control | gtcache; 80370C6E-39C2 / netflow | Shell used as backdoor, not login shell; directly owns HTTP C2, forks many gtcache children; strongly matches reverse-shell pattern. |
| 80370C6E-39C2 | `128.55.12.110:49721->146.153.68.151:80` | Primary HTTP C2 between dash/gtcache and external C2 | Command & Control | B53501B6 / `/bin/dash`; multiple gtcache nodes | Repeated SEND/RECV from dash and gtcache; no browser context; used across dozens of gtcache instances. |
| C437B3BA | `/etc/firefox/native-messaging-hosts/gtcache` | Loads `/tmp/memtrace.so`, inspects `/proc/14228/maps/task`, uses ssh localhost, HTTP C2 | Execution / Exploitation | 0100D00F-A60F `/tmp/memtrace.so`; 03000000-5AD4 `/proc/14228/maps`; 7F000001-04AB SSH loopback; 80370C6E-39C2 netflow | Acts as injected backdoor: memory map reads, temp .so, custom /dev, SSH & HTTP channels; clearly malicious. |
| 7837F1B9 | `/etc/firefox/native-messaging-hosts/gtcache` | Uses `/tmp/memtrace.so`, `/proc/13776/maps/task`, SSH 127.0.0.1:22, HTTP C2 | Exploitation / Credential Access | 0100D00F-A60F; 03000000-98CA; 7F000001-CFA9; 80370C6E-39C2 | Process-level instrumentation of another PID plus local SSH and external C2 indicates memory-based credential theft. |
| 0100D00F-A60F | `/tmp/memtrace.so` | Suspicious .so in /tmp opened/written by gtcache | Installation / Exploitation | gtcache | Name suggests memory tracing; location /tmp; repeatedly loaded by malicious native host; no benign analog. |
| 05000000-1F32 | `/dev/glx_alsa_675` | Pseudo-device opened/read/written by fluxbox, gtcache, profile | Installation / Persistence | fluxbox; gtcache; profile | Non-standard /dev path, heavily used by compromised components as covert IPC and storage. |
| 0100D00F-A84B-1E00 | `/var/log/wdev` | Written by `profile (deleted)`, read by gtcache | Actions on Objectives / IPC | ED35A9B7 `/home/admin/profile (deleted)`; F335D6B7 `gtcache` | Custom log used as data handoff between local implant and browser-host backdoor. |
| 0100D00F-1D12-1E00 | `/var/log/xdev` | Read by `gtcache` and `profile (deleted)` | Actions on Objectives | EC3598B7, ED35A9B7 | Non-standard log path; used to store/relay sensitive log or system data for exfil/log tampering. |
| FC1F9E30 | `/home/admin/profile` | Parent of many `/home/admin/profile (deleted)` clones; owns HTTP C2 | Command & Control | 80370C6E-64B2 netflow | Non-system binary in home directory, spawns deleted children that own external HTTP C2 flows. |
| 980A5F85 | `/home/admin/profile (deleted)` | Deleted binary still running; heavy /proc & `/etc/passwd` reads; HTTP C2 | Recon / C2 / Exfil | 80370C6E-64B2 `→161.116.88.72:80` | Systematic process & account enumeration plus HTTP comms from deleted executable; classic agent behavior. |
| 80370C6E-64B2 | `128.55.12.110:45668->161.116.88.72:80` | Second-stage HTTP C2 used by `profile` implants | Command & Control | FC1F9E30, multiple profile(deleted) nodes | Repeated short-lived HTTP beacons from deleted profile processes; distinct C2 from gtcache chain. |
| ED35A9B7 | `/home/admin/profile (deleted)` | Writes `/var/log/wdev`, reads `/var/log/xdev`, exfil to 161.116.88.72:80 | Exfiltration / Actions on Objectives | 0100D00F-A84B; 0100D00F-1D12; 80370C6E-64B2 | Uses custom log-like files as staging, then sends data over HTTP; matches log/host data exfil. |
| 0100D00F-A84B-1E00-0000-00008C1CB31C | `/var/log/mail` | Log path executed as binary | Execution | 223838BC `/home/admin/profile (deleted)` | Profile process writes to this log, then it is executed – log-file-based payload/persistence. |

*(Dozens more anomalies exist; above are the primary anchors for response.)*

---

## 4. Attack Narrative for graph_12

### 4.1 Initial Access & Delivery

1. The admin’s **fluxbox desktop** (`/usr/bin/fluxbox`) is used as the launchpad to execute an untrusted **Firefox binary from `/home/admin/Downloads/firefox/firefox`**.
2. That Firefox instance initiates HTTP sessions to **141.43.176.203:80**, likely retrieving configuration or updated malicious components.

### 4.2 Installation & Persistence

3. The downloaded Firefox **installs two native messaging hosts** under `/etc/firefox/native-messaging-hosts/`:
   - **`pass_mgr`** – a password-manager-like helper.
   - **`gtcache`** – the main backdoor/implant.
4. Firefox writes `gtcache` and pass_mgr entries and then **executes them via `/bin/dash`**, effectively turning configuration artifacts into active implants.
5. `gtcache` installs **`/tmp/memtrace.so`** and establishes a covert IPC channel using **`/dev/glx_alsa_675`**.
6. Fluxbox repeatedly interacts with `/dev/glx_alsa_675`, enabling persistence and cross-session communication between user GUI, browser, and implants.

### 4.3 Execution & Expansion

7. `pass_mgr` and Firefox cooperate to **read and maintain `passwordfile.dat`**, harvesting stored browser passwords.
8. `gtcache` runs as a native host but behaves like a **general-purpose agent**:
   - Spawns `/bin/dash` shells with I/O redirected to `/dev/null`.
   - Loads `/tmp/memtrace.so` and reads `/proc/<pid>/maps` & `/proc/<pid>/task` for targeted processes.
   - Connects to local SSH (127.0.0.1:22) to build encrypted tunnels.

### 4.4 Reconnaissance & Credential Access

9. `gtcache` and `profile` implants read `/etc/passwd`, `/etc/group`, `/sys/devices/system/cpu/online`, and many `/proc/<pid>/...` entries for **user, process, and CPU profiling**.
10. `memtrace.so` plus `/proc` access around PIDs associated with SSH indicate **in-memory credential scraping** from SSH or other sensitive processes.
11. `pass_mgr` + `passwordfile.dat` are used to **harvest browser credentials** via the trojanized Firefox.

### 4.5 Command & Control

12. **Primary C2**: `/bin/dash` and `gtcache` establish HTTP C2 to **146.153.68.151:80** via `128.55.12.110:49721`.
13. **Secondary C2**: `/home/admin/profile` and its deleted children use **HTTP to 161.116.88.72:80** via `128.55.12.110:45668`, providing a parallel control & exfil path.
14. Multiple **localhost SSH connections (127.0.0.1:4xxxx→127.0.0.1:22)** are made by `gtcache`, likely for **tunneling and covert remote shells**.

### 4.6 Actions on Objectives

15. **Credentials** from `passwordfile.dat` and possibly from in‑memory scraping are likely exfiltrated to **141.43.176.203:80** and/or **146.153.68.151:80**.
16. `profile` implants read `/var/log`, `/var/log/wdev`, `/var/log/xdev` and exfiltrate this log and host data to **161.116.88.72:80**.
17. `/var/log/mail` is modified and then executed, indicating **log tampering and potential log-file-based persistence or payload execution**.
18. Deleted binaries (`/home/admin/profile (deleted)`) and the pseudo-device `/dev/glx_alsa_675` indicate **defense evasion and stealth persistence**.

---

## 5. Mermaid Attack Flow Diagram

```mermaid
graph TD
  classDef proc fill=#ffe0e0,stroke=#b33,stroke-width=1px;
  classDef file fill=#e0f0ff,stroke=#336,stroke-width=1px;
  classDef net fill=#e0ffe0,stroke=#393,stroke-width=1px;
  classDef infra fill=#f7e0ff,stroke=#636,stroke-width=1px;

  Attacker[Attacker<br>(remote)]:::infra
  AdminHost[Admin Host<br>128.55.12.110]:::infra

  Fluxbox[/usr_bin_fluxbox<br>/usr/bin/fluxbox]:::proc
  DloadFF[Firefox_DL<br>/home/admin/Downloads/firefox]:::proc
  PassMgr[pass_mgr<br>/etc/firefox/native-messaging-hosts]:::proc
  Gtcache[gtcache<br>/etc/firefox/native-messaging-hosts]:::proc
  Memtrace[/tmp/memtrace_so<br>/tmp/memtrace.so]:::file
  PseudoDev[/dev_glx_alsa_675<br>/dev/glx_alsa_675]:::file
  ProfileProc[profile_Deleted<br>/home/admin/profile (deleted)]:::proc

  CredFile[/passwordfile_dat<br>passwordfile.dat]:::file
  LogWdev[/var_log_wdev<br>/var/log/wdev]:::file

  C2_HTTP1[HTTP C2<br>128.55.12.110:49721->146.153.68.151:80]:::net
  C2_HTTP2[HTTP C2<br>128.55.12.110:45668->161.116.88.72:80]:::net
  C2_HTTP3[HTTP exfil<br>128.55.12.110:38445->141.43.176.203:80]:::net
  SSH_Local[SSH loopback<br>127.0.0.1:4xxx->127.0.0.1:22]:::net

  Attacker -->|Delivers trojanized<br>Firefox bundle| AdminHost
  AdminHost -->|Starts WM| Fluxbox
  Fluxbox -->|Exec non-standard<br>Firefox| DloadFF

  DloadFF -->|Install native hosts| PassMgr
  DloadFF -->|Install native hosts| Gtcache

  DloadFF -->|Harvest creds via<br>pass_mgr| CredFile
  DloadFF -->|Exfil creds| C2_HTTP3
  C2_HTTP3 --> Attacker

  PassMgr -->|Spawn shell| Gtcache

  Gtcache -->|Load SO| Memtrace
  Gtcache -->|Use covert device| PseudoDev
  Gtcache -->|Local SSH tunnel| SSH_Local
  Gtcache -->|HTTP C2| C2_HTTP1
  C2_HTTP1 --> Attacker

  ProfileProc -->|Recon + log scrape| LogWdev
  ProfileProc -->|HTTP C2 / exfil| C2_HTTP2
  C2_HTTP2 --> Attacker

  Fluxbox -->|Read/write covert<br>device| PseudoDev
  Gtcache -->|Read staged data| LogWdev

  class Fluxbox,DloadFF,PassMgr,Gtcache,ProfileProc proc;
  class Memtrace,CredFile,LogWdev,PseudoDev file;
  class C2_HTTP1,C2_HTTP2,C2_HTTP3,SSH_Local net;
  class Attacker,AdminHost infra;
```

*Attack flow: A trojanized Firefox from Downloads installs malicious native hosts (`pass_mgr`, `gtcache`), which harvest credentials and inject into processes using `/tmp/memtrace.so` and `/dev/glx_alsa_675`, then maintain HTTP and SSH-based C2 channels and exfiltrate data to multiple remote IPs.*

---

## 6. Recommended Next Steps / Containment Guidance

### 6.1 Immediate Containment

1. **Isolate the affected host (128.55.12.110)**
   - Remove from network or restrict to a controlled VLAN.
   - Block outbound HTTP to:
     - **141.43.176.203:80**
     - **146.153.68.151:80**
     - **161.116.88.72:80**
   - Block suspicious localhost SSH tunneling patterns 127.0.0.1:4xxxx→127.0.0.1:22 where possible via host-based firewall rules.

2. **Terminate malicious processes**
   - Kill all running instances of:
     - `/home/admin/Downloads/firefox/firefox`
     - `/etc/firefox/native-messaging-hosts/pass_mgr`
     - `/etc/firefox/native-messaging-hosts/gtcache`
     - `/home/admin/profile` and `/home/admin/profile (deleted)` (by PID).
     - Any `/bin/dash` processes not associated with known cron/sshd shells (esp. those tied to 146.153.68.151:80).

3. **Preserve forensic evidence before full cleanup**
   - Acquire full disk image or at least copies of:
     - `/home/admin/Downloads/firefox/` tree.
     - `/etc/firefox/native-messaging-hosts/` (including JSON manifests).
     - `/tmp/memtrace.so` (if present).
     - `/var/log/wdev`, `/var/log/xdev`, `/var/log/mail`.
     - `/dev/glx_alsa_675` (if accessible via dd/cat).
   - Capture volatile data:
     - Process list, open files, netstat output.
     - Memory image if tooling available.

### 6.2 Eradication

4. **Remove malicious binaries and artifacts**
   - Delete or quarantine:
     - `/home/admin/Downloads/firefox/` directory (after evidence capture).
     - `/etc/firefox/native-messaging-hosts/pass_mgr` and any associated manifest JSON.
     - `/etc/firefox/native-messaging-hosts/gtcache` and manifest JSON.
     - `/tmp/memtrace.so`.
     - `/home/admin/profile` if still present.
     - Pseudo-device `/dev/glx_alsa_675` (and confirm it is not a legitimate device on this platform).
     - Custom logs `/var/log/wdev`, `/var/log/xdev` and any unexpected `/var/log/mail` binary content (after backup for analysis).

5. **Inspect & restore browser configuration**
   - Review all Firefox profiles under `/home/admin/.mozilla/firefox/` for:
     - Malicious or unknown extensions.
     - Native messaging manifests referencing `pass_mgr` or `gtcache`.
   - Remove malicious extensions and manifests; rebuild profiles from known-good state if possible.

6. **Rebuild SSH & system trust**
   - Inspect `/etc/ssh/sshd_config`, `/home/*/.ssh/authorized_keys`, and any `~/.ssh/config` for attacker-added keys or port-forwarding directives.
   - Rotate SSH host keys if compromise is suspected.
   - Disable password authentication or enforce strong policies (if not already).

### 6.3 Detection & Hunting Across Environment

7. **Network hunting**
   - Search historical logs/PCAP for connections to:
     - **141.43.176.203:80**
     - **146.153.68.151:80**
     - **161.116.88.72:80**
   - Look for repeated short-lived HTTP sessions from internal hosts to these IPs, especially using high ephemeral source ports.

8. **Host hunting**
   - On other Linux hosts, search for:
     - Any **Firefox binaries under user home directories** (`*/Downloads/firefox/firefox`, `~/firefox` etc.).
     - **Native-messaging-hosts binaries or manifests** under `/etc/firefox/native-messaging-hosts/` not matching your standard inventory (e.g., `pass_mgr`, `gtcache`).
     - Presence of `/tmp/memtrace.so` or similarly named `.so` files in `/tmp`.
     - Pseudo-device files named like `/dev/glx_alsa_*`.
     - `/home/*/profile` binaries and “(deleted)” processes referencing `/home/*/profile`.

9. **Behavior-based detections**
   - Add EDR rules for:
     - Any process under `/etc/firefox/native-messaging-hosts/` performing network connections, reading `/proc/*/maps`, or spawning `/bin/dash`.
     - Processes in user homes that:
       - read `/etc/passwd` + extensive `/proc/*` + connect externally over HTTP
       - unlink their own executable while still running (`(deleted)` string in `/proc/<pid>/exe`).
     - Localhost SSH connections to port 22 initiated by non-ssh client binaries (e.g., not `ssh`, not `scp`).

### 6.4 Recovery & Hardening

10. **Rebuild or re-image the host**
    - Given the depth of compromise (browser, native hosts, pseudo-devices, deleted implants), a **full rebuild from known-good images** is strongly recommended over ad-hoc cleanup.

11. **User & credential response**
    - Assume **admin’s browser and SSH credentials are compromised**.
    - Reset passwords and rotate any keys used on this host, including for remote services reached from it.
    - Review authentication logs for anomalous logins from accounts used on this host.

12. **Policy and hygiene improvements**
    - Restrict execution of binaries from `~/Downloads` and home directories where possible (AppArmor/SELinux or application allowlisting).
    - Enforce **extension and native messaging host allowlists** for Firefox/Chrome, prohibiting arbitrary hosts under `/etc/firefox/native-messaging-hosts/`.
    - Monitor for **binaries in log directories** (`/var/log/*` not matching expected formats or permissions).

13. **Follow-up analysis (deep dive)**
    - Reverse engineer `/tmp/memtrace.so`, `pass_mgr`, and `gtcache` to confirm:
      - Exact credential types stolen (browser DBs, SSH, other apps).
      - Command set and C2 protocol with 146.153.68.151 and 161.116.88.72.
    - Correlate timestamps of these binaries and pseudo-device creation with other events (e.g., email, web logs) to pinpoint initial infection vector.

---

This report should be sufficient to guide immediate containment, host eradication, and broader environment hunting for similar native-messaging and pseudo-device based tradecraft.