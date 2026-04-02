# Attack Campaign Analysis Report: Graph graph_13

## Executive Summary

A sophisticated attack campaign was executed against the target system, beginning with weaponized Firefox malware delivered to the user's Downloads directory. The attack progressed through reconnaissance, exploitation, privilege escalation, and attempted persistence establishment using living-off-the-land techniques.

**Key Attack Flow:**
- **Delivery**: Malicious Firefox binary placed in /home/admin/Downloads/
- **Reconnaissance**: System fingerprinting via /var/lib/dbus/machine-id
- **Exploitation**: Process cloning and network communication attempts
- **Privilege Escalation**: Sudo abuse to modify kernel parameters via sysctl
- **Persistence Attempt**: Logrotate abused to spawn dash shells

## Attack Timeline & Kill Chain Phases

### Reconnaissance Phase
- **IOC**: `943D25C0-...` - Firefox binary reading system identification file
- **Evidence**: Access to /var/lib/dbus/machine-id for system fingerprinting

### Weaponization Phase  
- **IOCs**: `1035ECB3-...`, `403539B4-...`, `943D25C0-...`
- **Evidence**: Suspicious Firefox binary in Downloads with network communication and cache manipulation

### Delivery Phase
- **IOC**: `C037A0BA-...`
- **Evidence**: Execution from non-standard Downloads directory

### Exploitation Phase
- **IOCs**: `1635ECB3-...`, `CD3CA6BD-...`, `AD3C9CBD-...`
- **Evidence**: Process cloning and logrotate shell spawning

### Privilege Escalation Phase
- **IOCs**: `FE72D1F6-...`, `2D492FDA-...`, `6A21ED22-...`, `BD125E13-...`
- **Evidence**: Sudo abuse for sysctl execution and kernel parameter modification

### Missing Phases Analysis
- **Installation**: No clear persistence mechanisms detected (cron, services)
- **Command & Control**: Network attempted but unconfirmed C2 establishment
- **Actions on Objectives**: No data exfiltration or destruction observed

## IOC Analysis Table

| Node UUID | Label | Event | Phase/Reason | Related IOC | Key Evidence |
|-----------|-------|-------|-------------|-------------|-------------|
| 943D25C0-... | /home/admin/Downloads/firefox/firefox | System fingerprinting | Reconnaissance | /var/lib/dbus/machine-id | Read machine-id for system identification |
| 1035ECB3-... | /home/admin/Downloads/firefox/firefox | Network communication | Weaponization | LOCAL:0->NA:0 | Suspicious binary in Downloads attempting network comms |
| 403539B4-... | /home/admin/Downloads/firefox/firefox | Cache manipulation | Weaponization | thumbnail.png.tmp | Writing temporary files to browser cache |
| C037A0BA-... | /home/admin/Downloads/firefox/firefox | Execution from Downloads | Delivery | LOCAL:0->NA:0 | Non-standard execution location |
| 1635ECB3-... | /home/admin/Downloads/firefox/firefox | Process cloning | Exploitation | firefox clones | Spawned multiple identical processes |
| CD3CA6BD-... | /usr/sbin/logrotate | Shell spawning | Exploitation | /bin/dash | Logrotate spawning dash shell |
| AD3C9CBD-... | /usr/sbin/logrotate | Multiple shell spawns | Exploitation | /bin/dash | Suspicious execution chain |
| FE72D1F6-... | /usr/bin/sudo | Kernel modification | Privilege Escalation | /bin/bash | Sysctl execution with sudo |
| 2D492FDA-... | /usr/bin/sudo | System manipulation | Privilege Escalation | /bin/bash | Kernel parameter modification |
| 6A21ED22-... | /usr/bin/sudo | Privileged execution | Privilege Escalation | /bin/bash | Elevated sysctl execution |
| BD125E13-... | /usr/bin/sudo | System file access | Privilege Escalation | /bin/bash | Access to sensitive files during sudo |

## Attack Flow Diagram

```mermaid
graph TD
    classDef malicious fill:#f9c,stroke:#333,stroke-width:2px
    classDef network fill:#ccf,stroke:#333,stroke-width:2px
    classDef system fill:#cfc,stroke:#333,stroke-width:2px
    
    A[Attacker] -->|Deliver malware| B[MaliciousFirefox<br>/home/admin/Downloads/firefox]
    B -->|Reconnaissance| C[SystemID<br>/var/lib/dbus/machine-id]
    B -->|Network comms| D[LocalNetwork<br>LOCAL:0->NA:0]
    B -->|Process cloning| E[FirefoxClones<br>Multiple instances]
    E -->|Privilege escalation| F[SudoProcess<br>/usr/bin/sudo]
    F -->|Kernel modification| G[KernelParam<br>/proc/sys/vm/dirty_ratio]
    F -->|Shell spawning| H[BashShell<br>/bin/bash]
    F -->|System control| I[SysctlTool<br>/sbin/sysctl]
    J[Logrotate<br>/usr/sbin/logrotate] -->|Abuse for persistence| K[DashShell<br>/bin/dash]
    
    class B,E,F,J malicious
    class D network
    class C,G,H,I,K system
```

*Attack flow shows malware delivery, reconnaissance, privilege escalation through sudo abuse, and persistence attempts via logrotate manipulation.*

## Recommended Next Steps

### Immediate Containment
1. **Quarantine malicious Firefox binary** at /home/admin/Downloads/firefox/
2. **Review sudo logs** for unauthorized sysctl executions
3. **Inspect logrotate configurations** for shell spawning anomalies

### Investigation Priorities
1. **Analyze LOCAL:0->NA:0 network traffic** to confirm C2 communication
2. **Examine /proc/sys/vm/dirty_ratio modifications** for system impact
3. **Review all dash shell executions** spawned by logrotate

### System Hardening
1. **Implement application whitelisting** to prevent Downloads execution
2. **Enforce sudo command restrictions** for sysctl and system utilities
3. **Monitor logrotate executions** for abnormal child processes

### Evidence Collection
1. **Preserve Firefox browser cache** for forensic analysis
2. **Collect system logs** around sudo and logrotate events
3. **Document kernel parameter changes** for impact assessment