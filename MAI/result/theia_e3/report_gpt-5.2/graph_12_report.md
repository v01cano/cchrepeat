# Security Incident Report — Graph graph_12

## 1) Executive Summary (Attack Flow)

- **Primary infection path (user-space delivery → browser persistence):** A binary masquerading as Firefox was executed from **`/home/admin/Downloads/firefox/firefox`**. This executable exhibited **installer/dropper behavior** by writing into the privileged Firefox Native Messaging host directory (**`/etc/firefox/native-messaging-hosts/`**), including creation/use of **`gtcache`** and **`pass_mgr`** artifacts.
- **Persistence via Firefox Native Messaging abuse:** The campaign strongly centers on **Native Messaging host abuse** (system-wide under `/etc/`), enabling **browser-to-local execution**. The **`gtcache`** host repeatedly spawned **`/bin/dash`**, performed discovery, and maintained outbound communications.
- **C2 over HTTP (cleartext) as dominant control channel:** Repeated outbound HTTP traffic to **`146.153.68.151:80`** was attributed to **`gtcache`** and shell activity (**`/bin/dash`**), consistent with **beaconing/tasking**.
- **Credential access / collection indicators:** A suspicious credential-themed file **`/etc/firefox/native-messaging-hosts/passwordfile.dat`** was repeatedly read/written by the trojanized Firefox, and a helper named **`pass_mgr`** was executed—consistent with **credential stash/collection**.
- **Process/memory inspection capability staging:** A suspicious shared object **`/tmp/memtrace.so`** was dropped/used in conjunction with `gtcache`, alongside repeated reads of **`/proc/<pid>/maps`** and **`/proc/<pid>/task`**, consistent with **memory reconnaissance / injection/harvesting prep**.
- **Secondary implant/channel:** Multiple short-lived, **deleted** subjects labeled **`/home/admin/profile (deleted)`** performed **log-path interaction** (e.g., `/var/log/mail`, `/var/log/wdev`) and communicated outbound to **`161.116.88.72:80`**, consistent with an **alternate C2/exfil channel + cleanup**.
- **Access maintenance via local SSH tunneling:** Multiple **loopback SSH** flows (e.g., `127.0.0.1:* -> 127.0.0.1:22`) were initiated by `gtcache`, suggesting **local port-forwarding/tunnel-based control/pivoting**.
- **Hands-on-keyboard activity and staged tooling via SSH:** Telemetry indicates **interactive SSH** (`/dev/pts/2`) and **rsync staged** a hidden Qt-looking runfile **`/home/admin/.qt-opensource-linux-x64-5.10.1.run.XhFAC2`** which was executed by bash—consistent with **operator-driven secondary payload staging/execution**.

> Note on analyst determinations: some isolated “Firefox from Downloads” nodes were labeled **BENIGN** due to limited local-IPC-only evidence. However, multiple other nodes for the *same path* show privileged writes under `/etc/firefox/native-messaging-hosts/` and execution of `pass_mgr`, which are high-confidence malicious behaviors and outweigh benign-looking subsets.

---

## 2) Timeline (Kill-Chain Phases → Key IOCs)

> Times are not provided in the dataset; timeline is **logical/causal** ordering from observed relationships.

### Delivery
- **`/home/admin/Downloads/firefox/firefox`** (UUID: `CC3499B3-...`) executed from Downloads, consistent with initial payload staging.
- **`/usr/bin/rsync`** (UUID: `C8294E28-...`) spawned by **`sshd`**, wrote hidden Qt runfile **`/home/admin/.qt-opensource-linux-x64-5.10.1.run.XhFAC2`**.

### Exploitation / Initial Execution
- Trojanized Firefox wrote **`/etc/firefox/native-messaging-hosts/gtcache`** and executed **`/etc/firefox/native-messaging-hosts/pass_mgr`**.
- Shell involvement (`/bin/dash`) indicates scripted staging/launch chain.

### Installation / Persistence
- Creation/usage of **`/etc/firefox/native-messaging-hosts/gtcache`** (manifest/host artifact) as a durable **Native Messaging** foothold.
- Installation/placement of **`/etc/firefox/native-messaging-hosts/pass_mgr`** host entry.

### Reconnaissance / Discovery
- `gtcache` performed account and process discovery: `/etc/passwd`, `/etc/group`, extensive `/proc/*` enumeration, plus `/bin/uname` executed from a log-masqueraded context (`/var/log/mail`).
- Memory layout discovery via `/proc/<pid>/maps` and thread enumeration via `/proc/<pid>/task`.

### Command & Control
- **Primary HTTP channel:** `128.55.12.110:49721 -> 146.153.68.151:80` repeatedly driven by `gtcache` and `/bin/dash`.
- **Secondary HTTP channel:** `128.55.12.110:45668 -> 161.116.88.72:80` driven by transient/deleted `/home/admin/profile` subjects.
- **Local tunnel/control:** Loopback SSH flows `127.0.0.1:* -> 127.0.0.1:22` initiated by `gtcache`.

### Actions on Objectives (Collection/Exfil)
- Credential-themed file **`/etc/firefox/native-messaging-hosts/passwordfile.dat`** repeatedly read/written by the trojanized Firefox.
- `/home/admin/profile (deleted)` reads `/etc/passwd` then communicates to `161.116.88.72:80` (possible inventory exfil).

### Defense Evasion / Anti-Forensics
- Execution from deleted paths (`/home/admin/profile (deleted)`), repeated cloning, and interaction with log-like paths:
  - `/var/log/mail` (including “execution from log path” signal)
  - `/var/log/wdev`, `/var/log/xdev`
- Use of a masqueraded `/dev` path (`/dev/glx_alsa_675`) as covert staging/IPC.

---

## 3) IOC Analysis Table

| Node UUID | Label | Event | Phase / Reason | Related IOC | Key Evidence (Malicious Rationale) |
|---|---|---|---|---|---|
| CC3499B3-0200-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | Executed from Downloads; wrote/used passwordfile.dat; executed pass_mgr | **Delivery / Execution → Persistence** | pass_mgr (`0100D00F-0A01-...`) | Non-standard Firefox location + privileged writes under `/etc/firefox/native-messaging-hosts/` + native host execution strongly indicates trojan/dropper behavior. |
| B33501B6-0200-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | Wrote gtcache, spawned pass_mgr, accessed passwordfile.dat, HTTP to 141.43.176.203:80 | **Exploitation** | pass_mgr (`B43501B6-...`) | Cross-privilege modification under `/etc` + native host execution + external HTTP indicates compromise chain, not normal browser behavior. |
| 0100D00F-B700-2800-0000-00002BDE0334 | /etc/firefox/native-messaging-hosts/gtcache | Created/modified under /etc; linked to /bin/dash execution | **Installation (Persistence)** | Trojan Firefox (`B33501B6-...`) | Native Messaging host registration in `/etc` is a high-signal persistence mechanism enabling browser-triggered local execution. |
| B43501B6-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/pass_mgr | Executed and spawned /bin/dash | **Execution (Native Messaging abuse)** | Trojan Firefox (`B33501B6-...`) | Native host spawning shells is atypical; indicates command execution capability via browser bridge. |
| 0100D00F-0A01-2800-0000-00006A2F0F27 | /etc/firefox/native-messaging-hosts/pass_mgr | Host entry placed under /etc native-messaging-hosts | **Installation (Persistence)** | Trojan Firefox (`CC3499B3-...`) | System-wide Native Messaging host suggests durable persistence and credential-focused functionality (name “pass_mgr”). |
| 0100D00F-0D01-2800-0000-00000A315129 | /etc/firefox/native-messaging-hosts/passwordfile.dat | Repeated read/write by Downloads Firefox | **Actions on Objectives (Credential Access)** | Trojan Firefox (`CC3499B3-...`) | Password-themed data file in privileged Native Messaging directory suggests credential stash/collection buffer. |
| 7837F1B9-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | /proc maps/task inspection, local SSH loopback, outbound HTTP | **C2 + Recon + Evasion** | HTTP C2 (`80370C6E-39C2-...`) | Combines memory/process inspection, tunneling (localhost SSH), and external beacons—consistent with active implant. |
| 80370C6E-39C2-9299-4497-500000000040 | 128.55.12.110:49721->146.153.68.151:80 | Repeated outbound HTTP driven by gtcache and /bin/dash | **Command & Control** | gtcache (`B73501B6-...`) | Cleartext HTTP beaconing; abnormal that `/bin/dash` and native-messaging-host context drive sustained traffic (33+ sends). |
| B53501B6-0200-0000-0000-000000000020 | /bin/dash | Executes gtcache; performs outbound HTTP; clones gtcache repeatedly | **Execution / C2** | HTTP C2 (`80370C6E-39C2-...`) | Shell as network client to external IP:80 + repeated spawning of native-messaging host indicates scripted stager/beacon chain. |
| 5336F2B8-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | Dropped/used /tmp/memtrace.so then beaconed | **Execution / Exploitation support** | /tmp/memtrace.so (`0100D00F-A60F-...`) | Writing a .so into `/tmp` + immediate C2 beacon suggests staging a capability module (injection/scraping). |
| 0100D00F-A60F-2400-0000-0000A43DD030 | /tmp/memtrace.so | Staged shared object in /tmp; opened by gtcache | **Weaponization/Exploitation** | gtcache (`903745BA-...`) | `.so` in `/tmp` is classic transient payload location; tied to memory-map reads and suspected injection/credential access chain. |
| 03000000-C6CE-0C00-0000-000000000000 | /proc/14204/maps | Read by python2.7 and gtcache | **Recon (Memory layout discovery)** | gtcache (`903745BA-...`) | Targeted `/proc/<pid>/maps` reads indicate memory inspection/injection preparation. |
| 03000000-C3CE-0C00-0000-000000000000 | /proc/14204/task | Opened in gtcache context | **Recon (Thread enumeration)** | gtcache (`903745BA-...`) | `/proc/<pid>/task` access aligns with deeper process inspection supporting injection/evasion. |
| 7F000001-CFA9-7F00-0001-160000000040 | 127.0.0.1:43471->127.0.0.1:22 | Loopback SSH connection initiated by gtcache | **C2 / Pivot** | gtcache (`7837F1B9-...`) | Loopback SSH suggests port-forwarding/tunneling initiated by implant, not standard browser behavior. |
| 7F000001-04AB-7F00-0001-160000000040 | 127.0.0.1:43780->127.0.0.1:22 | Loopback SSH connection initiated by gtcache | **C2 / Pivot** | gtcache (`C437B3BA-...`) | Multiple local SSH sessions consistent with access maintenance/pivot channel. |
| 80370C6E-64B2-A174-5848-500000000040 | 128.55.12.110:45668->161.116.88.72:80 | Repeated outbound HTTP tied to deleted /home/admin/profile | **C2 / Potential Exfil** | /home/admin/profile (deleted) (`ED35A9B7-...`) | Repeated sends from deleted subject suggests beaconing/exfil plus anti-forensics (unlink-after-exec). |
| ED35A9B7-0200-0000-0000-000000000020 | /home/admin/profile (deleted) | Wrote /var/log/wdev; HTTP to 161.116.88.72:80; cloned | **Defense Evasion + C2** | netflow (`80370C6E-64B2-...`) | Deleted-on-disk execution + log-path tampering + outbound HTTP is a high-confidence malicious combo. |
| 0100D00F-A84B-1E00-0000-000049134A16 | /var/log/wdev | Written by deleted profile; opened by gtcache | **Defense Evasion (Masquerade)** | gtcache (`F335D6B7-...`) | Nonstandard log file used by two suspicious components suggests attacker staging/log tampering. |
| 0100D00F-A84B-1E00-0000-00008C1CB31C | /var/log/mail | Execution signal from log path; written by deleted profile | **Defense Evasion / Masquerading** | deleted profile (`223838BC-...`) | Executing from `/var/log` is highly abnormal; indicates disguised payload or telemetry-confirmed masquerade. |
| 05000000-1F32-0000-0000-000000000000 | /dev/glx_alsa_675 | Written by gtcache and deleted profile; also fluxbox I/O | **Defense Evasion / Covert IPC** | gtcache (`CA35BBB6-...`) | Unusual pseudo-device path used cross-process suggests covert buffer/IPC or hidden stash. |
| C8294E28-0300-0000-0000-000000000020 | /usr/bin/rsync | sshd-spawned rsync wrote hidden Qt .run payload | **Delivery (post-access staging)** | staged file (`0100D00F-5FC5-...`) | Operator-style staging: SSH session → rsync drops hidden executable-like file in admin home. |
| 0100D00F-5FC5-0600-0000-00008441BC36 | /home/admin/.qt-opensource-linux-x64-5.10.1.run.XhFAC2 | Written by rsync; read/executed by bash | **Execution (staged payload)** | rsync (`C8294E28-...`) | Hidden dotfile + random suffix + bash execution strongly matches attacker staging/execution pattern. |
| 0B000000-0500-0000-0000-000000000000 | /dev/pts/2 | Interactive SSH session TTY | **C2 (Hands-on-keyboard)** | sshd (`/usr/sbin/sshd`) | Heavy tty read/write with sshd/bash/sudo indicates live operator activity. |

---

## 4) Graph-Specific Narrative

## Graph graph_12

### Campaign Flow (Condensed)
1. **User-space execution:** Fluxbox session launches a Firefox binary from **Downloads**.
2. **Persistence installation:** The binary writes/creates **`/etc/firefox/native-messaging-hosts/gtcache`** and deploys/uses **`pass_mgr`**, enabling browser-triggered native execution.
3. **Credential collection:** The chain repeatedly reads/writes **`passwordfile.dat`** under the same privileged directory (highly anomalous) and repeatedly executes the helper.
4. **Implant execution & discovery:** The `gtcache` host repeatedly spawns **`/bin/dash`**, enumerates accounts/processes, reads `/proc/*` including memory maps/tasks.
5. **Capability staging:** **`/tmp/memtrace.so`** is dropped/used—consistent with memory tracing/hooking/injection support.
6. **C2 & access maintenance:** `gtcache` and `/bin/dash` beacon to **`146.153.68.151:80`**; `gtcache` also initiates **loopback SSH** to `127.0.0.1:22` consistent with tunneling.
7. **Secondary channel + evasion:** `/home/admin/profile (deleted)` repeatedly beacons to **`161.116.88.72:80`**, manipulates/masquerades as log artifacts (`/var/log/mail`, `/var/log/wdev`, `/var/log/xdev`), and deletes itself.
8. **Operator staging via SSH:** `sshd → rsync` drops hidden Qt-looking payload and executes it via an interactive bash session.

---

## 5) Mermaid Diagram (Key IOC Relationships)

```mermaid
graph TD
  Attacker[Attacker<br>Unknown]:::attacker

  Fluxbox[Launcher<br>fluxbox]:::proc
  FakeFirefox[MaliciousProc<br>Downloads_firefox]:::proc

  NM_gtcache[Persistence<br>native_gtcache]:::persist
  NM_passmgr[Helper<br>native_pass_mgr]:::persist
  PassFile[Cred_Artifact<br>passwordfile_dat]:::data

  Dash[Shell<br>bin_dash]:::proc
  Memtrace[Payload_SO<br>tmp_memtrace_so]:::malware

  C2A[C2_HTTP<br>146_153_68_151_80]:::c2
  SSHLoop[Loopback_SSH<br>127_0_0_1_22]:::tunnel

  ProfileDel[Ephemeral_Implant<br>admin_profile_deleted]:::malware
  C2B[C2_HTTP<br>161_116_88_72_80]:::c2
  LogMasq[Log_Masquerade<br>var_log_mail_wdev]:::evasion

  Attacker -->|User/initial delivery| Fluxbox
  Fluxbox -->|Launches| FakeFirefox
  FakeFirefox -->|Drops/Registers| NM_gtcache
  FakeFirefox -->|Executes native host| NM_passmgr
  FakeFirefox -->|Reads/Writes| PassFile

  NM_gtcache -->|Spawns| Dash
  NM_gtcache -->|Drops/Uses| Memtrace
  Dash -->|HTTP beacon/tasking| C2A
  NM_gtcache -->|HTTP beacon/tasking| C2A
  NM_gtcache -->|Creates tunnel| SSHLoop

  Attacker -->|Secondary implant| ProfileDel
  ProfileDel -->|HTTP beacon/exfil| C2B
  ProfileDel -->|Masquerade/tamper| LogMasq

classDef attacker fill:#222,color:#fff,stroke:#555;
classDef proc fill:#d9edf7,stroke:#31708f,color:#000;
classDef persist fill:#fcf8e3,stroke:#8a6d3b,color:#000;
classDef malware fill:#f2dede,stroke:#a94442,color:#000;
classDef c2 fill:#f8d7da,stroke:#721c24,color:#000;
classDef evasion fill:#fff3cd,stroke:#856404,color:#000;
classDef tunnel fill:#e2e3e5,stroke:#6c757d,color:#000;
classDef data fill:#e8f5e9,stroke:#2e7d32,color:#000;
```

Attack flow explanation: The attacker triggers a trojanized Firefox from Downloads that plants Firefox Native Messaging persistence (gtcache/pass_mgr), stages credential artifacts and a temp `.so`, beacons to external HTTP C2, uses loopback SSH for tunneling, and runs a secondary self-deleting `/home/admin/profile` component that tampers with logs and beacons to a second C2.

---

## 6) Recommended Next Steps / Containment Guidance

### Immediate containment (priority)
1. **Block egress** (at firewall/proxy) to:
   - `146.153.68.151:80`
   - `161.116.88.72:80`
2. **Isolate host** `128.55.12.110` from the network (or at least restrict outbound HTTP/80 and SSH) until persistence is removed.
3. **Disable Firefox Native Messaging persistence**:
   - Quarantine and remove suspicious entries under **`/etc/firefox/native-messaging-hosts/`** (preserve copies for forensics first).
4. **Hunt and stop running processes** tied to:
   - `gtcache`, `pass_mgr`, any processes with `(deleted)` in executable path
   - suspicious loopback SSH clients establishing `127.0.0.1:* -> 127.0.0.1:22`

### Forensic collection (to confirm scope and objectives)
1. **Acquire artifacts and compute hashes**:
   - `/etc/firefox/native-messaging-hosts/gtcache` (manifest contents: name, allowed_origins/extensions, path)
   - `/etc/firefox/native-messaging-hosts/pass_mgr`
   - `/etc/firefox/native-messaging-hosts/passwordfile.dat`
   - `/tmp/memtrace.so`
   - `/home/admin/.qt-opensource-linux-x64-5.10.1.run.XhFAC2` and `/home/admin/qt-opensource-linux-x64-5.10.1.run`
2. **Network enrichment:** Extract HTTP metadata (Host/URI/User-Agent, sizes, periodicity) for both C2 channels to classify **beacon vs exfil**.
3. **SSH investigation:** Correlate loopback SSH activity with:
   - `sshd` auth logs (Accepted/Failed, user, key fingerprints)
   - process command lines to identify `ssh -L/-R/-D/-N` port-forwarding
4. **Log integrity checks:** Review `/var/log/mail`, `/var/log/wdev`, `/var/log/xdev` for tampering, anomalous entries, or embedded payload content.

### Eradication & recovery
- Reinstall/repair Firefox (or redeploy from trusted package sources) and **remove untrusted extensions**; validate native messaging host directories are pristine.
- Rotate credentials potentially exposed (local accounts, browser-saved passwords, SSH keys, tokens). Assume credentials may be compromised given passwordfile/pass_mgr activity.
- Add detections:
  - Writes/exec from `/etc/firefox/native-messaging-hosts/`
  - Execution from deleted binaries and `/var/log/*` paths
  - `.so` loads from `/tmp`
  - loopback SSH tunnels initiated by non-ssh processes

---

### High-Confidence Major IOCs (for quick action)
- **C2:** `146.153.68.151:80`, `161.116.88.72:80`
- **Persistence:** `/etc/firefox/native-messaging-hosts/gtcache`, `/etc/firefox/native-messaging-hosts/pass_mgr`
- **Credential artifact:** `/etc/firefox/native-messaging-hosts/passwordfile.dat`
- **Payload module:** `/tmp/memtrace.so`
- **Evasion/masquerade:** `/var/log/mail`, `/var/log/wdev`, `/var/log/xdev`, `/dev/glx_alsa_675`
- **Staged payload:** `/home/admin/.qt-opensource-linux-x64-5.10.1.run.XhFAC2`
