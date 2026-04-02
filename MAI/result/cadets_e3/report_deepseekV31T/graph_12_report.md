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