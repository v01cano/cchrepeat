# Attack Investigation Report: Graph graph_12

## Executive Summary

This investigation reveals a sophisticated, multi-stage attack targeting a Linux system. The campaign involved the initial delivery of a weaponized Qt installer, which established persistence through malicious Firefox native messaging hosts, leading to credential harvesting, data exfiltration, lateral movement, and subsequent evidence cleanup. The attack successfully established command and control (C2) channels to external infrastructure and demonstrated advanced defense evasion techniques.

Key findings:
*   **Initial Access & Weaponization:** A malicious Qt installer (`qt-opensource-linux-x64-5.10.1.run`) was delivered, likely via social engineering or a compromised SSH/rsync session.
*   **Persistence & Execution:** The attacker established persistence by creating malicious configuration files (`gtcache`, `pass_mgr`) in the Firefox native messaging hosts directory (`/etc/firefox/native-messaging-hosts/`). These were used to spawn shells (`/bin/dash`) and execute commands.
*   **Credential Access & Exfiltration:** The attack targeted system files (`/etc/passwd`) and browser-stored credentials (`passwordfile.dat`). Stolen data, including cloned user profiles, was exfiltrated via HTTP to external IPs `146.153.68.151` and `161.116.88.72`.
*   **Lateral Movement:** Local SSH tunnels (`127.0.0.1:43165->127.0.0.1:22`) were established, indicating attempts to move within the environment.
*   **Defense Evasion:** The attacker systematically deleted the admin user profile and accessed system logs (`/var/log`) post-exfiltration to cover their tracks.

## Attack Timeline & Kill-Chain Mapping

| Phase | Key Activity | Related IOCs (Examples) |
| :--- | :--- | :--- |
| **Weaponization** | Malicious Qt installer delivered to `/home/admin/`. | `/home/admin/qt-opensource-linux-x64-5.10.1.run`, `/usr/bin/rsync` |
| **Delivery/Installation** | Installer executed, spawning processes and writing malicious Firefox components. | `/bin/bash`, `/home/admin/Qt5.10.1/.../qmake` |
| **Persistence** | Malicious native messaging hosts (`gtcache`, `pass_mgr`) created in Firefox config. | `/etc/firefox/native-messaging-hosts/gtcache` |
| **Execution** | Malicious hosts spawn shells (`/bin/dash`) and load shared libraries (`/tmp/memtrace.so`). | `/bin/dash`, `/tmp/memtrace.so` |
| **Command & Control** | Outbound HTTP connections established to external C2 servers. | `128.55.12.110:49721->146.153.68.151:80` |
| **Credential Access** | System and browser password files accessed. | `/etc/passwd`, `/etc/firefox/native-messaging-hosts/passwordfile.dat` |
| **Exfiltration** | Cloned admin profile data sent to external IP. | `128.55.12.110:45668->161.116.88.72:80`, `/home/admin/profile (deleted)` |
| **Lateral Movement** | Local SSH tunnels created. | `127.0.0.1:43165->127.0.0.1:22` |
| **Defense Evasion** | Admin profile deleted; system logs accessed. | `/home/admin/profile (deleted)`, `/var/log` |

## Detailed IOC Analysis

| Node UUID (Truncated) | Label | Event Summary | Phase/Reason | Related IOC | Key Evidence (Analyst/Investigator Determination) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `472B712B-...` | `/home/admin/qt-opensource...run` | Malicious Qt installer deployed. | Weaponization | `/bin/bash` | **ANOMALY:** File in user home dir, cloned by bash, no benign baseline. |
| `C8294E28-...` | `/usr/bin/rsync` | Wrote suspicious Qt installer file. | Weaponization | `.qt-opensource...XhFAC2` | **ANOMALY:** Rsync (spawned by sshd) wrote disguised file to home dir. |
| `B53501B6-...` | `/bin/dash` | Spawned 34 gtcache instances, connected to C2. | Execution | `128.55.12.110:49721->146.153.68.151:80` | **ANOMALY:** Shell with network C2, massive cloning of malicious Firefox host. |
| `C2357BB6-...` | `/etc/firefox/native-messaging-hosts/gtcache` | Executed reconnaissance, read /etc/passwd, established C2. | Persistence/Weaponization | `146.153.68.151:80` | **ANOMALY:** Config file behaving as process, sensitive file access, external comms. |
| `80370C6E-...` | `128.55.12.110:49721->146.153.68.151:80` | C2 channel from `/bin/dash` and `gtcache`. | Command & Control | `/bin/dash` | **ANOMALY:** External HTTP comms from malicious processes. |
| `B33501B6-...` | `/home/admin/Downloads/firefox/firefox` | Wrote to gtcache, spawned pass_mgr, accessed passwordfile.dat. | Exfiltration/Weaponization | `141.43.176.203:80` | **ANOMALY:** Firefox in Downloads dir writing to native messaging hosts, credential access. |
| `7135AAB4-...` | `/home/admin/profile (deleted)` | Cloned and exfiltrated to external IP. | Exfiltration | `161.116.88.72:80` | **ANOMALY:** Deleted profile file initiating network connections. |
| `7F000001-...` | `127.0.0.1:43165->127.0.0.1:22` | Local SSH connection attempt. | Lateral Movement | `/etc/firefox/.../gtcache` | **ANOMALY:** Localhost SSH tunnel linked to malicious Firefox component. |
| `EC3598B7-...` | `/home/admin/profile (deleted)` | Deleted after establishing outbound connection. | Defense Evasion | `161.116.88.72:80` | **ANOMALY:** Profile deletion post-exfiltration to cover tracks. |
| `0100D00F-...` | `/tmp/memtrace.so` | Malicious shared library loaded by gtcache. | Persistence/Weaponization | `/etc/firefox/.../gtcache` | **ANOMALY:** Shared object in /tmp written by malicious config. |

## Attack Flow Visualization

The following diagram illustrates the key relationships and flow of the attack campaign.

```mermaid
graph TD
    classDef malicious fill:#f9c7c8,stroke:#b85450
    classDef network fill:#d5e8d4,stroke:#82b366
    classDef tool fill:#fff2cc,stroke:#d6b656
    classDef action fill:none,stroke:none

    Attacker["Attacker"]
    Weaponized_Installer["Weaponized Qt Installer<br>/home/admin/qt-opensource...run"]
    Bash_Shell["Bash Shell<br>/bin/bash"]
    Malicious_Firefox["Malicious Firefox Binary<br>/home/admin/Downloads/firefox/firefox"]
    NMH_Gtcache["Malicious Native Messaging Host<br>/etc/firefox/.../gtcache"]
    NMH_Passmgr["Malicious Password Manager<br>/etc/firefox/.../pass_mgr"]
    Dash_Shell["Weaponized Shell<br>/bin/dash"]
    C2_Server1["C2 Server 1<br>146.153.68.151:80"]
    C2_Server2["C2 / Exfil Server 2<br>161.116.88.72:80"]
    Credential_Store["Credential Store<br>/etc/passwd, passwordfile.dat"]
    User_Profile["User Profile<br>/home/admin/profile (deleted)"]
    Lateral_SSH["Lateral Movement<br>127.0.0.1:43165->127.0.0.1:22"]
    Shared_Lib["Malicious Shared Library<br>/tmp/memtrace.so"]

    Attacker -->|"Delivers via<br>rsync/SSH"| Weaponized_Installer
    Weaponized_Installer -->|"Executes"| Bash_Shell
    Bash_Shell -->|"Spawns / Writes"| Malicious_Firefox
    Malicious_Firefox -->|"Creates"| NMH_Gtcache
    Malicious_Firefox -->|"Creates & Executes"| NMH_Passmgr
    NMH_Gtcache -->|"Spawns"| Dash_Shell
    NMH_Gtcache -->|"Loads"| Shared_Lib
    Dash_Shell -->|"Connects to"| C2_Server1
    NMH_Gtcache -->|"Connects to"| C2_Server1
    NMH_Passmgr -->|"Accesses"| Credential_Store
    Dash_Shell -->|"Clones & Exfiltrates"| User_Profile
    User_Profile -->|"Sends data to"| C2_Server2
    NMH_Gtcache -->|"Attempts"| Lateral_SSH

    class Attacker,Weaponized_Installer,Malicious_Firefox,NMH_Gtcache,NMH_Passmgr,Dash_Shell,User_Profile,Shared_Lib malicious
    class C2_Server1,C2_Server2,Lateral_SSH network
    class Bash_Shell tool
    class Credential_Store action
```
*Attack Flow Explanation:* The attacker delivered a weaponized Qt installer, which led to the deployment of malicious Firefox components that established persistence, harvested credentials, exfiltrated data to external C2 servers, and attempted lateral movement via SSH tunneling.

## Recommended Next Steps & Containment

1.  **Immediate Isolation:** Network-isolate the affected host (`128.55.12.110`) to prevent further C2 communication and lateral movement. Block outbound traffic to the identified malicious IPs (`146.153.68.151`, `161.116.88.72`, `141.43.176.203`).
2.  **Forensic Acquisition:** Capture memory and disk images of the compromised host for detailed analysis. Focus on the `/home/admin/` directory, `/etc/firefox/native-messaging-hosts/`, and `/tmp`.
3.  **IOC Eradication:**
    *   Remove all malicious files identified: `qt-opensource-linux-x64-5.10.1.run`, `gtcache`, `pass_mgr`, `passwordfile.dat`, `/tmp/memtrace.so`.
    *   Audit and clean the Firefox native messaging hosts directory.
    *   Terminate all related processes (PIDs associated with `gtcache`, `pass_mgr`, and suspicious `dash` instances).
4.  **Credential Rotation:** Force password resets for all user accounts on the compromised host, especially the `admin` user. Investigate any potential reuse of these credentials on other systems.
5.  **Log Review & Timeline:** Correlate system, SSH (`/var/log/auth.log`), and web proxy logs around the event timestamps to identify the initial access vector and scope of data exfiltrated.
6.  **Network Investigation:** Review firewall and IDS/IPS logs for other connections to/from the identified malicious IPs across the enterprise to find other potentially compromised systems.
7.  **User Awareness:** If the initial vector was a user-downloaded file, reinforce security awareness training regarding downloading and executing software from untrusted sources.
