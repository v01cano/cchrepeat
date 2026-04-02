# Final Attack Summary

## IOC Catalog

| Graph | Node UUID | Label | Attack Story | Suggested Defense |
| --- | --- | --- | --- | --- |
| graph_13 | 33F3A3FF-3F23-11E8-A5CB-3FA3753A265A | None tr | Subject used /usr/bin/tr utility to rapidly process multiple system files, indicating automated reconnaissance of file contents | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_13 | 4FB0BFEA-3F1C-11E8-A5CB-3FA3753A265A | None pEja72mA | Subject pEja72mA executed a suspicious binary from /tmp while performing network communication and file injection activities | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_12 | 47E61FFC-3E80-11E8-A5CB-3FA3753A265A | None test | Subject conducted extensive network scanning and enumeration across multiple internal systems and services | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_12 | 219DE547-3E7E-11E8-A5CB-3FA3753A265A | None XIM | Subject 'None XIM' executed /tmp/XIM and established outbound network communication to external IP 53.158.101.118:80 | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 17C4C0C3-3E7D-11E8-A5CB-3FA3753A265A | None minions | Subject executed malicious script /tmp/minions after closing multiple file handles, indicating lateral movement or persistence mechanism activation | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_13 | 9B503B58-3F1C-11E8-A5CB-3FA3753A265A | None whoami | Execution of whoami command to identify current user context during initial compromise | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_11 | 4AC4EED9-3D35-11E8-B8CE-15D78AC88FB6 | None ipfw | Subject executed command to disable ipfw firewall via file modification | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_6 | FD151564-394C-11E8-BF66-D9AA8AFF4A69 | None xz | Subject 'None xz' created and wrote malicious payload to temporary file '/tmp/periodic.HC2Z3771oA' for staging | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_13 | 1AD8FABC-3DC3-11E8-A5CB-3FA3753A265A | None login | Unauthenticated login session execution with suspicious file activity and audit control access | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_6 | 58959643-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Subject executed the 'links' text-based browser and performed extensive file manipulation activities including 23 file open/close sequences, 4 read operations, and 2 write operations on unnamed temporary files | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_12 | CE45E423-3E05-11E8-A5CB-3FA3753A265A | None mail.local | Mail service process established localhost network connection to privileged port 512, indicating potential backdoor communication or service exploitation | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_13 | 60F2A01F-3ECC-11E8-A5CB-3FA3753A265A | None mail.local | mail.local process executed with root privileges, manipulated mail spool files and established local network communication | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | 2C8550E7-3E80-11E8-A5CB-3FA3753A265A | None pwait | Malicious process 'pwait' executed after multiple file manipulation operations, indicating potential payload deployment and execution | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_13 | 800D270A-3F3A-11E8-A5CB-3FA3753A265A | None ipop3d | ipop3d process established network communication and performed suspicious file operations consistent with C2 activity | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_6 | 4C3D2E47-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Subject established DNS queries to suspicious IP followed by connection attempts to port 1 on external IP, indicating potential C2 beaconing | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_13 | 48289024-3E7E-11E8-A5CB-3FA3753A265A | None XIM | Subject established C2 communication with external IP 53.158.101.118 via HTTP traffic | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_6 | 5D3EED61-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Subject established C2 communication through DNS queries followed by connection to suspicious port 1 on external IP 207.25.80.123 | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_6 | C413D852-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Subject established covert C2 channel via DNS queries to suspicious external IP followed by connection to malicious server | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_6 | DED1A465-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Links browser process established multiple outbound HTTP connections to suspicious external IP while accessing hidden configuration file | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 8D6C33F4-3E75-11E8-A5CB-3FA3753A265A | None ipop3d | ipop3d process established unauthorized network connections including DNS queries and POP3 service communication, indicating potential backdoor activity | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_6 | DEE00AB7-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Subject established covert communication channel through DNS queries to suspicious IP 209.88.90.8 on port 1, indicating potential data exfiltration or beaconing behavior | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_6 | 516267F2-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Subject established suspicious network connections including DNS queries and anomalous traffic to port 1 on suspicious IP 13.37.4.3 | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_6 | 66720642-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Subject established DNS queries to known malicious infrastructure followed by suspicious port 1 connections, indicating C2 beaconing and potential data exfiltration | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_6 | 4C2CB21A-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Subject executed 'links' browser and established outbound HTTP connection to suspicious external IP while manipulating multiple temporary files | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_6 | C4055AF1-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Subject 'None links' established multiple outbound network connections to external IP 167.127.109.21 while manipulating numerous unnamed files, indicating potential data exfiltration or C2 communication | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_6 | D3822AFC-39AF-11E8-BF66-D9AA8AFF4A69 | None vUgefal | Malware vUgefal established C2 communication with multiple external IPs while performing file manipulation and data exfiltration activities | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_6 | 45D0AB76-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Subject 'None links' established persistent C2 communication through local socket and external network connection to suspicious IP | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_6 | 45FBA95D-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Subject established covert communication with a remote host on port 1 after DNS resolution, followed by cleanup of file and network artifacts. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | CE47C236-3E05-11E8-A5CB-3FA3753A265A | 127.0.0.1:59518->127.0.0.1:512 | Malicious connection attempt to privileged UNIX service port 512 (remote execution daemon) | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_12 | 21A20E29-3E7E-11E8-A5CB-3FA3753A265A | 128.55.12.73:60746->53.158.101.118:80 | Established outbound HTTP connection from internal host to suspicious external IP on port 80 | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_6 | 6675FF52-39AD-11E8-BF66-D9AA8AFF4A69 | localhost:-1->167.127.109.21:1 | Outbound connection attempt from localhost to suspicious external IP on port 1, likely testing delivery mechanisms | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_6 | C417F977-39AD-11E8-BF66-D9AA8AFF4A69 | 128.55.12.73:57436->167.127.109.21:80 | Outbound HTTP communication from internal host to known malicious IP address | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_6 | 44150E9A-26C8-2C53-8826-0D76632CAE02 | /home/user/.links/socket | Malicious actor created hidden Unix domain socket for covert inter-process communication | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_6 | DEE3E4C9-39AD-11E8-BF66-D9AA8AFF4A69 | 128.55.12.73:51178->209.88.90.8:80 | Malicious outbound HTTP communication from compromised internal host to known C2 server | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_6 | 46000973-39AD-11E8-BF66-D9AA8AFF4A69 | 128.55.12.73:38169->207.138.235.231:80 | Suspicious outbound HTTP communication from internal host to external server followed by immediate connection termination | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_6 | 4C40C094-39AD-11E8-BF66-D9AA8AFF4A69 | 128.55.12.73:50247->64.236.91.22:80 | Outbound HTTP communication from internal host to known malicious IP on standard web port, followed by rapid session termination | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_6 | 4C34F400-39AD-11E8-BF66-D9AA8AFF4A69 | None | Malicious file executed and immediately terminated, suggesting potential anti-analysis behavior or failed execution | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_13 | 627C38FA-414C-4D59-8C41-7927894DC31F | /var/mail/root.lock | Malicious process 'mail.local' created and wrote to a lock file in /var/mail/root.lock, indicating unauthorized persistence or privilege escalation activity. | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | 8D6C0FBD-3E75-11E8-A5CB-3FA3753A265A | 128.55.12.73:110->128.55.12.110:57284 | Malicious payload delivery via POP3 protocol from external IP 128.55.12.73 to internal host 128.55.12.110 using non-standard client port 57284 | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_13 | 80176B1C-3F3A-11E8-A5CB-3FA3753A265A | localhost:-1->128.55.12.10:53 | DNS query from localhost to suspicious external IP 128.55.12.10, potentially establishing C2 channel through DNS tunneling | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_13 | 4FB30E44-3F1C-11E8-A5CB-3FA3753A265A | 128.55.12.73:63341->53.158.101.118:80 | Established outbound HTTP communication from internal host to suspicious external server on standard web port | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_13 | E5A15412-68E0-FD54-A068-DD6114FD9040 | /tmp/pEja72mA | Malicious file /tmp/pEja72mA was executed after being written by nginx process | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_12 | 74D78344-4A18-265B-984A-8D22BB26DDCF | /tmp/minions | Malicious executable '/tmp/minions' was created by compromised nginx web server and executed by minions processes | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_6 | F77E454D-CA07-6B5D-87CA-9EFDCD6BA3ED | /tmp/vUgefal | Malicious file /tmp/vUgefal executed by a process, following creation by nginx web server | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_6 | CFD25243-508B-F552-8B50-3D1D52F5B9C6 | /home/user/.links/links.h0 | Malicious configuration file /home/user/.links/links.h0 created by 'None links' process to establish persistence | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_6 | 5D404CCC-39AD-11E8-BF66-D9AA8AFF4A69 | localhost:-1->128.55.12.10:53 | DNS query to suspicious external IP address from localhost using ephemeral source port | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_6 | 4C3E677E-39AD-11E8-BF66-D9AA8AFF4A69 | localhost:-1->128.55.12.10:53 | DNS query from localhost to suspicious external IP 128.55.12.10 on port 53, indicating potential C2 communication | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_6 | C415B823-39AD-11E8-BF66-D9AA8AFF4A69 | localhost:-1->128.55.12.10:53 | DNS query to suspicious external IP 128.55.12.10 from localhost using ephemeral source port | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_6 | 45FEFE6F-39AD-11E8-BF66-D9AA8AFF4A69 | localhost:-1->207.138.235.231:1 | Malicious outbound connection from localhost to suspicious external IP 207.138.235.231 using unusual port combination (-1->1) | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 8D790F4B-3E75-11E8-A5CB-3FA3753A265A | localhost:-1->128.55.12.10:53 | DNS query to suspicious external IP from localhost via non-standard port, following mail service process communication | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_6 | D384652A-39AF-11E8-BF66-D9AA8AFF4A69 | 128.55.12.73:19857->139.123.0.113:80 | Established outbound HTTP connection from internal host to suspicious external IP on standard web port | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_6 | 674D8313-390A-11E8-BF66-D9AA8AFF4A69 | None nginx | Nginx process exploited to deliver and write malicious file /tmp/vUgefal through suspicious network communications | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_12 | 47EA0B5C-3E80-11E8-A5CB-3FA3753A265A | 128.55.12.73:34345->192.113.144.28:80 | Outbound HTTP communication from internal host to known malicious IP address for C2 beaconing | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_6 | C939CE42-5CBC-D053-BC5C-0E6373D04654 | /usr/local/bin/links | Malicious file '/usr/local/bin/links' executed multiple times by unknown subjects, indicating potential persistence or backdoor activity | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_6 | 5D410EAF-39AD-11E8-BF66-D9AA8AFF4A69 | localhost:-1->207.25.80.123:1 | Suspicious outbound connection attempt from localhost to known malicious IP 207.25.80.123 using invalid port configuration (-1->1) | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_6 | 516548D2-39AD-11E8-BF66-D9AA8AFF4A69 | localhost:-1->13.37.4.3:1 | Outbound network scanning attempt from localhost to external IP 13.37.4.3 using invalid port configuration | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_6 | 5163AEB0-39AD-11E8-BF66-D9AA8AFF4A69 | localhost:-1->128.55.12.10:53 | DNS query from localhost to suspicious external IP 128.55.12.10 on port 53, potentially for C2 communication or data exfiltration | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_6 | 4C3FB75B-39AD-11E8-BF66-D9AA8AFF4A69 | localhost:-1->64.236.91.22:1 | Outbound connection from localhost with source port -1 to suspicious external IP 64.236.91.22 on port 1 | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_6 | C4177FB6-39AD-11E8-BF66-D9AA8AFF4A69 | localhost:-1->167.127.109.21:1 | Suspicious outbound connection from localhost to known malicious IP 167.127.109.21 using unusual source port -1 | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_6 | DEE173EF-39AD-11E8-BF66-D9AA8AFF4A69 | localhost:-1->128.55.12.10:53 | DNS query to suspicious external IP 128.55.12.10 from localhost using ephemeral source port | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_6 | DEE32107-39AD-11E8-BF66-D9AA8AFF4A69 | localhost:-1->209.88.90.8:1 | Outbound connection attempt from localhost to suspicious external IP 209.88.90.8 using unusual source port -1, indicating potential C2 communication | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 5EE4F8FC-3E7B-11E8-A5CB-3FA3753A265A | 128.55.12.73:80->25.159.96.207:45203 | Established outbound C2 communication from compromised internal host to external server | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 5453C813-1A0E-4359-8E1A-41B40943CDC5 | /tmp/tmux-1002 | Malicious tmux client executed from suspicious /tmp location, likely persistence mechanism or backdoor | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_12 | C4F4FF22-3E7B-11E8-A5CB-3FA3753A265A | None tmux-1002 | Subject 'tmux-1002' executed a suspicious tmux session file from /tmp directory, following rapid file manipulation activity | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_11 | B9E12C94-3DBC-11E8-B8CE-15D78AC88FB6 | None procstat | Subject executed procstat to enumerate processes and opened multiple unknown files, establishing potential C2 communication channels | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_13 | 44CE72F2-30C7-E55C-8730-450E5CE558AE | /tmp/injectLog.txt | Suspicious process 'None pEja72mA' wrote malicious payload data to /tmp/injectLog.txt file | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_13 | 11C65665-3DC3-11E8-A5CA-3FA3753A265A | None nginx | Nginx process exfiltrated data through suspicious network connections while writing to temporary file /tmp/pEja72mA | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_12 | 11C64B2C-3DC3-11E8-A5CA-3FA3753A265A | None nginx | Nginx process exfiltrated data to external IP 25.159.96.207 while simultaneously conducting reconnaissance through connections to multiple external IPs and accessing suspicious temporary files | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |

## Per-Graph Reports

### Graph graph_11
# Security Incident Report: Graph graph_11

## Executive Summary

An attacker gained initial access to a target system and conducted post-compromise activities focused on reconnaissance and defense evasion. The attack flow involved:

- **Initial Access**: Unknown delivery vector (not visible in current IOCs)
- **Reconnaissance**: Process enumeration using procstat to map the system environment
- **Defense Evasion**: Attempt to disable ipfw firewall system to remove security controls
- **Limited Visibility**: No evidence of weaponization, exploitation, C2 communications, or actions on objectives

The investigation identified two primary malicious IOCs with high confidence, while several initially suspicious file access patterns were determined to be benign system activities.

## Attack Timeline

### Reconnaissance Phase
- **IOC**: B9E12C94-3DBC-11E8-B8CE-15D78AC88FB6 (None procstat)
- **Activity**: Execution of /usr/bin/procstat for process enumeration followed by extensive file system exploration
- **Evidence**: 10+ file operations on anonymous files immediately after process discovery

### Defense Evasion Phase  
- **IOC**: 4AC4EED9-3D35-11E8-B8CE-15D78AC88FB6 (None ipfw)
- **Activity**: Attempted firewall modification/disabling via suspicious write operation
- **Evidence**: Minimal activity pattern inconsistent with legitimate ipfw usage, potential process impersonation

### Missing Phases
- Weaponization, Delivery, Exploitation, Command & Control, and Actions on Objectives not observed in current data

## IOC Analysis

| Node UUID | Label | Event | Phase/Reason | Related IOC | Key Evidence |
|-----------|-------|-------|-------------|-------------|-------------|
| 4AC4EED9-3D35-11E8-B8CE-15D78AC88FB6 | None ipfw | Firewall modification attempt | Defense Evasion | 1633500B-D34B-8058-8BD3-ABB7D880915E | Suspiciously minimal activity, process impersonation, isolated write operation |
| B9E12C94-3DBC-11E8-B8CE-15D78AC88FB6 | None procstat | Process enumeration & file reconnaissance | Reconnaissance | B04785D4-90EE-F75A-AE90-D0C3FAF7EB5E | No benign reference nodes, high volume of anonymous file operations |
| 1633500B-D34B-8058-8BD3-ABB7D880915E | None | File access | Benign | N/A | Legitimate system utility access patterns |
| B04785D4-90EE-F75A-AE90-D0C3FAF7EB5E | /usr/bin/procstat | Process execution | Benign | N/A | Legitimate system utility execution |

## Attack Flow Diagram

```mermaid
graph TD
    classDef malicious fill:#ffcccc,stroke:#ff0000,stroke-width:2px
    classDef benign fill:#ccffcc,stroke:#00cc00,stroke-width:2px
    classDef unknown fill:#cccccc,stroke:#666666,stroke-width:2px
    
    Attacker[Attacker] -->|Unknown Delivery| CompromisedHost[Compromised Host]
    CompromisedHost -->|Execute| Procstat_Process[None procstat<br>B9E12C94-...]
    Procstat_Process -->|Process Enum| SystemRecon[System<br>Reconnaissance]
    Procstat_Process -->|File Access| AnonymousFiles[Anonymous Files<br>Multiple Access]
    CompromisedHost -->|Impersonate| IPFW_Process[None ipfw<br>4AC4EED9-...]
    IPFW_Process -->|Firewall Modify| FirewallConfig[Firewall<br>Configuration]
    
    class Procstat_Process,IPFW_Process malicious
    class CompromisedHost,FirewallConfig,AnonymousFiles,SystemRecon unknown
    class Attacker unknown
```

*Attack flow shows initial compromise leading to reconnaissance and defense evasion activities through process execution and impersonation.*

## Recommended Next Steps

### Immediate Containment
1. **Isolate the compromised system** from the network to prevent lateral movement
2. **Review firewall rules** for unauthorized modifications and restore secure configurations
3. **Analyze authentication logs** to identify the initial access vector

### Investigation Priorities
1. **Network forensics**: Examine outbound connections from the time of procstat execution
2. **Process analysis**: Investigate parent processes of the suspicious ipfw and procstat activities
3. **User account review**: Check for compromised credentials or unauthorized access

### Security Enhancements
1. **Implement application whitelisting** to prevent execution of unauthorized processes
2. **Enhance firewall monitoring** with anomaly detection for configuration changes
3. **Deploy EDR solutions** for better visibility into process chains and file operations

### Follow-up Analysis
- Conduct memory forensics on the affected system
- Review system backups for signs of tampering
- Monitor for related IOCs across the enterprise environment

### Graph graph_12
# Attack Campaign Analysis Report: Graph graph_12

## Executive Summary

A sophisticated multi-stage attack campaign was identified targeting internal network infrastructure. The attack demonstrates advanced tradecraft with reconnaissance, weaponization, exploitation, and persistent command-and-control capabilities. Key findings:

- **Initial Access**: Malicious POP3 payload delivery from external IP 128.55.12.73 to internal host 128.55.12.110
- **Reconnaissance**: Systematic internal network scanning targeting administrative ports (SSH, SMB, RDP, DNS, LDAP)
- **Weaponization**: Multiple malicious payloads deployed via compromised nginx web server (/tmp/minions, /tmp/tmux-1002, /tmp/XIM)
- **C2 Infrastructure**: Multi-channel command and control using HTTP, POP3, and tmux sessions to external IPs
- **Persistence**: Backdoor installation through tmux-1002 and minions processes in /tmp directory

## Attack Timeline & Kill Chain Phases

### Reconnaissance
- **IOC**: 47E61FFC-3E80-11E8-A5CB-3FA3753A265A (None test)
- **Activity**: Internal network scanning across multiple subnets and services
- **Evidence**: Connections to ports 22, 135, 139, 445, 3389, 53, 88, 389, 464, 593, 636

### Weaponization & Delivery
- **IOC**: 8D6C0FBD-3E75-11E8-A5CB-3FA3753A265A (POP3 payload delivery)
- **IOC**: 74D78344-4A18-265B-984A-8D22BB26DDCF (/tmp/minions)
- **Activity**: Malicious payload delivery via POP3 protocol and web server compromise

### Exploitation
- **IOC**: CE47C236-3E05-11E8-A5CB-3FA3753A265A (Port 512 exploitation)
- **Activity**: Privilege escalation attempts through UNIX exec service

### Installation
- **IOC**: 5453C813-1A0E-4359-8E1A-41B40943CDC5 (/tmp/tmux-1002)
- **Activity**: Backdoor installation via compromised nginx process

### Command & Control
- **Multiple IOCs**: HTTP C2 to 53.158.101.118:80, POP3 C2, tmux persistence
- **Activity**: Multi-vector communication channels established

### Actions on Objectives
- **IOC**: 11C64B2C-3DC3-11E8-A5CA-3FA3753A265A (nginx data exfiltration)
- **Activity**: Data exfiltration to external IPs 25.159.96.207 and 76.56.184.25

## IOC Analysis Table

| Node UUID | Label | Event | Phase/Reason | Related IOC | Key Evidence |
|-----------|-------|-------|--------------|-------------|--------------|
| 47E61FFC-3E80... | None test | Network scanning | Reconnaissance | 47EA0B5C-3E80... | 12,788+ close events, multiple port connections |
| 8D6C0FBD-3E75... | POP3 delivery | Malicious payload delivery | Weaponization | 8D6C33F4-3E75... | External to internal POP3 on non-standard port |
| CE47C236-3E05... | 127.0.0.1:59518->127.0.0.1:512 | Privileged port access | Exploitation | CE45E423-3E05... | Mail service accessing UNIX exec port |
| 74D78344-4A18... | /tmp/minions | Malicious executable | Weaponization | 11C64B2C-3DC3... | Created by nginx, executed twice |
| 219DE547-3E7E... | None XIM | C2 binary execution | C2 | 21A20E29-3E7E... | /tmp/XIM execution with external comms |
| 11C64B2C-3DC3... | None nginx | Data exfiltration | Actions on Objectives | 5EE4F8FC-3E7B... | Multiple external connections, tmp file writes |
| 5453C813-1A0E... | /tmp/tmux-1002 | Backdoor installation | Installation | C4F4FF22-3E7B... | Nginx-written tmux binary execution |

## Attack Flow Diagram

```mermaid
graph TD
    classDef malicious fill:#ffcccc
    classDef c2 fill:#ccffcc
    classDef recon fill:#ccccff
    
    Attacker[External Attacker<br>128.55.12.73] -->|POP3 Delivery| POP3_Flow[POP3 Payload<br>128.55.12.73:110]
    POP3_Flow -->|Weaponize| IPOP3D_Process[Compromised ipop3d<br>None ipop3d]
    
    Attacker -->|Web Exploit| Nginx_Comp[Compromised Nginx<br>None nginx]
    Nginx_Comp -->|Drop Payload| Minions_File[Malicious File<br>/tmp/minions]
    Nginx_Comp -->|Drop Backdoor| Tmux_File[Backdoor<br>/tmp/tmux-1002]
    
    Minions_File -->|Execute| Minions_Proc[Malicious Process<br>None minions]
    Tmux_File -->|Execute| Tmux_Proc[Persistence<br>tmux-1002]
    
    IPOP3D_Process -->|Internal Recon| Local_Recon[Local Service Scan<br>Port 512]
    Minions_Proc -->|C2 Setup| C2_Server1[C2 Server<br>53.158.101.118:80]
    Nginx_Comp -->|Data Exfil| C2_Server2[Exfil Server<br>25.159.96.207:45203]
    
    class Attacker,Minions_File,Tmux_File malicious
    class C2_Server1,C2_Server2,Nginx_Comp c2
    class Local_Recon,IPOP3D_Process recon
```

*Attack flow shows initial compromise via POP3 and web exploitation, leading to payload deployment, persistence establishment, and multi-channel C2 communications.*

## Recommended Next Steps

### Immediate Containment
1. **Network Isolation**: Block external IPs 128.55.12.73, 53.158.101.118, 25.159.96.207, 76.56.184.25
2. **Process Termination**: Kill all minions, tmux-1002, and suspicious nginx processes
3. **File Removal**: Delete /tmp/minions, /tmp/tmux-1002, /tmp/XIM and scan for related artifacts

### Investigation Priorities
1. **Initial Vector Analysis**: Determine if POP3 delivery was primary infection method
2. **Web Server Forensics**: Analyze nginx configuration and access logs for exploitation evidence
3. **Data Loss Assessment**: Review nginx communications for potential data exfiltration

### Long-term Mitigation
1. **Email Security**: Enhance POP3 protocol monitoring and filtering
2. **Web Application Security**: Harden nginx configuration and implement WAF
3. **Endpoint Detection**: Deploy EDR solutions with behavioral monitoring for /tmp directory activities

### Evidence Collection
- Preserve memory dumps of suspicious processes
- Capture network traffic to/from identified C2 IPs
- Collect system logs and timeline for forensic analysis

### Graph graph_13
# Cybersecurity Incident Report - Graph graph_13

## Executive Summary

A sophisticated multi-stage attack campaign was identified targeting a web server environment. The attack began with initial access through an unauthenticated login session, followed by systematic reconnaissance and weaponization activities. The adversary established multiple command and control channels, compromised the nginx web server, and achieved privilege escalation through mail service manipulation. Key findings include:

- **Initial Access**: Unauthenticated login session with suspicious file enumeration
- **Weaponization**: Malicious payload logging to `/tmp/injectLog.txt`
- **Exploitation**: Execution of suspicious binary `/tmp/pEja72mA` with network communication
- **Privilege Escalation**: mail.local process manipulating root mail files
- **C2 Infrastructure**: Multiple channels including HTTP, DNS tunneling, and POP3 abuse
- **Data Exfiltration**: Compromised nginx process transmitting data to external IPs

## Attack Timeline & Kill Chain Phases

### Delivery & Initial Access
- **Unauthenticated Login** (`1AD8FABC-3DC3...`): Suspicious login session with extensive file operations
- **Evidence**: Access to `/etc/security/audit_control` and terminal device manipulation

### Reconnaissance
- **User Context Enumeration** (`9B503B58-3F1C...`): whoami execution to identify privileges
- **File System Recon** (`33F3A3FF-3F23...`): tr utility processing multiple system files

### Weaponization
- **Payload Preparation** (`44CE72F2-30C7...`): Malicious logging to `/tmp/injectLog.txt`
- **Binary Staging**: Suspicious file creation in temporary directories

### Exploitation
- **Malicious Execution** (`4FB0BFEA-3F1C...`): Execution of `/tmp/pEja72mA` binary
- **Network Communication**: Outbound connections to suspicious external IPs

### Privilege Escalation
- **Mail Service Abuse** (`60F2A01F-3ECC...`): mail.local process manipulating `/var/mail/root.lock`
- **Root Privilege Access**: Unauthorized modification of root user mail files

### Command & Control
- **HTTP C2** (`48289024-3E7E...`, `4FB30E44-3F1C...`): Communication with 53.158.101.118:80
- **DNS Tunneling** (`80176B1C-3F3A...`): Suspicious DNS queries to 128.55.12.10:53
- **POP3 Abuse** (`800D270A-3F3A...`): IPOP3D service used for covert communications

### Actions on Objectives
- **Data Exfiltration** (`11C65665-3DC3...`): Compromised nginx transmitting to external IPs
- **File Manipulation**: Suspicious file operations and data processing

## IOC Analysis Table

| Node UUID | Label | Event | Phase/Reason | Related IOC | Key Evidence |
|-----------|-------|-------|--------------|-------------|--------------|
| 1AD8FABC-3DC3... | None login | Unauthenticated login with file activity | Initial Access | /usr/bin/login | 37 file close-open sequences, audit control access |
| 9B503B58-3F1C... | None whoami | User context identification | Reconnaissance | /usr/bin/whoami | Terminal device interaction, file enumeration |
| 44CE72F2-30C7... | /tmp/injectLog.txt | Malicious payload logging | Weaponization | None pEja72mA | Write-only behavior, suspicious filename |
| 4FB0BFEA-3F1C... | None pEja72mA | Suspicious binary execution | Exploitation | /tmp/pEja72mA | Network communication, file injection |
| 627C38FA-414C... | /var/mail/root.lock | Root mail file manipulation | Persistence | None mail.local | Unauthorized write operations |
| 60F2A01F-3ECC... | None mail.local | Privileged process execution | Privilege Escalation | /var/mail/root.lock | Root privilege abuse, network communication |
| 800D270A-3F3A... | None ipop3d | POP3 service C2 activity | C2 | 128.55.12.73:110->... | DNS queries, file operations |
| 48289024-3E7E... | None XIM | HTTP C2 communication | C2 | 128.55.12.73:39242->... | External IP communication |
| 80176B1C-3F3A... | localhost->128.55.12.10:53 | DNS tunneling | C2 | None ipop3d | Suspicious DNS patterns |
| 4FB30E44-3F1C... | 128.55.12.73:63341->... | Outbound HTTP C2 | C2 | None pEja72mA | Bidirectional communication |
| E5A15412-68E0... | /tmp/pEja72mA | Malicious file execution | Execution | None pEja72mA | Web server file creation |
| 11C65665-3DC3... | None nginx | Compromised web server | Actions on Objectives | /tmp/pEja72mA | External communications, file writes |

## Attack Flow Diagram

```mermaid
graph TD
    classDef malicious fill:#ffcccc,stroke:#ff0000,stroke-width:2px
    classDef network fill:#ccffcc,stroke:#00ff00,stroke-width:2px
    classDef process fill:#ccccff,stroke:#0000ff,stroke-width:2px
    classDef file fill:#ffffcc,stroke:#cccc00,stroke-width:2px
    
    Attacker[Attacker] -->|Unauthenticated<br>Login| Login_Process[Login Process<br>None login]
    Login_Process -->|Execute| Whoami[Whoami<br>None whoami]
    Whoami -->|Reconnaissance| File_Processing[File Processing<br>None tr]
    
    Nginx_Compromised[Compromised Nginx<br>None nginx] -->|Write| Malicious_File[Malicious File<br>/tmp/pEja72mA]
    Malicious_File -->|Execute| PEJA_Process[Malicious Process<br>None pEja72mA]
    PEJA_Process -->|Write| Inject_Log[Payload Log<br>/tmp/injectLog.txt]
    
    PEJA_Process -->|C2 Communication| C2_Server1[C2 Server<br>53.158.101.118:80]
    Nginx_Compromised -->|Data Exfiltration| C2_Server2[C2 Server<br>76.56.184.25:80]
    
    Mail_Local[Mail Service<br>None mail.local] -->|Privilege Escalation| Root_Lock[Root Mail Lock<br>/var/mail/root.lock]
    IPOP3D_Process[IPOP3D Service<br>None ipop3d] -->|DNS Tunneling| DNS_Server[DNS Server<br>128.55.12.10:53]
    
    class Attacker,Malicious_File,PEJA_Process,Inject_Log,C2_Server1,C2_Server2 malicious
    class Login_Process,Whoami,File_Processing,Nginx_Compromised,Mail_Local,IPOP3D_Process process
    class Root_Lock file
    class DNS_Server network
```

*Attack flow showing initial compromise through unauthenticated login, weaponization via malicious file deployment, establishment of multiple C2 channels, and privilege escalation through mail service manipulation.*

## Recommended Next Steps & Containment

### Immediate Containment
1. **Isolate Affected Systems**: Quarantine the compromised web server (128.55.12.73)
2. **Block Malicious IPs**: Implement firewall rules to block 53.158.101.118, 76.56.184.25, 155.162.39.48
3. **Terminate Malicious Processes**: Kill pEja72mA, suspicious mail.local, and compromised nginx processes
4. **Remove Malicious Files**: Delete `/tmp/pEja72mA`, `/tmp/injectLog.txt`, audit `/var/mail/root.lock`

### Investigation Priorities
1. **Forensic Analysis**: Examine nginx logs, mail.local process tree, and temporary file contents
2. **Network Traffic Analysis**: Review DNS queries to 128.55.12.10 and HTTP traffic patterns
3. **User Account Audit**: Investigate login session origins and privilege escalation paths
4. **Malware Analysis**: Reverse engineer `/tmp/pEja72mA` payload

### Security Enhancements
1. **Access Controls**: Implement stronger authentication and session monitoring
2. **Process Monitoring**: Deploy EDR solutions with behavioral analysis
3. **Network Segmentation**: Isolate web servers from critical mail services
4. **Logging Enhancement**: Improve audit trail for file operations and network connections

### Follow-up Actions
- Conduct full system integrity check and rootkit detection
- Review and update mail service configurations
- Implement application whitelisting for /tmp directory executions
- Enhance DNS monitoring for tunneling detection

### Graph graph_6
# Cyber Attack Analysis Report: Graph graph_6

## Executive Summary

A sophisticated multi-stage attack campaign was detected involving web server compromise, malware deployment, and extensive command and control (C2) communications. The attack progressed through the following phases:

- **Reconnaissance**: DNS queries to suspicious IPs (128.55.12.10) and port scanning (13.37.4.3:1)
- **Weaponization**: Creation of malicious files in /tmp directory and hidden configuration files
- **Delivery**: Nginx web server exploited to deliver /tmp/vUgefal malware
- **Exploitation**: Execution of malicious payloads through compromised services
- **Installation**: Persistence mechanisms established via hidden configuration files
- **Command & Control**: Extensive C2 communications to multiple external IPs using HTTP and covert channels
- **Lateral Movement**: Hidden Unix socket created for inter-process communication
- **Actions on Objectives**: File manipulation and potential data exfiltration activities

## Attack Timeline & Kill Chain Phases

### Reconnaissance
- **DNS Queries**: Multiple queries to 128.55.12.10:53 from localhost
- **Port Scanning**: Connection attempts to 13.37.4.3:1 and other external IPs on unusual ports
- **Key IOCs**: localhost:-1->128.55.12.10:53, localhost:-1->13.37.4.3:1

### Weaponization
- **Malicious File Creation**: /tmp/periodic.HC2Z3771oA and /home/user/.links/links.h0
- **Delivery Testing**: Port 1 connections to external IPs
- **Key IOCs**: /tmp/periodic.HC2Z3771oA, /home/user/.links/links.h0

### Delivery & Exploitation
- **Web Server Compromise**: Nginx process exploited to create /tmp/vUgefal
- **Malware Execution**: vUgefal process established with C2 communications
- **Key IOCs**: None nginx, /tmp/vUgefal

### Command & Control
- **Multiple C2 Channels**: HTTP connections to 167.127.109.21, 207.25.80.123, 209.88.90.8, etc.
- **Covert Communications**: Port 1 connections and DNS-based C2
- **Persistent Channels**: Hidden socket communication via /home/user/.links/socket
- **Key IOCs**: Multiple netflow connections and process communications

## IOC Analysis Table

| Node UUID | Label | Event | Phase/Reason | Related IOC | Key Evidence |
|-----------|-------|-------|-------------|-------------|-------------|
| 674D8313-39AD... | None nginx | Exploited to deliver malware | Exploitation | /tmp/vUgefal | Wrote malicious file to /tmp directory |
| F77E454D-CA07... | /tmp/vUgefal | Malicious file execution | Execution | None vUgefal | Created by nginx, executed by unknown subject |
| FD151564-394C... | None xz | Created weaponized file | Weaponization | /tmp/periodic.HC2Z3771oA | Wrote to suspicious temporary file |
| CFD25243-508B... | /home/user/.links/links.h0 | Malicious config file | Installation | None links | Hidden directory persistence mechanism |
| 44150E9A-26C8... | /home/user/.links/socket | Hidden socket creation | Lateral Movement | None links | Covert inter-process communication |
| C417F977-39AD... | 128.55.12.73:57436->167.127.109.21:80 | C2 communication | Command & Control | None links | Outbound HTTP to known malicious IP |
| DEE3E4C9-39AD... | 128.55.12.73:51178->209.88.90.8:80 | C2 communication | Command & Control | None links | HTTP to external C2 server |
| 5D410EAF-39AD... | localhost:-1->207.25.80.123:1 | Suspicious connection | Command & Control | None links | Port 1 usage, known malicious IP |

## Attack Flow Visualization

```mermaid
graph TD
    classDef recon fill:#ffeb3b
    classDef weapon fill:#ff9800
    classDef exploit fill:#f44336
    classDef c2 fill:#9c27b0
    classDef lateral fill:#2196f3
    classDef objective fill:#4caf50

    Attacker[External Attacker] -->|Initial<br>Access| CompromisedNginx[Compromised<br>Nginx Service]
    CompromisedNginx -->|Deliver<br>Malware| MalwareFile[Malicious File<br>/tmp/vUgefal]
    MalwareFile -->|Execute| MalwareProcess[Malware Process<br>vUgefal]
    
    CompromisedNginx -->|Create| WeaponizedFile[Weaponized File<br>/tmp/periodic.HC2Z3771oA]
    WeaponizedFile -->|Stage| ConfigFile[Config File<br>/home/user/.links/links.h0]
    ConfigFile -->|Establish| HiddenSocket[Hidden Socket<br>/home/user/.links/socket]
    
    MalwareProcess -->|C2 Communication| C2_Server1[C2 Server<br>167.127.109.21:80]
    MalwareProcess -->|C2 Communication| C2_Server2[C2 Server<br>209.88.90.8:80]
    MalwareProcess -->|Covert C2| C2_Server3[C2 Server<br>207.25.80.123:1]
    
    HiddenSocket -->|Lateral<br>Movement| InternalComm[Internal<br>Communication]
    MalwareProcess -->|Data<br>Exfiltration| DataTheft[Data Exfiltration<br>Activities]

    class CompromisedNginx,MalwareFile,MalwareProcess exploit
    class WeaponizedFile,ConfigFile weapon
    class C2_Server1,C2_Server2,C2_Server3 c2
    class HiddenSocket,InternalComm lateral
    class DataTheft objective
```

*The attack flow shows initial compromise of nginx leading to malware deployment, weaponization activities, establishment of multiple C2 channels, and lateral movement through hidden sockets.*

## Recommended Next Steps

### Immediate Containment
1. **Isolate compromised systems** (128.55.12.73) from network access
2. **Terminate malicious processes**: vUgefal and suspicious links processes
3. **Block external IPs** in firewall: 167.127.109.21, 207.25.80.123, 209.88.90.8, 64.236.91.22, 13.37.4.3
4. **Remove malicious files**: /tmp/vUgefal, /tmp/periodic.HC2Z3771oA, /home/user/.links/links.h0

### Investigation Priorities
1. **Forensic analysis** of nginx access/error logs for exploitation vector
2. **Memory analysis** of running processes for additional malware
3. **Network traffic analysis** for additional C2 communications
4. **User account review** for compromised credentials

### Security Enhancements
1. **Patch nginx** and review web application security
2. **Implement application whitelisting** to prevent unauthorized executables
3. **Enhance network monitoring** for unusual port 1 traffic and DNS anomalies
4. **Review and harden** temporary file directory permissions

### Follow-up Actions
1. **Conduct threat hunting** for similar attack patterns across environment
2. **Update incident response** playbooks based on this attack methodology
3. **Consider EDR deployment** for better process monitoring and containment
