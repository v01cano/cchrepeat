# Cyber Attack Analysis Report: Graph graph_12

## Executive Summary

A sophisticated multi-stage attack campaign targeted a Linux system through browser exploitation and credential harvesting. The attack progressed through reconnaissance, weaponization via malicious Firefox components, data exfiltration, and systematic cleanup operations.

**Key Attack Flow:**
- Initial reconnaissance via `/bin/uname` executed 1,076+ times from mail logs
- Weaponization through malicious Qt installer and Firefox binaries in non-standard locations
- Browser extension hijacking via Firefox native messaging hosts (`gtcache`, `pass_mgr`)
- Credential harvesting from password files and admin profiles
- Data exfiltration to external IPs 146.153.68.151 and 161.116.88.72
- Cleanup operations including profile deletion and log manipulation

## Attack Timeline & Kill Chain Phases

### Reconnaissance
- **IOCs:** `/bin/uname`, `/var/log/mail`
- **Evidence:** Systematic system information gathering via mail log processes

### Weaponization  
- **IOCs:** `/home/admin/qt-opensource-linux-x64-5.10.1.run`, `/home/admin/Downloads/firefox/firefox`
- **Evidence:** Suspicious installers and Firefox binaries delivered to non-standard locations

### Delivery & Exploitation
- **IOCs:** `/etc/firefox/native-messaging-hosts/gtcache`, `/tmp/memtrace.so`
- **Evidence:** Browser extension hijacking and memory analysis via malicious shared objects

### Installation & Persistence
- **IOCs:** Multiple Firefox native messaging host registrations
- **Evidence:** Persistent browser-based backdoor establishment

### Command & Control
- **IOCs:** `128.55.12.110:49721->146.153.68.151:80`, `128.55.12.110:45668->161.116.88.72:80`
- **Evidence:** Outbound HTTP connections to external IPs

### Actions on Objectives
- **IOCs:** `/home/admin/profile (deleted)`, `/var/log/xdev`, `/var/log/wdev`
- **Evidence:** Credential harvesting, data exfiltration, and cleanup operations

## Key IOC Analysis

| Node UUID | Label | Event | Phase/Reason | Related IOC | Key Evidence |
|-----------|-------|-------|--------------|-------------|--------------|
| B53501B6-... | /bin/dash | Executed malicious Firefox extension | Execution | gtcache | 34x process spawning, external C2 |
| 80370C6E-... | 128.55.12.110:49721->146.153.68.151:80 | C2 communication | Command & Control | gtcache | 33x SENDTO operations |
| 80370C6E-... | 128.55.12.110:45668->161.116.88.72:80 | Data exfiltration | Actions on Objectives | admin profile | Profile deletion after transmission |
| 0100D00F-... | /tmp/memtrace.so | Memory tracing library | Persistence | gtcache | Firefox native messaging host registration |
| 0100D00F-... | /var/log/xdev | Credential harvesting | Credential Access | admin profile | Accessed deleted profile data |
| C72B412E-... | /home/admin/Downloads/firefox/firefox | Malicious binary | Weaponization | LOCAL:0->NA:0 | Non-standard installation location |
| 4A2B712B-... | /home/admin/qt-opensource-linux-x64-5.10.1.run | Suspicious installer | Weaponization | /bin/bash | System reconnaissance and network comms |

## Attack Relationship Diagram

```mermaid
graph TD
    A[Attacker] -->|Delivers malware| B[MaliciousQtInstaller<br>/home/admin/qt-opensource...]
    A -->|Compromises browser| C[MaliciousFirefox<br>/home/admin/Downloads/firefox]
    B -->|Executes| D[ShellProcess<br>/bin/dash]
    C -->|Hijacks| E[FirefoxExtension<br>/etc/firefox/native-messaging-hosts/gtcache]
    D -->|Spawns| E
    E -->|Loads| F[MaliciousLibrary<br>/tmp/memtrace.so]
    E -->|Connects to| G[C2_Server1<br>146.153.68.151:80]
    E -->|Harvests credentials| H[AdminProfile<br>/home/admin/profile]
    H -->|Exfiltrates to| I[C2_Server2<br>161.116.88.72:80]
    H -->|Deletes evidence| J[DeletedProfile<br>/home/admin/profile deleted]
    E -->|Modifies logs| K[LogFiles<br>/var/log/xdev /var/log/wdev]

    classDef malicious fill:#f9c,stroke:#333,stroke-width:2px
    class B,C,E,F,J,K malicious
```

*Attack flow shows initial malware delivery leading to browser compromise, credential harvesting, data exfiltration, and evidence cleanup.*

## Recommended Next Steps

### Immediate Containment
1. **Network Isolation**: Block outbound connections to 146.153.68.151 and 161.116.88.72
2. **Browser Cleanup**: Remove all Firefox native messaging hosts and reset browser configurations
3. **User Account Review**: Investigate admin account compromise and rotate all credentials

### Forensic Investigation
1. **Memory Analysis**: Examine `/tmp/memtrace.so` and related memory artifacts
2. **Log Analysis**: Recover deleted profile data and analyze log manipulation
3. **Network Traffic**: Review all communications with identified C2 IPs

### Prevention Measures
1. **Application Whitelisting**: Restrict execution from user download directories
2. **Browser Security**: Implement extension vetting and native messaging host restrictions
3. **Monitoring**: Enhance detection for browser extension abuse patterns

### Follow-up Actions
- Investigate initial infection vector for Qt installer and Firefox binary delivery
- Conduct full credential audit and implement multi-factor authentication
- Deploy endpoint detection for similar browser-based persistence mechanisms