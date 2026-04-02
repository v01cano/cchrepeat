## Executive Summary – Graph graph_10

- An admin user executed a **trojanized Firefox build** from `/home/admin/Downloads/firefox/firefox`, launched via both **Fluxbox** and **Thunderbird**, instead of the system browser.
- This non-standard Firefox and its **crashreporter** helper accessed and modified the victim’s **Firefox profile** (cert8.db, key3.db, cookies.sqlite*, places.sqlite*), generated minidumps, and conducted local reconnaissance (e.g., `/etc/passwd`, `/proc/*`, `/sys/devices/system/cpu/online`).
- The trojanized browser then **dropped and executed secondary implants** `/home/admin/clean` and `/home/admin/profile`, both located under the `admin` home directory.
- These implants cloned themselves, **self-deleted** on disk, and established persistent **HTTP C2 channels** to:
  - `146.153.68.151:80` (from the trojanized Firefox), and
  - `161.116.88.72:80` (from `/home/admin/clean` and `/home/admin/profile`).
- While maintaining C2, the implants accessed **/root**, **/root/Documents**, **/usr**, **/etc/passwd**, and **/var/log**, and wrote to a covert log **`/var/log/xdev`**, indicating **privileged data theft and log staging**.
- A **sudo** session was abused to run `/sbin/sysctl` and modify `/proc/sys/vm/dirty_ratio`, changing kernel write-back behavior, likely to **degrade forensic visibility** while the implants performed rapid write/delete operations.

---

## Graph graph_10 – Detailed Narrative

### 1. Initial Execution & Delivery

- **Non-standard Firefox execution**  
  - **IOC**: `F71F9730-...` – `/home/admin/Downloads/firefox/firefox`  
  - Launched by **Fluxbox** (`/usr/bin/fluxbox`) and by **Thunderbird** (`/usr/lib/thunderbird/thunderbird`) via `EVENT_CLONE`.
  - Runs from **Downloads**, not `/usr/bin`, indicating a **user-downloaded / sideloaded build**.

- **Firefox drops local implants**  
  - **Clean payload**:  
    - IOC: `0100D00F-44C5-0600-0000-00006E15B00E` – `/home/admin/clean` (file)  
    - Event: trojanized Firefox **writes** `/home/admin/clean`, then it is **EXECUTED** ⇒ installation of **implant 1**.
  - **Profile payload**:  
    - IOC: `0100D00F-5EC5-0600-0000-0000697C471C` – `/home/admin/profile` (file)  
    - Event: same Firefox **writes** `/home/admin/profile`, then it is **EXECUTED** ⇒ installation of **implant 2**.

### 2. Exploitation & Browser-based Implant

- **Trojanized Firefox behavior**  
  - IOCs: `C21F0F30-...`, `4E18B22A-...`, `64189C2B-...`, `F71F9730-...`, etc., all `/home/admin/Downloads/firefox/firefox`.
  - **Recon / credential access**:
    - Repeatedly opens and reads **`/etc/passwd`** (e.g., `0100D00F-E379-...`), indicative of **local account enumeration**.
    - Reads multiple `/proc/<pid>/stat` and `/proc/<pid>/task/<tid>/stat` entries (`03000000-6984-...`, `03000000-6A84-...`), consistent with **self-introspection / anti-analysis**.
  - **Profile credential/session theft**:
    - `cert8.db` (cert store) – IOC `0100D00F-941A-...`: **OPEN/READ/WRITE** by Downloads Firefox and crashreporter.
    - `key3.db` (key store) – IOC `0100D00F-951A-...`: read/written by Downloads crashreporter & Thunderbird ⇒ **key/credential harvesting**.
    - `cookies.sqlite-shm` – IOC `0100D00F-A41A-...`: **modified** by Downloads Firefox/crashreporter ⇒ **session cookie access**.
    - `places.sqlite-shm` – IOC `0100D00F-C600-...`: **modified**, enabling **history/profile reconnaissance**.
  - **Crash & minidump exploitation**:
    - IOC `A013041F-...` – Downloads Firefox writes minidump `.../minidumps/61f6...dmp` (IOC `0100D00F-A900-...`).  
    - Minidump likely contains **in-memory credentials, cookies, and process state**, aiding exploit refinement and data theft.

- **Crashreporter as browser implant**  
  - IOC (benign-labeled but clearly abused): `34142F1F-...` – `/home/admin/Downloads/firefox/crashreporter`.
  - FROM Downloads, **not system path**; repeatedly **writes**:
    - `cert8.db`, `key3.db`, `cookies.sqlite-shm`, `places.sqlite-shm`, `prefs-1.js` ⇒ **persistent man-in-the-browser foothold**.
  - **Clones** the Downloads Firefox binary ~60 times, orchestrating many child browser processes.

### 3. C2 Channels

#### 3.1 Browser-to-C2 (Cluster 1)

- **Flows to 146.153.68.151:80**  
  - Netflow IOC: `80370C6E-42AD-9299-4497-500000000040` – `128.55.12.110:44354->146.153.68.151:80`.  
  - Netflow IOC: `80370C6E-7BAD-9299-4497-500000000040` – `128.55.12.110:44411->146.153.68.151:80`.
  - All tied to `/home/admin/Downloads/firefox/firefox` (e.g., `C21F0F30-...`, `EB1F2430-...`, `FA1F9E30-...`).
  - Behavior: repeated **CONNECT/SENDTO/RECVFROM** with multiple `SENDTO` events ⇒ **beaconing / C2 traffic** masquerading as HTTP.

#### 3.2 Clean/Profile Implants to C2 (Cluster 2)

- **Implant `/home/admin/clean`**  
  - Primary subject: `6818A92B-...` – `/home/admin/clean`.
  - Quickly **clones** many children, which mark as **`(deleted)`** (e.g., `7B18A02C-...`, `78188B2C-...`, `79188C2C-...`, `6D18C82B-...`, etc.).
  - C2 netflow: `80370C6E-AAB0-A174-5848-500000000040` – `128.55.12.110:45226->161.116.88.72:80`:
    - Multiple `SENDTO`/`RECVFROM` from **`/home/admin/clean (deleted)`**, showing **sustained HTTP C2**.

- **Implant `/home/admin/profile`**  
  - Primary subject: `FB1F9E30-...` – `/home/admin/profile`.
  - Clones multiple deleted children: `1A20AE30-...`, `1B20AF30-...`, `26200C31-...`, `29202531-...`, `32220A33-...`.
  - Reads **`/sys/devices/system/cpu/online`** (IOC `0E000000-2900-...`) ⇒ **hardware recon**.
  - C2 netflow: `80370C6E-64B2-A174-5848-500000000040` – `128.55.12.110:45668->161.116.88.72:80`:
    - Repeated `SENDTO`/`RECVFROM`; deleted instances continue sending, indicative of ephemeral, **fileless-style C2 beacons**.

### 4. Reconnaissance & Local Collection

- **System reconnaissance**
  - `/etc/passwd` high-frequency reads by trojanized Firefox (`380EE519-...`, `5318F12A-...`, `EB1F2430-...`) ⇒ **local account enumeration**.
  - `/sys/devices/system/cpu/online` read by `/home/admin/profile` (`FC1F9E30-...`) ⇒ **CPU topology recon**.
  - `/proc/*` reads (stats, task stats, fd, status) by Firefox (`03000000-6984-...`, `03000000-F4B6-...`) ⇒ **process discovery / anti-analysis**.

- **Sensitive file collection**
  - `/root` and `/root/Documents`:
    - IOCs `0100D00F-0100-0A00-...` & `0100D00F-E31A-...`: `/home/admin/clean (deleted)` opens `/root` and `/root/Documents` ⇒ **root data collection**.
  - `/usr` and `/etc`:
    - IOCs `0100D00F-0200-1C00-...` & `0100D00F-0100-1800-...`: `/home/admin/clean (deleted)` opens `/usr` and `/etc` ⇒ broader **system reconnaissance**.
  - `/var/log` and custom log:
    - IOC `0100D00F-1425-1E00-...` – `/var/log` opened by `/home/admin/profile (deleted)` ⇒ **log recon**.
    - IOC `0100D00F-1D12-1E00-...` – `/var/log/xdev` written by `/home/admin/profile (deleted)` ⇒ **covert log / data staging**.

### 5. Privilege Abuse & Defense Evasion

- **sudo misuse & kernel tuning**
  - IOC `0758775E-...` / `D241214E-...` – `/usr/bin/sudo` cloned from `/bin/bash` (`0658775E-...`) and used to **EXECUTE `/sbin/sysctl`**.
  - File IOC: `03000000-4820-...` – `/proc/sys/vm/dirty_ratio`  
    - Sudo **writes** to this sysctl via sysctl utility ⇒ **vm.dirty_ratio** changed.
  - Impact: reduces or alters frequency of disk flushes, potentially **masking rapid write/delete patterns** from the implants and **affecting log persistence**.

---

## Timeline by Kill-Chain Phase (Graph graph_10)

**Reconnaissance**
- Non-standard Firefox reads `/etc/passwd` and `/proc/*` for account and process info (`EB1F2430-...`, `5318F12A-...`, `03000000-6984-...`).
- `/home/admin/profile` recon on CPU (`FC1F9E30-...` – `/sys/devices/system/cpu/online`).

**Delivery**
- User launches `/home/admin/Downloads/firefox/firefox` via Fluxbox and Thunderbird (`7F1FD92F-...`, `AF14541F-...`).

**Exploitation**
- Downloads Firefox crashes and produces minidump (`A013041F-...` → `0100D00F-A900-...`).
- Crashreporter (`A7130B1F-...`, `34142F1F-...`) invoked and used as an implant to manipulate profile stores.

**Installation**
- Trojanized Firefox **drops** and **executes** `/home/admin/clean` and `/home/admin/profile` (`0100D00F-44C5-...`, `0100D00F-5EC5-...`).
- /home/admin/clean and /home/admin/profile clone themselves and remove on-disk images (various `... (deleted)` subjects), establishing **memory-resident implants** (`6818A92B-...`, `FB1F9E30-...`).

**Command & Control**
- Browser C2: `128.55.12.110:44354/44411->146.153.68.151:80` (`80370C6E-42AD-...`, `80370C6E-7BAD-...`).
- Implant C2: `128.55.12.110:45226->161.116.88.72:80` (`80370C6E-AAB0-...`) from `/home/admin/clean (deleted)`.
- Implant C2: `128.55.12.110:45668->161.116.88.72:80` (`80370C6E-64B2-...`) from `/home/admin/profile` and deleted clones.

**Actions on Objectives**
- `/home/admin/clean (deleted)` collects from `/root`, `/root/Documents`, `/usr`, `/etc/passwd` and then sends data over HTTP to 161.116.88.72 (`6D18C82B-...`, `7D18A12C-...`, `79188C2C-...`, `7E18A32C-...`).
- `/home/admin/profile (deleted)` reads `/etc/passwd`, `/var/log`, writes to `/var/log/xdev`, and exfiltrates over HTTP (`29202531-...`, `26200C31-...`).
- Crashreporter and Firefox manipulations of **cert/key/cookie/history** DBs (`34142F1F-...`, `0100D00F-941A-...`, `0100D00F-951A-...`, `0100D00F-A41A-...`, `0100D00F-C600-...`) enable **credential and session theft**.

**Defense Evasion**
- sudo `/usr/bin/sudo` executes `/sbin/sysctl` and **writes vm.dirty_ratio** (`0758775E-...`, `D241214E-...`, `03000000-4820-...`), likely to impede logging/forensics.
- Implants **self-delete** their binaries (`... (deleted)` subjects) while maintaining C2, reducing on-disk evidence.

---

## IOC Analysis Table (Key Subset)

> Note: This table summarizes the most important IOCs; many additional nodes in the catalog support the same narrative.

| Node UUID (trunc) | Label | Event / Behavior | Phase / Reason | Related IOC | Key Evidence |
| --- | --- | --- | --- | --- | --- |
| F71F9730 | `/home/admin/Downloads/firefox/firefox` | Non-standard Firefox executed from Downloads, writes `/home/admin/profile`, initiates HTTP to 146.153.68.151:80 | Delivery / Exploitation | `80370C6E-7BAD-...` (128.55.12.110:44411->146.153.68.151:80) | Browser from Downloads, not system path; writes profile script then maintains HTTP C2. |
| 64189C2B | `/home/admin/Downloads/firefox/firefox` | Writes and executes `/home/admin/clean`, connects to 146.153.68.151:80 | Delivery / Installation | `0100D00F-44C5-...` (/home/admin/clean) | Acts as dropper for clean implant while using external HTTP. |
| 0100D00F-44C5 | `/home/admin/clean` (file) | Written by Downloads Firefox and then EXECUTED | Execution / Installation | `6818A92B-...` (/home/admin/clean subject) | Classic “drop and run” payload behavior. |
| 6818A92B | `/home/admin/clean` (subject) | Rapidly spawns many `/home/admin/clean (deleted)` clones, uses /dev/urandom, connects to 161.116.88.72:80 | Installation / C2 | `80370C6E-AAB0-...` (45226->161.116.88.72:80) | Memory-resident HTTP implant; self-deleting clones and external C2. |
| 7D18A12C | `/home/admin/clean (deleted)` | Opens `/root/Documents` then sends data to 161.116.88.72:80 | Actions on Objectives / Exfiltration | `80370C6E-AAB0-...` | Root document access followed by HTTP exfil to external server. |
| 6D18C82B | `/home/admin/clean (deleted)` | Clones, reads `/etc/passwd`, sends data over HTTP | Actions on Objectives / Data Exfiltration | `80370C6E-AAB0-...` | Credential file read immediately prior to C2 traffic. |
| FB1F9E30 | `/home/admin/profile` (subject) | Executed, clones multiple deleted children, reads /dev/urandom, connects to 161.116.88.72:80 | Installation / C2 | `80370C6E-64B2-...` (45668->161.116.88.72:80) | User-home “profile” binary masquerades as config; acts as HTTP beacon. |
| 29202531 | `/home/admin/profile (deleted)` | Reads `/etc/passwd` then sends data to 161.116.88.72:80 | Collection / C2 | `80370C6E-64B2-...` | Account enumeration followed by external HTTP send. |
| 26200C31 | `/home/admin/profile (deleted)` | Writes to `/var/log/xdev` and exfiltrates to 161.116.88.72:80 | Actions on Objectives | `0100D00F-1D12-...` (/var/log/xdev) | Custom log file likely used as covert staging for exfiltrated data. |
| 80370C6E-42AD | `128.55.12.110:44354->146.153.68.151:80` | Repeated HTTP traffic from Downloads Firefox; multiple SENDTO/RECVFROM | C2 | `4E18B22A-...` (/home/admin/Downloads/firefox/firefox) | Single external IP, repeated sends from trojanized browser ⇒ HTTP C2. |
| 80370C6E-7BAD | `128.55.12.110:44411->146.153.68.151:80` | Outbound HTTP from Downloads Firefox, likely browser-based C2 | C2 | `C21F0F30-...` (Downloads Firefox) | Focused communication to one IP over port 80 from non-standard Firefox. |
| 80370C6E-AAB0 | `128.55.12.110:45226->161.116.88.72:80` | HTTP channel with many SENDTOs from `/home/admin/clean (deleted)` | C2 | `6818A92B-...`, `6D18C82B-...` | Deleted implant maintains long-lived HTTP C2 and exfil channel. |
| 80370C6E-64B2 | `128.55.12.110:45668->161.116.88.72:80` | HTTP C2 from `/home/admin/profile` and deleted clones | C2 | `FB1F9E30-...`, `1A20AE30-...` | Ephemeral, self-deleting profile implants using HTTP port 80. |
| 34142F1F | `/home/admin/Downloads/firefox/crashreporter` | Writes cert8.db, key3.db, cookies.sqlite-shm, places.sqlite-shm, prefs-1.js; clones Firefox | Installation | `0100D00F-941A-...`, `0100D00F-951A-...` | Acts as a profile-level implant modifying certs, keys, cookies, prefs. |
| 0100D00F-951A | `.../key3.db` | Open/read by Downloads crashreporter and Thunderbird | Credential Access / Actions | `A7130B1F-...` | Key store repeatedly accessed by non-system binaries ⇒ credential harvesting. |
| 0100D00F-A41A | `.../cookies.sqlite-shm` | Modified by Downloads Firefox and crashreporter | Actions on Objectives | `A013041F-...` | Web session cookies manipulated by trojanized browser bundle. |
| 0758775E | `/usr/bin/sudo` | Executes `/sbin/sysctl`, writes `/proc/sys/vm/dirty_ratio` | Exploitation / Defense Evasion | `0100D00F-AA00-...`, `03000000-4820-...` | Privileged tampering with kernel dirty_ratio to affect disk write behavior. |
| 0100D00F-1D12 | `/var/log/xdev` | Opened and written by `/home/admin/profile (deleted)` | Actions on Objectives | `26200C31-...` | Non-standard log file used as covert storage for staged data. |
| 0100D00F-E31A | `/root/Documents` | Opened by `/home/admin/clean (deleted)` | Actions on Objectives / Collection | `7D18A12C-...` | Root-owned documents accessed by implant prior to HTTP exfil. |

---

## Mermaid Attack Graph

```mermaid
graph TD
  classDef host fill:#f5f5f5,stroke:#555,stroke-width:1px;
  classDef proc fill:#ffe0b2,stroke:#d98000,stroke-width:1px;
  classDef file fill:#e1f5fe,stroke:#0277bd,stroke-width:1px;
  classDef net fill:#f3e5f5,stroke:#6a1b9a,stroke-width:1px;
  classDef root fill:#ffebee,stroke:#b71c1c,stroke-width:1px;

  Host[Host<br>128.55.12.110]:::host

  TrojanFF[Firefox (trojanized)<br>/home/admin/Downloads/firefox]:::proc
  CleanFile[Clean payload<br>/home/admin/clean]:::file
  CleanProc[Clean implant<br>/home/admin/clean]:::proc
  ProfileFile[Profile payload<br>/home/admin/profile]:::file
  ProfileProc[Profile implant<br>/home/admin/profile]:::proc
  SudoProc[Sudo<br>/usr/bin/sudo]:::proc
  RootDocs[Root docs<br>/root/Documents]:::root
  LogXdev[Covert log<br>/var/log/xdev]:::file

  C2_FF[Browser C2<br>146.153.68.151:80]:::net
  C2_Clean[Implant C2<br>161.116.88.72:80]:::net
  C2_Profile[Implant C2<br>161.116.88.72:80]:::net

  Host -->|User executes| TrojanFF
  TrojanFF -->|Drop & write| CleanFile
  TrojanFF -->|Drop & write| ProfileFile
  CleanFile -->|EXECUTE| CleanProc
  ProfileFile -->|EXECUTE| ProfileProc

  TrojanFF -->|HTTP C2| C2_FF
  CleanProc -->|HTTP C2 / exfil| C2_Clean
  ProfileProc -->|HTTP C2 / exfil| C2_Profile

  CleanProc -->|Read| RootDocs
  CleanProc -->|Read /etc,<br>/usr,/etc/passwd| Host
  ProfileProc -->|Read /etc/passwd,<br>/sys cpu online| Host
  ProfileProc -->|Write staged data| LogXdev

  Host -->|sudo sysctl<br>vm.dirty_ratio| SudoProc
  SudoProc -->|Alter kernel<br>dirty_ratio| Host

  class Host host
  class TrojanFF CleanProc ProfileProc SudoProc proc
  class CleanFile ProfileFile RootDocs LogXdev file
  class C2_FF C2_Clean C2_Profile net
```

**Attack flow explanation:** A trojanized Firefox from the admin’s Downloads directory drops and executes the `/home/admin/clean` and `/home/admin/profile` implants, which then collect sensitive root and log data and exfiltrate it over HTTP C2 channels while a sudo-driven sysctl change reduces forensic visibility.

---

## Recommended Next Steps & Containment

1. **Immediate containment**
   - Isolate host **128.55.12.110** from the network, especially outbound HTTP to:
     - `146.153.68.151:80`
     - `161.116.88.72:80`
   - Block these IPs and any related domains at **firewall / proxy** level across the environment.

2. **Host triage & eradication**
   - Acquire **full disk and memory images** of 128.55.12.110 for forensic analysis.
   - Locate and preserve (if present in backups or unallocated space) the binaries:
     - `/home/admin/Downloads/firefox/firefox`
     - `/home/admin/Downloads/firefox/crashreporter`
     - `/home/admin/clean` and `/home/admin/profile`
   - Remove any remaining copies of these binaries and ensure they are blocked by EDR / application control.

3. **Profile and browser data review**
   - Backup and then inspect the Firefox profile: `/home/admin/.mozilla/firefox/pe11scpa.default/`:
     - `cert8.db`, `key3.db` – **diff** against known-good or rebuild; revoke any suspicious certs/keys.
     - `cookies.sqlite`, `cookies.sqlite-shm` – identify high-value web apps and **invalidate sessions** (log out, revoke tokens) on those services.
     - `places.sqlite` / `places.sqlite-shm` – identify visited admin portals or sensitive sites that may correlate with attacker objectives.
     - `prefs*.js` – look for malicious changes (proxy settings, startup URLs, extension configs).
   - Consider **migrating the user to a fresh profile**, carrying over only vetted data.

4. **Root & log data impact assessment**
   - Inventory files in `/root` and `/root/Documents` around the time `/home/admin/clean (deleted)` accessed them; treat them as **potentially exfiltrated**.
   - Inspect `/var/log/xdev` and any rotated variants; assume content may be staged for exfiltration or used to hide activity; preserve then remove.
   - Review other logs (`/var/log/auth.log`, sudo logs, shell histories) for correlated activity and possible lateral movement.

5. **Privilege & configuration review**
   - Review **sudoers** (including `/etc/sudoers.d/*`, especially the custom `iswitcher` include mentioned in narratives) for any unauthorized rules.
   - Verify current and prior values of `vm.dirty_ratio` and related `vm.dirty_*` sysctl settings; reset to policy-compliant defaults.
   - Check for additional persistence:
     - User shell profiles: `~/.profile`, `~/.bash_profile`, `~/.bashrc`, etc. for references to `/home/admin/profile` or `/home/admin/clean`.
     - Systemd services, cron jobs, or desktop autostart entries executing binaries under `/home/admin` or `Downloads`.

6. **Account & credential response**
   - Treat **all credentials and web sessions** used in this Firefox profile as **compromised**:
     - Force password resets and token revocation for the admin account and any accounts that may have been used in the browser.
     - Review SSO / IdP and VPN logs for logins from unusual IPs using this account or cookies.

7. **Network-wide hunting**
   - Search across logs and EDR for:
     - Executions of binaries under `*/Downloads/firefox/firefox` or similar non-standard Firefox paths.
     - Files named `clean`, `profile`, or similar under `/home/*` being executed, especially followed by `C2`-like HTTP.
     - Flows to `146.153.68.151:80` and `161.116.88.72:80` from other hosts.
   - If found, treat those hosts as **compromised** and repeat containment/eradication.

8. **Forensic deep-dive (for follow-up)**
   - Reverse engineer the recovered Downloads Firefox and crashreporter binaries to:
     - Confirm exploit technique(s) and C2 protocol details.
     - Extract IOC signatures (URLs, URIs, user agents, hard-coded keys) for further threat-hunting.
   - Analyze the minidump `.../61f6f5c4-...dmp` for:
     - Exploit chain information.
     - Evidence of in-memory credentials or sensitive data exposed at crash time.

9. **Hardening & user guidance**
   - Enforce policies preventing execution of **browsers and binaries from Downloads** and other user-writable locations.
   - Enable or tighten **application whitelisting** / EDR controls to flag:
     - Self-deleting processes (`(deleted)` executables).
     - User-home binaries initiating external HTTP flows.
   - Train users (especially admins) **not to run unpacked binaries from Downloads** and to favor package-managed or centrally vetted software builds.
