# Security Incident Report: Graph 10 Attack Analysis

## Executive Summary

A sophisticated multi-stage attack compromised the target system through a malicious Firefox download, establishing persistent command and control channels and exfiltrating sensitive data. The attack progressed through reconnaissance, weaponization, delivery, exploitation, privilege escalation, command and control, lateral movement, and data exfiltration phases before employing defense evasion techniques.

**Key Attack Flow:**
- Initial compromise via malicious Firefox binary downloaded to user directory
- Deployment of weaponized executables ("clean", "crashreporter") establishing C2 to 161.116.88.72
- Privilege escalation through sudo/udev manipulation and kernel parameter modification
- Systematic exfiltration of /etc/passwd and admin profile data
- Anti-forensic cleanup through file deletion and process manipulation

## Attack Timeline & Kill Chain Phases

### Reconnaissance
- **IOCs:** `/usr/bin/unity-2d-panel`, `/home/admin/Downloads/firefox/firefox`
- **Activities:** Network reconnaissance from system binaries, reading /etc/passwd and /etc/group

### Weaponization  
- **IOCs:** `/usr/bin/python2.7`, `/home/admin/clean (deleted)`, `/home/admin/Downloads/firefox/crashreporter`
- **Activities:** Malicious executable deployment, Python script cloning, process spawning

### Delivery
- **IOCs:** `/home/admin/Downloads/firefox/crashreporter`, `/home/admin/Downloads/firefox/firefox`
- **Activities:** Execution from untrusted Downloads location, malicious binary delivery

### Exploitation
- **IOCs:** `/home/admin/Downloads/firefox/crashreporter`
- **Activities:** Network connection establishment, D-Bus launcher execution

### Privilege Escalation
- **IOCs:** `/usr/bin/sudo`, `/sbin/upstart-udev-bridge`
- **Activities:** Kernel memory modification, LOCAL socket exploitation, bash shell spawning

### Command & Control
- **IOCs:** `/home/admin/clean`, `128.55.12.110:45226->161.116.88.72:80`, `NETLINK:16849->NETLINK:0`
- **Activities:** Persistent C2 channels, bidirectional communication, covert Netlink sockets

### Actions on Objectives
- **IOCs:** `/home/admin/clean (deleted)`, `/home/admin/profile (deleted)`
- **Activities:** /etc/passwd exfiltration, admin profile data theft, sensitive directory access

### Defense Evasion
- **IOCs:** `/home/admin/clean (deleted)`, `/home/admin/profile (deleted)`
- **Activities:** File deletion post-execution, evidence cleanup, anti-forensic measures

## IOC Analysis Table

| Node UUID | Label | Event | Phase/Reason | Related IOC | Key Evidence |
|-----------|-------|-------|--------------|-------------|--------------|
| 5818FF2A-... | /home/admin/Downloads/firefox/firefox | Read /etc/passwd and /etc/group files | Reconnaissance | 4E18B22A-... | Suspicious download activity, system file access |
| 00061000-... | /usr/bin/python2.7 | Spawned 10 identical clones | Weaponization | D310331C-... | Automated malicious script deployment |
| 6818A92B-... | /home/admin/clean | Established C2 to 161.116.88.72 | Command & Control | 80370C6E-... | HTTP communication while spawning deleted clones |
| 0758775E-... | /usr/bin/sudo | Modified kernel parameters, spawned bash | Privilege Escalation | 0658775E-... | System parameter tampering, elevated shell access |
| 6D18C82B-... | /home/admin/clean (deleted) | Exfiltrated /etc/passwd then deleted | Actions on Objectives | 80370C6E-... | Data theft followed by anti-forensics |
| 1A20AE30-... | /home/admin/profile (deleted) | Exfiltrated to 161.116.88.72 over HTTP | Exfiltration | 80370C6E-64B2-... | Profile data transmission to external IP |
| 7E18A32C-... | /home/admin/clean (deleted) | Deleted after establishing outbound connection | Defense Evasion | 6818A92B-... | Evidence cleanup post-C2 establishment |
| 3B010E00-... | /sbin/upstart-udev-bridge | Exploited via LOCAL socket | Privilege Escalation | FEFEFEFE-... | Udev subsystem exploitation |
| 0A00063C-... | NETLINK:16849->NETLINK:0 | Covert C2 channel | Command & Control | D141214E-... | Kernel-level communication from bash |

## Attack Relationship Diagram

```mermaid
graph TD
    classDef malicious fill:#f9c,stroke:#333,stroke-width:2px
    classDef network fill:#ccf,stroke:#333,stroke-width:2px
    classDef system fill:#cfc,stroke:#333,stroke-width:2px
    
    Attacker[Attacker] -->|Delivers malware| MaliciousFirefox[MaliciousFirefox<br>/home/admin/Downloads/firefox]
    MaliciousFirefox -->|Spawns| CrashReporter[CrashReporter<br>/home/admin/Downloads/firefox/crashreporter]
    MaliciousFirefox -->|Downloads| CleanBinary[CleanBinary<br>/home/admin/clean]
    CrashReporter -->|Performs reconnaissance| SystemFiles[SystemFiles<br>/etc/passwd /etc/group]
    CleanBinary -->|Establishes C2| C2Server[C2_Server<br>161.116.88.72:80]
    CleanBinary -->|Spawns clones| CleanClones[CleanClones<br>/home/admin/clean deleted]
    CleanBinary -->|Escalates privileges| SudoProcess[SudoProcess<br>/usr/bin/sudo]
    SudoProcess -->|Modifies system| KernelParams[KernelParams<br>/proc/sys/vm/dirty_ratio]
    SudoProcess -->|Spawns shell| BashShell[BashShell<br>/bin/bash]
    BashShell -->|Establishes covert channel| NetlinkC2[NetlinkC2<br>NETLINK:16849]
    CleanClones -->|Exfiltrates data| C2Server
    CleanClones -->|Accesses sensitive data| AdminProfile[AdminProfile<br>/home/admin/profile]
    AdminProfile -->|Exfiltrated then deleted| C2Server
    
    class MaliciousFirefox,CrashReporter,CleanBinary,CleanClones,NetlinkC2 malicious
    class C2Server network
    class SystemFiles,SudoProcess,BashShell,KernelParams,AdminProfile system
```

*Attack flow shows initial malware delivery through compromised Firefox leading to C2 establishment, privilege escalation, and systematic data exfiltration to external infrastructure.*

## Recommended Next Steps

### Immediate Containment
1. **Network Isolation**: Block outbound traffic to 161.116.88.72 and monitor for additional C2 IPs
2. **Process Termination**: Kill all instances of suspicious processes (clean, crashreporter from Downloads)
3. **User Account Review**: Reset admin credentials and audit privilege usage

### Forensic Investigation
1. **Memory Analysis**: Capture and analyze running processes for additional malware
2. **File System Analysis**: Search for hidden persistence mechanisms and backup artifacts
3. **Log Analysis**: Review system logs for additional IOC patterns and timeline reconstruction

### System Remediation
1. **Malware Removal**: Quarantine and analyze malicious binaries from Downloads directory
2. **System Hardening**: Review sudo configurations and udev security settings
3. **Monitoring Enhancement**: Implement enhanced EDR monitoring for Netlink socket activity

### Threat Intelligence
1. **IOC Enrichment**: Submit external IP 161.116.88.72 to threat intelligence platforms
2. **TTP Analysis**: Document attacker techniques for future detection rule development
3. **Campaign Correlation**: Check for indicators linking to known threat actor campaigns

### Prevention Measures
1. **Application Control**: Restrict execution from user download directories
2. **Network Segmentation**: Implement stricter egress filtering for administrative systems
3. **User Training**: Educate users on identifying suspicious download behavior