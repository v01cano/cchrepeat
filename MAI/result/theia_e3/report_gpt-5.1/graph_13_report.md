## Graph graph_13 – SSH-Driven Post-Exploitation with Sudo Tuning and Logrotate/Init Abuse

---

### 1. Executive Summary

- An external actor obtained interactive SSH access as `admin` via `/usr/sbin/sshd`, establishing a long‑lived TTY session on `/dev/pts/2` and spawning many `/bin/bash` shells.
- From these shells, the attacker repeatedly invoked `/usr/bin/sudo` to gain/abuse root and used `/sbin/sysctl` and direct `/proc` writes to modify `vm.dirty_ratio`, live‑tuning kernel VM writeback behavior.
- The same session showed intensive use of shells (`/bin/bash`, `/bin/dash`) and sudo over the SSH TTY, plus `/usr/bin/scp` usage to transfer files, consistent with hands‑on keyboard C2.
- Separately, the attacker appears to have abused the logrotate execution chain: `/usr/sbin/logrotate` spawned `/bin/dash` shells, which inspected logrotate configs, manipulated logrotate state files, and in some cases repeatedly invoked `/sbin/initctl` and `/lib/init/upstart-job`, suggesting covert service/init manipulation and potential persistence.
- Several `/bin/dash` shells engaged in abnormal NETLINK or LOCAL socket communication and job/service control, behaving more like scripted attack infrastructure than benign cron/logrotate helpers.
- No explicit data theft is visible in this graph beyond one `scp` session, but the combination of SSH C2, kernel parameter tuning, service/init abuse, and logrotate configuration reconnaissance strongly indicates post‑compromise operations with a focus on stealth and environment control.

---

### 2. Timeline by Kill-Chain Phase and Key IOCs

> Ordering is approximate, derived from process relationships and roles rather than precise timestamps.

#### Initial Access & Delivery

- **`/usr/sbin/sshd` – A4523BDB-0300-0000-0000-000000000020**  
  - **Phase:** Delivery / Initial Access  
  - Accepts inbound SSH connection (`LOCAL:0->NA:0`), authenticates `admin`, spawns interactive `/bin/bash` shells and writes to `/home/admin/.bash_history`.  
  - Establishes PTY `/dev/pts/2` for the session.

- **PTY ` /dev/pts/2` – 0B000000-0500-0000-0000-000000000000**  
  - **Phase:** Command & Control  
  - Central TTY for SSH session; heavily used by sshd, multiple bash/dash shells, `sudo`, and `scp`.

#### Command & Control (Interactive Session)

- **`/usr/sbin/sshd` – A4523BDB, 6243EFD7, D943F2D7, E345E0D9, FB4EFDDA**  
  - **Phase:** Command & Control  
  - Clone dozens of `/bin/bash` shells; manage I/O on `/dev/pts/2`; write `.bash_history` for `admin`.

- **`/bin/bash` login shells – FD72D1F6, 660B4F0D, 6921ED22, 2C492FDA, 7B7EA9FE, DE45E0D9, 524808DA, 4E4DBADA, 9D5004DB, B75462DB, 12533BDB, A5523BDB, AD523BDB, 524808DA**  
  - **Phase:** C2 / Execution  
  - Spawned from sshd, attached to `/dev/pts/2`; some behave normally (running `top`), others immediately pivot to `sudo` or to `/bin/dash` with minimal history interaction.

- **NETLINK channels – 0A00063C-FD72-0A00-063C-000000000040 & 0A00063C-660B-0A00-063C-000000000040**  
  - **Phase:** Command & Control  
  - `NETLINK:29437->NETLINK:0` and `NETLINK:2918->NETLINK:0` show `/bin/bash` directly doing bidirectional NETLINK send/recv with kernel endpoint 0, atypical for a shell and suggestive of a covert or low‑level control channel.

- **`/usr/bin/scp` – 8A164618-0400-0000-0000-000000000020**  
  - **Phase:** Command & Control / Potential Exfiltration  
  - SSH file transfer from 128.55.12.110 → 128.55.12.118:22; interacts with `/dev/tty` and `/dev/pts/2` and `~/.ssh/known_hosts`.

#### Privilege Escalation & Kernel Tuning

- **`/bin/bash` → `sudo` parents – FD72D1F6, 660B4F0D, 6921ED22, 2C492FDA, 7B7EA9FE**  
  - **Phase:** Privilege Escalation (setup)  
  - Immediately execute `/usr/bin/sudo` on login; heavy reads of `/etc/sudoers`, `/etc/sudoers.d/iswitcher`, and PAM stacks.

- **Sudo + VM tuning IOCs (all modifying `vm.dirty_ratio`):**  
  - **FE72D1F6-0300-0000-0000-000000000020 – `/usr/bin/sudo`**  
  - **2D492FDA-0300-0000-0000-000000000020 – `/usr/bin/sudo`**  
  - **670B4F0D-0400-0000-0000-000000000020 – `/usr/bin/sudo`**  
  - **6A21ED22-0400-0000-0000-000000000020 – `/usr/bin/sudo`**  
  - **7C7EA9FE-0300-0000-0000-000000000020 – `/usr/bin/sudo`**  
  - **BD125E13-0400-0000-0000-000000000020 – `/usr/bin/sudo`**  
  - **012CAB42-0400-0000-0000-000000000020 – `/usr/bin/sudo` (root shell)**  
  - **Phase:** Privilege Escalation / Execution / Defense Evasion  
  - Common pattern: cloned from `/bin/bash`, execute `/sbin/sysctl`, **write to `/proc/sys/vm/dirty_ratio`**, read `/proc/version`, `/sys/devices/system/cpu/online`, `/etc/passwd`, and write to `/dev/pts/2`.

- **Kernel tunable – `/proc/sys/vm/dirty_ratio` – 03000000-4820-0000-0000-000000000000**  
  - **Phase:** Privilege Escalation / Defense Evasion (target)  
  - Directly written by multiple sudo processes; changes live VM writeback behavior.

- **`/sbin/sysctl` – 0100D00F-AA00-1C00-0000-0000488A1C0C**  
  - **Phase:** Execution helper  
  - Executed repeatedly under sudo/bash to mediate kernel parameter changes.

- **Root shell via sudo – `/usr/bin/sudo` 012CAB42 + `/bin/bash` 002CAB42**  
  - **Phase:** Privilege Escalation  
  - Sudo spawns an interactive root bash attached to `/dev/pts/2`, then performs vm.dirty_ratio tuning.

#### Logrotate / Logging Configuration Recon & Possible Exploitation

- **Logrotate-driven shell chain (benign vs. abused):**

  - **Benign logrotate use (baseline in this graph)**  
    - **AC3C9CBD / CA3CA6BD / CB3CA6BD / CC3CA6BD / CF3CA6BD – `/usr/sbin/logrotate`**  
      - Rotate apport, cups, syslog, salt-minion logs with expected `gzip` helpers.  
      - **Phase:** Benign maintenance.

  - **Abused logrotate instances (ANOMALY / Exploitation):**  
    - **AD3C9CBD-0300-0000-0000-000000000020 – `/usr/sbin/logrotate` (subject)**  
    - **CD3CA6BD-0300-0000-0000-000000000020 – `/usr/sbin/logrotate` (subject)**  
      - **Phase:** Exploitation  
      - Core anomaly: perform **EVENT_EXECUTE/CLONE to `/bin/dash`** but **do not** open `/etc/logrotate.conf`, `/etc/logrotate.d/*`, or log files; act primarily as a shell launcher.

- **Logrotate helper shell – AB3C9CBD-0300-0000-0000-000000000020 – `/bin/dash`**  
  - Appears twice in narratives:
    - As potential IOC: shell reading many logrotate configs, `status.clean`, and connecting to LOCAL;  
    - But **analyst determination marks it BENIGN** routine log rotation; treat it as **false IOC / baseline**.

#### Logrotate Config Recon (Defense Evasion Prep)

- **/etc/logrotate.conf – 0100D00F-AB00-1800-0000-00004824C11D**  
- **/etc/logrotate.d – 0100D00F-4900-1800-0000-000048090A1D**  
- **/etc/logrotate.d/apport – 0100D00F-A506-1800-0000-000048494C2C**  
- **/etc/logrotate.d/rsyslog – 0100D00F-AD06-1800-0000-000048494C2C**  
- **/etc/logrotate.d/upstart – 0100D00F-B106-1800-0000-000048494C2C**  
  - **Phase:** Reconnaissance / Defense Evasion prep  
  - All are **read directly by `/bin/dash`** (not by logrotate), deviating from benign baseline where only `/usr/sbin/logrotate` reads these.  
  - Indicates shell‑level inspection of log rotation rules for apport, rsyslog, upstart etc., likely to understand logging retention and possible hook points.

- **Logrotate state dir – `/var/lib/logrotate` – 0100D00F-713E-2000-0000-000048FE9E01**  
  - **Phase:** Recon / Evasion  
  - Opened by `/bin/bash` and `/bin/dash` instead of only logrotate; suggests manual inspection of rotation state used to hide or time log tampering.

#### Init/Service Abuse & Job Control

- **Init control binary – `/sbin/initctl` – 0100D00F-3F00-1C00-0000-000048F10E08**  
  - **Phase:** Actions on Objectives  
  - Repeatedly executed from multiple `/bin/dash` subjects: 463C70BC, C13C9CBD, C53C9CBD, C73C9CBD, CE3CA6BD.

- **Upstart job helper – `/lib/init/upstart-job` – 0100D00F-7903-1400-0000-000048577333**  
  - **Phase:** Actions on Objectives (potential persistence/stealth)  
  - Executed by **BE3C9CBD `/bin/dash`**, with output suppressed to `/dev/null`, and within a clone swarm of dash shells.

- **Dash shells driving init/system services:**  
  - **463C70BC-0300-0000-0000-000000000020 – `/bin/dash`** (cron → dash → initctl + DBus libs + LOCAL netflow)  
  - **C13C9CBD-0300-0000-0000-000000000020 – `/bin/dash`** (dash → initctl + LOCAL netflow + DBus libs)  
  - **C53C9CBD-0300-0000-0000-000000000020 – `/bin/dash`** (dash → initctl + LOCAL netflow + CLONE)  
  - **C73C9CBD-0300-0000-0000-000000000020 – `/bin/dash`** (dash → initctl + DBus libs + LOCAL netflow)  
  - **CE3CA6BD-0300-0000-0000-000000000020 – `/bin/dash`** (from logrotate, uses DBus libs + initctl + LOCAL netflow)  
  - **BE3C9CBD-0300-0000-0000-000000000020 – `/bin/dash`** (clone swarm, runs `/lib/init/upstart-job`, writes to `/dev/null`)  
  - **Phase:** Execution / Actions on Objectives  
  - Pattern: shells spawned from cron/logrotate/other shells, load DBus/nih libs, execute `initctl`/`upstart-job`, clone additional dash children, and in several cases communicate over LOCAL sockets. Suggests scripted service manipulation and possibly job‑based persistence.

---

### 3. IOC Analysis Table

> Focused on high-value, clearly malicious or campaign‑critical IOCs. Benign or clearly baseline nodes omitted for brevity.

| Node UUID | Label | Event / Behavior Summary | Phase / Reason | Related IOC (UUID:Label) | Key Evidence |
| --- | --- | --- | --- | --- | --- |
| A4523BDB-0300-0000-0000-000000000020 | `/usr/sbin/sshd` | Accepts inbound SSH, spawns many `/bin/bash` on PTY, writes to `/home/admin/.bash_history` | Delivery / C2 | FEFFFFFF-0000-FFFF-FFFF-000000000040:`LOCAL:0->NA:0` ; 0B000000-0500...:`/dev/pts/2` | Multiple EVENT_CLONE to bash, TTY I/O, history writes establish interactive remote shell for `admin`. |
| 0B000000-0500-0000-0000-000000000000 | `/dev/pts/2` | Shared TTY for sshd, bash, dash, sudo, scp | Command & Control | A4523BDB:`sshd`, FD72D1F6+other bash, 2D492FDA+sudo, 8A164618:`scp` | High‑volume read/write from sshd and multiple shells plus sudo and scp indicates active remote operator session. |
| FD72D1F6-0300-0000-0000-000000000020 | `/bin/bash` | SSH‑spawned bash that immediately runs sudo; heavy PAM/sudoers access; drives NETLINK C2 | Privilege Escalation / C2 | FE72D1F6:`sudo`; 0A00063C-FD72...:`NETLINK:29437->0` | sshd parent, PAM/sudo config reads, plus direct NETLINK send/recv from shell. |
| 0A00063C-FD72-0A00-063C-000000000040 | `NETLINK:29437->NETLINK:0` | Bash directly recvmsg/sendto to kernel via NETLINK | Command & Control | FD72D1F6:`/bin/bash` | Interactive shell handling NETLINK I/O is atypical, suggesting concealed kernel‑level C2/backdoor channel. |
| 660B4F0D-0400-0000-0000-000000000020 | `/bin/bash` | SSH bash that runs sudo, probes PAM & `/etc/sudoers.d/iswitcher`, uses NETLINK | Privilege Escalation / C2 | 670B4F0D:`sudo`; 0A00063C-660B...:`NETLINK:2918->0` | Immediate sudo, heavy PAM/sudoers reads incl. custom drop‑in, plus direct NETLINK traffic. |
| 0A00063C-660B-0A00-063C-000000000040 | `NETLINK:2918->NETLINK:0` | Bash (pid 2918) bidirectionally talks to kernel via NETLINK | Command & Control | 660B4F0D:`/bin/bash` | No benign baseline for bash driving NETLINK; pattern fits low‑level C2 or kernel manipulation. |
| FE72D1F6-0300-0000-0000-000000000020 | `/usr/bin/sudo` | From bash, executes `/sbin/sysctl`, writes `/proc/sys/vm/dirty_ratio`, uses TTY | Execution / Priv Esc | FD72D1F6:`/bin/bash`; 0100D00F-AA00...:`/sbin/sysctl`; 03000000-4820...:`/proc/sys/vm/dirty_ratio` | Sudo writing vm.dirty_ratio and calling sysctl is absent from benign sudo baselines. |
| 2D492FDA-0300-0000-0000-000000000020 | `/usr/bin/sudo` | Interactive sudo modifies vm.dirty_ratio via sysctl and direct /proc write | Priv Esc / Defense Evasion | 2C492FDA:`bash`; 03000000-4820...; 0100D00F-AA00... | Interactive TTY sudo session changing a sensitive kernel VM parameter. |
| 670B4F0D-0400-0000-0000-000000000020 | `/usr/bin/sudo` | Similar pattern: sysctl + write `/proc/sys/vm/dirty_ratio` | Execution / Priv Esc | 660B4F0D:`bash`; 03000000-4820... | Diverges from benign sudo by performing live kernel tuning. |
| 6A21ED22-0400-0000-0000-000000000020 | `/usr/bin/sudo` | Writes vm.dirty_ratio, executes sysctl, interactive on `/dev/pts/2` | Priv Esc / Defense Evasion | 6921ED22:`bash`; 0B000000-0500... | Kernel writeback tuning from an SSH‑driven sudo session. |
| 7C7EA9FE-0300-0000-0000-000000000020 | `/usr/bin/sudo` | Same vm.dirty_ratio pattern with sysctl and TTY I/O | Privilege Escalation | 7B7EA9FE:`bash`; 03000000-4820... | Cluster of identical sudo behaviors indicates deliberate kernel tuning, not incidental. |
| BD125E13-0400-0000-0000-000000000020 | `/usr/bin/sudo` | Sudo executes sysctl and writes vm.dirty_ratio as root | Privilege Escalation | BC125E13:`bash`; 03000000-4820... | Uses sudo as vehicle to change VM kernel parameter. |
| 012CAB42-0400-0000-0000-000000000020 | `/usr/bin/sudo` | Root-privileged sudo spawns interactive root bash, then sysctl+dirty_ratio | Priv Esc | 002CAB42:`root bash`; 03000000-4820... | Converts sudo into persistent root shell plus kernel tuning. |
| 03000000-4820-0000-0000-000000000000 | `/proc/sys/vm/dirty_ratio` | Kernel tunable repeatedly written via sudo | Priv Esc / Defense Evasion (target) | Multiple sudo nodes above | Live VM writeback tuning used by attacker’s sudo sessions. |
| AD3C9CBD-0300-0000-0000-000000000020 | `/usr/sbin/logrotate` | Spawns `/bin/dash` via EXEC/CLONE instead of rotating logs | Exploitation | AE3C9CBD, C83C9CBD:`/bin/dash`; 0100D00F-1C00...:`/bin/dash` file | Deviation from benign logrotate (no config/log reads, just shell launching). |
| CD3CA6BD-0300-0000-0000-000000000020 | `/usr/sbin/logrotate` | Clones `/bin/dash`, does not touch typical configs/logs | Exploitation | CE3CA6BD:`/bin/dash`; 0100D00F-1C00... | Used as LOTL launcher for shells instead of log rotation. |
| 0100D00F-AB00-1800-0000-00004824C11D | `/etc/logrotate.conf` | Read by `/bin/dash` instead of just logrotate | Recon / Evasion prep | AB3C9CBD:`dash`; logrotate subjects | Shell-level inspection of global logrotate config – potential staging for log tampering. |
| 0100D00F-4900-1800-0000-000048090A1D | `/etc/logrotate.d` | Opened by `/bin/dash` | Recon / Evasion prep | AB3C9CBD:`dash` | Shell interacting with entire logrotate.d dir, deviating from baseline. |
| 0100D00F-A506-1800-0000-000048494C2C | `/etc/logrotate.d/apport` | Read by `/bin/dash` (not logrotate) | Recon (logs) | AB3C9CBD:`dash` | Indicates manual recon of apport log rotation policy by attacker shell. |
| 0100D00F-AD06-1800-0000-000048494C2C | `/etc/logrotate.d/rsyslog` | Read by `/bin/dash` | Recon (logs) | AB3C9CBD:`dash` | Attacker shell inspecting rsyslog rotation – key for hiding syslog traces. |
| 0100D00F-713E-2000-0000-000048FE9E01 | `/var/lib/logrotate` | Opened by `/bin/bash`/`/bin/dash` | Recon / Evasion | AB3C9CBD, other shells | Shell-level access to logrotate state rather than logrotate itself. |
| 463C70BC-0300-0000-0000-000000000020 | `/bin/dash` | Cron‑spawned shell using DBus libs, connects LOCAL:0, executes `initctl` | Execution / Actions on Obj | 0100D00F-3F00...:`/sbin/initctl`; 0100D00F-6B10...:libnih-dbus | Cron→dash→initctl chain for service manipulation. |
| C13C9CBD-0300-0000-0000-000000000020 | `/bin/dash` | CLONEs child dash, executes `initctl`, uses LOCAL netflow + DBus libs | Execution / Actions on Obj | 0100D00F-3F00...; C03C9CBD:`dash` | Shell orchestrator for initctl calls. |
| C53C9CBD-0300-0000-0000-000000000020 | `/bin/dash` | Executes `initctl`, uses DBus libs and LOCAL:0 netflow | Execution / Anomalous | 0100D00F-3F00...; BE3C9CBD:`dash` | Service/jobs control via shell plus IPC. |
| C73C9CBD-0300-0000-0000-000000000020 | `/bin/dash` | Uses DBus libs + `initctl`, LOCAL sockets | Execution / Anomalous | 0100D00F-3F00... | Another dash in same service‑manipulation cluster. |
| CE3CA6BD-0300-0000-0000-000000000020 | `/bin/dash` | Spawned from logrotate; loads DBus libs, executes `initctl`, uses LOCAL netflow | Execution | CD3CA6BD:`logrotate`; 0100D00F-3F00... | Logrotate-abused shell controlling init/services. |
| BE3C9CBD-0300-0000-0000-000000000020 | `/bin/dash` | Clones 6 dash children, executes `/lib/init/upstart-job`, writes to `/dev/null` | Actions on Objectives | 0100D00F-7903...:`upstart-job`; C03C9CBD/BF3C9CBD/C43C9CBD… | Covert upstart job execution chain with suppressed output. |
| 0100D00F-7903-1400-0000-000048577333 | `/lib/init/upstart-job` | Repeatedly executed by dash clones | Actions on Objectives | BE3C9CBD and child dash nodes | Abused job helper, invoked from shells instead of init. |
| 8A164618-0400-0000-0000-000000000020 | `/usr/bin/scp` | SSH file transfer to remote 128.55.12.118:22 | C2 / Potential Exfiltration | 0B000000-0500...:`/dev/pts/2`; EE42EFD7:`sshd` | Normal scp behavior but tied to attacker TTY; content unknown. |

---

### 4. Graph graph_13 – Narrative Summary

All activity in scope belongs to **graph_13**, representing a single compromised host.

1. **Initial foothold via SSH**: An attacker authenticates to `/usr/sbin/sshd` as `admin`, obtains an interactive shell on `/dev/pts/2`, and begins issuing commands via multiple `/bin/bash` instances.
2. **Interactive C2 and tooling**: The operator uses the session to run standard tools (`top`, `bsd-write`, `scp`) but also drives `sudo` frequently from bash, reads a custom sudoers drop‑in (`/etc/sudoers.d/iswitcher`), and spawns `/bin/dash` subshells.
3. **Privileged kernel tuning**: Several distinct `sudo` processes execute `/sbin/sysctl` and write to `/proc/sys/vm/dirty_ratio`, changing kernel VM writeback behavior repeatedly from an interactive TTY, which has no benign analog in the reference data.
4. **Low‑level NETLINK control**: At least two bash processes communicate directly with the kernel via NETLINK sockets (`NETLINK:29437->0`, `NETLINK:2918->0`), which is highly atypical for shells and consistent with rootkit‑style or custom local C2 channels.
5. **Logrotate chain reconnaissance and partial abuse**: The attacker’s dash shells read `/etc/logrotate.conf`, multiple `/etc/logrotate.d/*` entries (including `rsyslog`, `apport`, `upstart`), and `/var/lib/logrotate`, suggesting study of log rotation behavior. A subset of logrotate instances (`AD3C9CBD`, `CD3CA6BD`) are misused primarily to spawn `/bin/dash` rather than rotate logs.
6. **Service/init manipulation via shells**: A cluster of dash shells, some spawned from cron and some from logrotate, load DBus/nih libs and repeatedly execute `/sbin/initctl` and `/lib/init/upstart-job` while cloning further dash children and discarding output to `/dev/null`. This indicates job/service control that bypasses standard tooling, likely used to start/stop services, modify jobs, or embed persistence.
7. **No explicit malware binary**: The campaign appears to rely heavily on **living-off-the-land** techniques—abusing sshd, sudo, logrotate, initctl, upstart-job, and shell scripts—rather than dropping new binaries, making forensic reconstruction heavily dependent on command histories and config diffs.

---

### 5. Mermaid Attack Flow Diagram

```mermaid
graph TD
  classDef benign fill:#e0f7fa,stroke:#0277bd,stroke-width:1px,color:#000;
  classDef malicious fill:#ffebee,stroke:#c62828,stroke-width:1px,color:#000;
  classDef infra fill:#f3e5f5,stroke:#6a1b9a,stroke-width:1px,color:#000;

  Attacker[Attacker<br>remote client]:::infra
  SSHD[/usr_sbin_sshd<br>A4523BDB...]:::malicious
  TTY[/dev_pts_2<br>interactive TTY]:::malicious
  BashC2[/bin_bash<br>FD72D1F6...]:::malicious
  SudoVM[/usr_bin_sudo<br>vm.dirty_ratio IOCs]:::malicious
  Sysctl[/sbin_sysctl]:::malicious
  DirtyRatio[/proc_sys_vm_dirty_ratio]:::malicious
  Netlink1[NETLINK_29437_0<br>0A00063C-FD72...]:::malicious
  LogrotateE[/usr_sbin_logrotate<br>AD3C9CBD/CD3CA6BD]:::malicious
  DashInit[/bin_dash<br>initctl/upstart-job cluster]:::malicious
  Initctl[/sbin_initctl]:::malicious
  UpstartJob[/lib_init_upstart-job]:::malicious
  LogCfg[/etc_logrotate_d_*<br>apport/rsyslog/upstart]:::malicious
  Scp[/usr_bin_scp<br>128.55.12.110:51669->128.55.12.118:22]:::infra

  Attacker -->|SSH login| SSHD
  SSHD -->|spawn shells| TTY
  SSHD -->|clone bash| BashC2
  BashC2 -->|interactive I/O| TTY
  BashC2 -->|invoke sudo| SudoVM
  SudoVM -->|exec sysctl| Sysctl
  SudoVM -->|write| DirtyRatio
  BashC2 -->|NETLINK C2| Netlink1

  SSHD -->|scp session| Scp

  BashC2 -->|spawn /bin_dash| DashInit
  LogrotateE -->|exec /bin_dash| DashInit
  DashInit -->|read configs| LogCfg
  DashInit -->|exec| Initctl
  DashInit -->|exec| UpstartJob

  class Attacker,Scp,SSHD,TTY,BashC2,SudoVM,Sysctl,DirtyRatio,Netlink1,LogrotateE,DashInit,Initctl,UpstartJob,LogCfg malicious
```

*This flow shows a remote attacker using sshd to obtain an interactive bash shell, abusing sudo to tune kernel VM behavior and leverage NETLINK C2, then pivoting into logrotate- and dash‑based init/job abuse to control services and logging.*

---

### 6. Recommended Next Steps / Containment Guidance

#### A. Immediate Containment

1. **Isolate the host**  
   - Remove from network or segment tightly; block SSH from untrusted sources.  
   - If business‑critical, enforce just-in-time access via bastion with strong MFA.

2. **Terminate malicious sessions**  
   - Identify all active `sshd` children tied to `/dev/pts/2` (and other suspicious PTYs).  
   - Kill associated `bash`, `dash`, `sudo`, and suspicious `logrotate` processes.

3. **Revoke and rotate credentials**  
   - Disable or lock the `admin` account pending review.  
   - Force rotation of all SSH keys and passwords used on this host; search for reuse across environment.

4. **Capture volatile evidence before full cleanup**  
   - Memory image, full process list, open files, network sockets.  
   - Copy `/home/admin/.bash_history`, `/root/.bash_history`, and any TTY recording (auditd, ttyrec).  
   - Export `/var/log/auth.log`, `/var/log/secure`, `/var/log/syslog`, `/var/log/upstart/*` for the relevant window.

#### B. Forensic Deep-Dive

1. **Reconstruct the SSH attack path**  
   - From sshd logs, determine: source IP, authentication method (password vs key), and when the first suspicious session began.  
   - Correlate with SIEM/IDS to see if that IP appears elsewhere (bruteforce, scanning, prior alerts).

2. **Audit sudo misuse and root activity**  
   - Extract all `sudo` logs (`/var/log/auth.log`) for `admin` and any other users.  
   - Pay special attention to commands involving `sysctl`, `/proc/sys/vm/*`, editing of `/etc/sudoers*`, and shell escapes (`sudo su`, `sudo -s`).  
   - Review `root` shell histories for commands beyond vm.dirty_ratio tuning.

3. **Investigate kernel tuning changes**  
   - Determine current and prior values of `vm.dirty_ratio` and other VM tunables (`vm.dirty_background_ratio`, etc.).  
   - Correlate the timestamps of vm.dirty_ratio modifications with any large file operations (tar/rsync/scp, backups, database dumps, etc.) or unusual spikes in disk I/O.

4. **Assess NETLINK-based C2 / rootkit risk**  
   - List loaded kernel modules and compare against a known-good baseline; look for unsigned or unusual modules.  
   - Search memory and binaries for references to the specific NETLINK IDs (2918, 29437) and any custom netlink families.  
   - Examine any userland agents that might be wrapping bash to use NETLINK (LD_PRELOAD, custom shared libraries).

5. **Examine logrotate and logging configs for tampering**  
   - Diff `*/etc/logrotate.conf` and `*/etc/logrotate.d/*` against clean packages or backups.  
   - Look for unexpected `postrotate`/`prerotate`/`sharedscripts` sections that execute shells or nonstandard binaries.  
   - Review `rsyslog` config (`/etc/rsyslog.conf`, `/etc/rsyslog.d/*`) for dropped facilities, filters, or offloading to attacker-controlled destinations.

6. **Review init / job definitions**  
   - Audit Upstart or other init job definitions under `/etc/init/`, `/etc/init.d/`, `/lib/init`, `/etc/systemd/system/` (if present).  
   - Look for newly created or recently modified jobs/services that call shells, remote scripts, or obscure executables.  
   - Correlate job start/stop events with the times when dash shells executed `initctl` and `upstart-job`.

#### C. Environment-Wide Hunting

1. **Search for repeated patterns**  
   - Across other hosts, search telemetry for:  
     - `sudo` processes writing to `/proc/sys/vm/dirty_ratio` or invoking `sysctl` unusually.  
     - `logrotate` spawning `/bin/dash` or any shell instead of just `gzip`.  
     - `/bin/dash` executing `initctl` or `upstart-job`.  
     - Shells (`bash`, `dash`) with NETLINK endpoints similar to `NETLINK:*->NETLINK:0`.

2. **SSH & account abuse**  
   - Hunt for `admin` logins (or similar privileged accounts) from the same external IPs.  
   - Check for new users, group changes, or sudoers modifications across fleet.

3. **File integrity checks**  
   - Verify integrity of key binaries: `/usr/sbin/sshd`, `/bin/bash`, `/bin/dash`, `/usr/sbin/logrotate`, `/sbin/initctl`, `/lib/init/upstart-job`, libc, libdbus, libnih*.  
   - Use package manager verification or central golden images; re-install if any mismatches.

#### D. Remediation & Hardening

1. **Reset kernel tunables**  
   - Restore `vm.dirty_ratio` (and related VM settings) to vendor defaults or approved hardened values via `/etc/sysctl.conf` and reboot/reload.  
   - Ensure no malicious or unapproved sysctl entries exist in configuration files.

2. **Harden SSH**  
   - Enforce key‑based auth with MFA where possible; disable password login for privileged users.  
   - Restrict `sshd` exposure via firewall/VPN; enable rate‑limiting and anomaly detection on SSH.

3. **Harden sudo**  
   - Review and clean up `/etc/sudoers` and `/etc/sudoers.d/*` (specifically remove or validate `/etc/sudoers.d/iswitcher`).  
   - Enforce least privilege: avoid `NOPASSWD` for high‑risk commands; require TTY and logging for all sudo.

4. **Constrain logrotate & init abuse**  
   - Ensure logrotate configs do not contain arbitrary shell commands unless strictly necessary; separate operational scripts from core rotation.  
   - Protect `/etc/logrotate*` and init job directories with strict ownership and change‑control; monitor for edits.  
   - Consider disabling legacy initctl/upstart on systems where not needed, or at least alert on shells executing them.

5. **Enhance monitoring**  
   - Add detections for:
     - `sudo` → `sysctl` → `/proc/sys/*` writes (especially `vm.*`) from interactive TTYs.  
     - sshd spawning many shells from one session or long‑lived shells on one PTY.  
     - `logrotate` or cron‑spawned shells executing service-management tools (`initctl`, `systemctl`, `upstart-job`).  
     - Shells with direct NETLINK communications.

6. **Consider system rebuild**  
   - If rootkit or deep persistence cannot be ruled out (especially given NETLINK behavior), plan for a clean OS reinstallation from trusted media and restoration of only verified data/configs.

---

This graph shows a sophisticated post‑compromise campaign that stays heavily within native OS tooling. Effective response will depend on combining process‑graph insights above with log and config diffs, plus fleet‑wide hunting for similar patterns.