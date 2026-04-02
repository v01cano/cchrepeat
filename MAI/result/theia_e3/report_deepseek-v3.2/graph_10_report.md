# Security Incident Report: Graph graph_10

**Date:** Analysis Complete
**Target Scope:** Graph graph_10
**Report ID:** GRAPH_10_ANALYSIS
**Reporter:** Security Analyst System

## Executive Summary

A multi-stage intrusion was detected on the host `128.55.12.110`. The attack chain began with the exploitation of a system service (`upstart-udev-bridge`), leading to the deployment of weaponized executables masquerading as legitimate software (Firefox, Python, and a tool named "clean"). The primary objectives were credential harvesting, data exfiltration, and establishing persistent command-and-control (C2) channels. The adversary demonstrated sophisticated anti-forensic techniques, including self-deletion of executables and process hollowing, to evade detection.

**Key Attack Flow:**

1. **Initial Access & Privilege Escalation:** Anomalous local socket communication with `/sbin/upstart-udev-bridge` and `/usr/lib/rtkit/rtkit-daemon` suggested exploitation or hijacking of privileged system services.
2. **Weaponization & Delivery:** Malicious binaries were placed in non-standard user directories (`/home/admin/Downloads/firefox/`, `/home/admin/`). These included a trojanized Firefox browser, a malicious crash reporter, and a Python interpreter used for reconnaissance and C2 via SaltStack modules.
3. **Execution & Persistence:** The malicious binaries (`clean`, `profile`, `firefox`) executed, cloned themselves, and accessed sensitive system files (`/etc/passwd`, `/root/Documents`).
4. **Command & Control & Exfiltration:** Established outbound HTTP connections to external IPs `161.116.88.72:80` and `146.153.68.151:80`, indicating active C2 communication and data exfiltration.
5. **Defense Evasion:** Executables deleted themselves post-execution (`(deleted)` suffix) to remove forensic artifacts.

## Timeline & Kill Chain Phases

| Phase                          | Key Activity & Representative IOCs                                                       | Description                                                                                                                    |
| :----------------------------- | :--------------------------------------------------------------------------------------- | :----------------------------------------------------------------------------------------------------------------------------- |
| **Initial Access**       | `/sbin/upstart-udev-bridge`                                                            | Anomalous local socket communication, potentially exploited for initial foothold.                                              |
| **Privilege Escalation** | `/usr/bin/sudo`, `/usr/lib/rtkit/rtkit-daemon`                                       | Sudo abused to modify kernel parameters (`/proc/sys/vm/dirty_ratio`); RTKit daemon performed suspicious process enumeration. |
| **Weaponization**        | `/home/admin/Downloads/firefox/firefox`, `/home/admin/clean`, `/usr/bin/python2.7` | Malware deployed to user directories, disguised as legitimate applications (browser, cleanup tool, interpreter).               |
| **Execution**            | `/home/admin/Downloads/firefox/crashreporter`, `/home/admin/profile`                 | Malicious binaries executed, cloned themselves, and performed reconnaissance.                                                  |
| **Persistence**          | Multiple `EVENT_CLONE` operations                                                      | Processes forked to maintain presence and evade termination.                                                                   |
| **Reconnaissance**       | Access to `/etc/passwd`, `/sys/devices/system/cpu/online`                            | Harvesting system and user information for lateral movement and privilege escalation.                                          |
| **Command & Control**    | `128.55.12.110:45226->161.116.88.72:80`                                                | Established outbound HTTP connections to external C2 servers.                                                                  |
| **Exfiltration**         | `EVENT_SENDTO` to external IPs                                                         | Transmitted harvested data (credentials, system info) to attacker infrastructure.                                              |
| **Defense Evasion**      | `(deleted)` labels on processes                                                        | Self-deletion of executables to hinder forensic analysis.                                                                      |

## IOC Analysis

| Node UUID (Truncated) | Label                                      | Event                                            | Phase/Reason                 | Related IOC                                                        | Key Evidence                                                                                |
| :-------------------- | :----------------------------------------- | :----------------------------------------------- | :--------------------------- | :----------------------------------------------------------------- | :------------------------------------------------------------------------------------------ |
| `3B010E00-...`      | `/sbin/upstart-udev-bridge`              | EVENT_RECVMSG from LOCAL:0->NA:0                 | Initial Access               | `FEFFFFFF-...` (LOCAL:0->NA:0)                                   | Asymmetric comms; missing expected SENDMSG; potential service exploitation.                 |
| `22071100-...`      | `/usr/lib/rtkit/rtkit-daemon`            | EVENT_OPEN/READ on `/proc/*/stat`              | Privilege Escalation         | `03000000-...` (`/proc/4907/cmdline`)                          | Severely restricted file scope vs. normal daemon; potential process hijacking.              |
| `00061000-...`      | `/usr/bin/python2.7`                     | Spawned 10 identical child processes             | Weaponization                | `D310331C-...` (`/usr/bin/python2.7`)                          | Excessive cloning (250% over baseline) without productive work; potential fork bomb.        |
| `B8316346-...`      | `/usr/bin/python2.7`                     | Accessed SaltStack module directories            | Weaponization / C2           | `0100D00F-...` (`/var/cache/salt/...`)                         | Interacting with config management for potential lateral movement/C2.                       |
| `A113041F-...`      | `/home/admin/Downloads/firefox/firefox`  | Spawned crashreporter, wrote to crash files      | Exploitation                 | `A213041F-...` (`/home/admin/Downloads/firefox/crashreporter`) | Binary in non-standard location; manipulating crash reporting system.                       |
| `5818FF2A-...`      | `/home/admin/Downloads/firefox/firefox`  | Read `/etc/passwd`, connected to external IP   | Weaponization / Exfiltration | `80370C6E-...` (`128.55.12.110:44354->146.153.68.151:80`)      | Credential harvesting paired with outbound C2 connection.                                   |
| `6818A92B-...`      | `/home/admin/clean`                      | Cloned itself 17 times, connected to external IP | Command & Control            | `80370C6E-...` (`128.55.12.110:45226->161.116.88.72:80`)       | Mass self-cloning with deletion markers; bidirectional HTTP communication to suspicious IP. |
| `FB1F9E30-...`      | `/home/admin/profile`                    | Cloned itself 5 times, connected to external IP  | Weaponization                | `80370C6E-...` (`128.55.12.110:45668->161.116.88.72:80`)       | Self-execution of profile file; massive cloning; external network comms.                    |
| `6D18C82B-...`      | `/home/admin/clean (deleted)`            | Read `/etc/passwd`, sent data to external IP   | Exfiltration                 | `80370C6E-...` (`128.55.12.110:45226->161.116.88.72:80`)       | Deleted process reading sensitive files and initiating outbound traffic.                    |
| `80370C6E-...`      | `128.55.12.110:45226->161.116.88.72:80`  | Bidirectional network flow                       | Exfiltration / C2            | `6818A92B-...` (`/home/admin/clean`)                           | Sustained data transfer to external IP; associated with deleted malicious process.          |
| `80370C6E-...`      | `128.55.12.110:45668->161.116.88.72:80`  | Bidirectional network flow                       | Exfiltration / C2            | `FB1F9E30-...` (`/home/admin/profile`)                         | HTTP connection linked to weaponized profile file and data exfiltration.                    |
| `80370C6E-...`      | `128.55.12.110:44354->146.153.68.151:80` | Bidirectional network flow                       | Command & Control            | `4E18B22A-...` (`/home/admin/Downloads/firefox/firefox`)       | Outbound connection from malicious Firefox binary to external server.                       |
| `0100D00F-...`      | `/etc/passwd`                            | Accessed by multiple malicious processes         | Reconnaissance               | `6D18C82B-...` (`/home/admin/clean (deleted)`)                 | Targeted by several IOCs for credential harvesting.                                         |
| `0100D00F-...`      | `/var/log/xdev`                          | Created and written to by deleted profile        | Weaponization                | `26200C31-...` (`/home/admin/profile (deleted)`)               | Suspicious log file in system directory; potential persistence or data logging.             |

## Attack Relationship Diagram

The following diagram illustrates the key relationships and flow of the attack based on the analyzed IOCs.

```mermaid
graph TD
    classDef malicious fill:#f9c2c2,stroke:#333,stroke-width:2px
    classDef network fill:#c2d4f9,stroke:#333,stroke-width:2px
    classDef system fill:#c2f9d4,stroke:#333,stroke-width:2px

    Attacker -->|Exploits| Service_Upstart["Attacker"]
    Service_Upstart -->|Exploits| Service_Upstart2["/sbin/upstart-udev-bridge"]
    Service_Upstart2 -->|Triggers| Service_RTKit["/usr/lib/rtkit/rtkit-daemon"]
    Service_RTKit -->|Performs Recon| File_ProcStat["/proc/*/stat"]

    Service_Upstart2 -->|Deploys| Malware_Clean["/home/admin/clean"]
    Malware_Clean -->|Clones & Deletes| Malware_Clean_Del["/home/admin/clean (deleted)"]
    Malware_Clean -->|Connects to| C2_Server1["161.116.88.72:80"]
    Malware_Clean_Del -->|Reads| File_EtcPasswd["/etc/passwd"]
    Malware_Clean_Del -->|Sends data to| C2_Server1

    Service_Upstart2 -->|Deploys| Malware_Profile["/home/admin/profile"]
    Malware_Profile -->|Executes & Clones| Malware_Profile_Del["/home/admin/profile (deleted)"]
    Malware_Profile -->|Connects to| C2_Server1
    Malware_Profile_Del -->|Creates| File_XdevLog["/var/log/xdev"]

    Service_Upstart2 -->|Deploys| Malware_Firefox["/home/admin/Downloads/firefox"]
    Malware_Firefox -->|Spawns| Malware_CrashRep["/home/admin/Downloads/firefox/crashreporter"]
    Malware_Firefox -->|Connects to| C2_Server2["146.153.68.151:80"]
    Malware_Firefox -->|Writes to| File_CrashReport["Firefox Crash Report Files"]

    Service_Upstart2 -->|Abuses| Process_Sudo["/usr/bin/sudo"]
    Process_Sudo -->|Executes| Util_Sysctl["/sbin/sysctl"]
    Util_Sysctl -->|Modifies| File_DirtyRatio["/proc/sys/vm/dirty_ratio"]

    class Attacker malicious
    class Service_Upstart2,Service_RTKit,Process_Sudo,Util_Sysctl system
    class Malware_Clean,Malware_Clean_Del,Malware_Profile,Malware_Profile_Del,Malware_Firefox,Malware_CrashRep malicious
    class C2_Server1,C2_Server2 network
    class File_EtcPasswd,File_ProcStat,File_XdevLog,File_DirtyRatio,File_CrashReport system
```

*Attack Flow: An attacker exploited system services to deploy multiple malicious payloads, which then performed reconnaissance, established command-and-control channels, and exfiltrated data to external servers while attempting to evade detection.*

## Recommended Next Steps & Containment Guidance

1. **Immediate Isolation:** Quarantine the affected host (`128.55.12.110`) from the network to prevent further lateral movement and C2 communication.
2. **Forensic Imaging & Memory Capture:** Preserve volatile memory and disk images for deep forensic analysis before any remediation actions.
3. **Credential Reset:** Reset passwords for all user accounts, especially `admin`, and any service accounts. Investigate for signs of lateral movement to other systems.
4. **Threat Hunting:** Search for the identified IOCs (files, paths, network connections to `161.116.88.72`, `146.153.68.151`) across the entire environment.
5. **Endpoint Review:** Examine the host for persistence mechanisms (cron jobs, systemd services, init scripts) that may have been established by the malicious `clean` or `profile` files.
6. **SaltStack Audit:** Review the SaltStack master and minion configurations for unauthorized modules or backdoors, given the Python process interactions.
7. **External IP Blocking:** Block outbound traffic to `161.116.88.72` and `146.153.68.151` at the network perimeter and add these IPs to threat intelligence feeds.
8. **User Awareness:** Investigate how the malicious Firefox binary was downloaded and executed, and provide targeted user training.

---

*Report generated by automated security analysis. Findings should be reviewed and validated by a human security analyst.*
