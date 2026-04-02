## Graph graph_13 — Post-Compromise Privileged Host Tuning + SSH Service Respawn

### 1) Executive summary (attack flow)
- **Interactive access is implied via SSH-backed TTY**: multiple actions occur on **`/dev/pts/2`**, consistent with an operator-driven session (sshd ↔ bash ↔ sudo).
- **Privilege use / escalation is evidenced**: **`/usr/bin/sudo`** is repeatedly invoked from **`/bin/bash`** to run **`/sbin/sysctl`** and **write to `/proc/sys/vm/dirty_ratio`**, indicating privileged modification of kernel VM writeback behavior.
- **Potential persistence/availability via SSH**: **`/sbin/init`** shows an **anomalously high volume of cloning `sshd`** (dozens to ~100 spawns), consistent with aggressive respawn/crash-looping or tampered supervision intended to keep SSH access continuously available.
- **Gaps**: No direct evidence of initial access (Delivery) or explicit outbound C2 beyond the implied SSH channel; no clear actions-on-objectives (collection/exfil/destruction) are directly observed after tuning.

---

### 2) Timeline (kill-chain oriented)
> Note: Times are not provided; ordering is reconstructed from process relationships and investigator narratives.

- **Delivery / Initial access (Not observed)**
  - Hypothesis: Operator arrived via **SSH interactive session** (supported by **sshd → bash** and heavy **`/dev/pts/2`** activity), but the ingress vector is not captured.

- **Command & Control / Remote administration (Implied via SSH availability)**
  - **IOC:** `C837B3BA-0200-...` **`/sbin/init`** repeatedly clones **`/usr/sbin/sshd`** (dozens/~100).
  - Interpretation: Maintaining an always-on remote admin channel (SSH) or an sshd crash-loop/forced restart cycle.

- **Exploitation / Privilege use (Observed)**
  - **IOCs:** `6A21ED22-0400-...`, `2D492FDA-0300-...`, `670B4F0D-0400-...`, `BD125E13-0400-...` — **`/usr/bin/sudo`** spawned from **`/bin/bash`** on **`/dev/pts/2`**, executes **`/sbin/sysctl`** and writes **`/proc/sys/vm/dirty_ratio`**.
  - Interpretation: Successful privileged execution enabling kernel runtime configuration manipulation.

- **Installation / Persistence (Observed as anomaly)**
  - **IOC:** `C837B3BA-0200-...` **init → sshd respawn storm**.
  - Interpretation: Persistence/availability strategy centered on SSH service continuity.

- **Actions on Objectives (Not directly observed; enabling step likely)**
  - Kernel tuning of `vm.dirty_ratio` may be preparation for **high-volume disk writes** (staging archives, encryption, bulk copies), but no direct follow-on file/network artifacts are present in-scope.

---

### 3) IOC analysis table

| Node UUID | Label | Event | Phase / Reason | Related IOC | Key Evidence (why suspicious / malicious-leaning) |
|---|---|---|---|---|---|
| `C837B3BA-0200-...` | `/sbin/init` | Repeatedly cloned `/usr/sbin/sshd` (dozens/~100 spawns) | **Installation / Persistence**; also **C2 (SSH as remote control channel)** | `EE42EFD7-0300-...` `/usr/sbin/sshd` | **High-volume respawn** is atypical; suggests aggressive service supervision abuse, crash-looping due to tampering, or intentional restarts to keep/refresh SSH access. Analyst determination: **ANOMALY (0.74)**. |
| `BD125E13-0400-...` | `/usr/bin/sudo` | sudo executed sysctl and wrote to `/proc/sys/vm/dirty_ratio` | **Actions on Objectives** (leader) / Privileged config manipulation | `BC125E13-0400-...` `/bin/bash` | Privileged kernel tuning from interactive context; changing `vm.dirty_ratio` can enable heavy I/O operations and alter forensic/performance characteristics. Analyst determination: **ANOMALY (0.72)**. |
| `2D492FDA-0300-...` | `/usr/bin/sudo` | ran `/sbin/sysctl` and wrote `/proc/sys/vm/dirty_ratio` | **Privilege Escalation / Defense Evasion** (catalog) | `2C492FDA-0300-...` `/bin/bash` | Direct write to `/proc/sys/*` is high-risk and requires elevated rights; indicates deliberate kernel runtime configuration tampering. Analyst determination: **ANOMALY (0.73)**. |
| `6A21ED22-0400-...` | `/usr/bin/sudo` | spawned from `/bin/bash` (TTY `/dev/pts/2`) → executed `/sbin/sysctl` → wrote `/proc/sys/vm/dirty_ratio` | **Exploitation** (leader) / privilege boundary crossing | `0100D00F-AA00-...` `/sbin/sysctl` | Strong interactive-elevation pattern: **bash → sudo** with **PTY I/O**; then privileged kernel parameter modification. Analyst determination: **ANOMALY (0.71)**. |
| `670B4F0D-0400-...` | `/usr/bin/sudo` | sudo (from bash on pts/2) executed sysctl + wrote dirty_ratio | **Delivery (backtrack pivot)** (catalog narrative) | `660B4F0D-0400-...` `/bin/bash` | Not “delivery” itself, but confirms an **already-established session**; useful pivot to reconstruct initial access chain that created the interactive bash session. Analyst determination: **ANOMALY (0.72)**. |

**Contextual supporting artifacts (not primary malicious IOCs in this dataset):**
- `0100D00F-AA00-...` **`/sbin/sysctl`** and `03000000-4820-...` **`/proc/sys/vm/dirty_ratio`** appear **benign in isolation** (common admin tuning), but become suspicious when paired with repeated operator-driven sudo usage and the wider intrusion narrative.
- `0B000000-0500-...` **`/dev/pts/2`** is a benign PTY node, but it **anchors attribution** to interactive SSH sessions.

---

### 4) Campaign narrative (graph_13)

#### A. Remote access channel stability / persistence (sshd respawn anomaly)
- **What happened:** `/sbin/init` repeatedly created `sshd` instances at unusually high frequency.
- **Why it matters:** This pattern often indicates:
  - a **crash loop** (potentially induced by tampered sshd binary/config/PAM),
  - **forced restarts** to load new access controls (keys/config), or
  - **persistence** via ensuring the SSH service remains reachable.
- **Malicious verdict rationale:** `init → sshd` is normal once; **dozens/~100 clones** in-scope is the anomaly that elevates concern.

#### B. Privileged kernel tuning via sudo + sysctl (post-compromise administration)
- **What happened:** An interactive bash session (on `/dev/pts/2`) invoked `sudo` to execute `sysctl` and write to `/proc/sys/vm/dirty_ratio`.
- **Why it matters:** Changing `vm.dirty_ratio`:
  - requires **root privileges**, proving privileged access,
  - can **optimize disk write throughput** for bulk operations (staging/encryption/exfil prep), and
  - can alter operational characteristics that may complicate response/forensics (timing of writeback).
- **Malicious verdict rationale:** The action is **high-impact privileged configuration manipulation** occurring in an interactive session that appears post-compromise; repeated occurrences across multiple sudo nodes strengthen intentionality.

---

### 5) Mermaid diagram (key IOC relationships)

```mermaid
graph TD
  Attacker[Attacker<br>Unknown_Origin]:::actor
  InitProc[Init_Process<br>_sbin_init]:::proc
  SSHD[SSHD_Daemon<br>_usr_sbin_sshd]:::proc
  PTY2[Interactive_TTY<br>_dev_pts_2]:::artifact
  Bash[Bash_Shell<br>_bin_bash]:::proc
  Sudo[Sudo_PrivExec<br>_usr_bin_sudo]:::proc
  Sysctl[Sysctl_Tool<br>_sbin_sysctl]:::proc
  DirtyRatio[Kernel_Tunable<br>proc_vm_dirty_ratio]:::artifact
  SCP[SCP_FileCopy<br>_usr_bin_scp]:::proc
  RemoteSSH[Remote_SSH_Conn<br>128_55_12_118_22]:::net

  Attacker -->|Remote login (implied)| SSHD
  InitProc -->|Respawn storm clone| SSHD
  SSHD -->|Allocates PTY / session IO| PTY2
  SSHD -->|Spawns interactive shell| Bash
  Bash -->|Operator invokes| Sudo
  Sudo -->|Executes| Sysctl
  Sudo -->|Writes kernel setting| DirtyRatio
  Bash -->|May run file transfer| SCP
  SCP -->|Connects over SSH| RemoteSSH

  classDef actor fill:#fff,stroke:#333,stroke-width:1px;
  classDef proc fill:#e8f0fe,stroke:#1a73e8,stroke-width:1px;
  classDef artifact fill:#fef7e0,stroke:#f9ab00,stroke-width:1px;
  classDef net fill:#e6f4ea,stroke:#137333,stroke-width:1px;
```

Attack flow explanation: An implied SSH session provides interactive access (PTY-backed bash), the operator uses sudo to run sysctl and modify `vm.dirty_ratio`, while init’s anomalous sshd respawns suggest persistence/availability pressure on the SSH service.

---

### 6) Recommended next steps / containment guidance

**Immediate validation / triage (highest value):**
1. **Confirm SSH persistence vs benign crash-loop**
   - Inspect service manager configuration (systemd/upstart/sysvinit): `Restart=`/respawn rules, recent edits to ssh service units/scripts.
   - Validate **sshd binary integrity** (hash/package verification) and check for **LD_PRELOAD**, PAM tampering, or unusual sshd launch flags.
   - Review auth logs (`/var/log/auth.log`, `journalctl -u ssh*`) for **repeated restarts**, successful logins, and source IPs.

2. **Attribute the interactive session on `/dev/pts/2`**
   - Map **which user** owned the session, and correlate to sshd PID/session records (utmp/wtmp/lastlog).
   - Recover command history and sudo logs: `~/.bash_history`, `/var/log/auth.log` sudo entries, `sudo -l` usage if logged.

3. **Assess impact of kernel parameter change**
   - Determine the **value written** to `vm.dirty_ratio` and whether other sysctls were also modified (e.g., `dirty_background_ratio`, `vm.swappiness`).
   - Check persistence of changes: `/etc/sysctl.conf`, `/etc/sysctl.d/*.conf` modifications.

**Containment (if unauthorized activity is confirmed/suspected):**
- Temporarily **restrict SSH exposure** (firewall allowlisting, disable password auth, enforce MFA where possible).
- **Rotate SSH keys** and privileged credentials; audit `~/.ssh/authorized_keys` for all admin-capable accounts.
- Consider **isolating the host** (network quarantine) if sshd respawn storm correlates with unauthorized logins.

**Hunting pivots (to find objectives not shown in this dataset):**
- Search near the sysctl change window for execution of: `tar`, `zip`, `gzip`, `openssl`, `gpg`, `rsync`, `scp`, `sftp`, `dd`, `fio`.
- Look for large file write spikes, new archives in `/tmp`, `/var/tmp`, user homes, or unusual mount activity.

---

### Notes on non-malicious noise
- Several desktop and system utilities (Firefox, NetworkManager, dhclient, anacron, logrotate, unity services) were assessed **BENIGN** with supporting evidence (expected file/network/IPC patterns). These are likely unrelated background activity.
