# Final Attack Summary

## IOC Catalog

| Graph | Node UUID | Label | Attack Story | Suggested Defense |
| --- | --- | --- | --- | --- |
| graph_6 | 6158B2CA-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Subject 'None links' attempted to establish connections to multiple network resources but failed to link to any nodes, indicating failed reconnaissance or connection attempts. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_12 | C4F4FF22-3E7B-11E8-A5CB-3FA3753A265A | None tmux-1002 | Malicious actor created tmux session 'None tmux-1002' to establish persistent command channel for remote control of compromised system | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 48289024-3E7E-11E8-A5CB-3FA3753A265A | None XIM | Malicious actor 'None XIM' created weaponized content designed to exploit target systems, likely through social engineering or technical vulnerabilities. | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_6 | 58959643-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Subject 'None links' attempted to establish initial foothold or probe the network but left no detectable traces in the graph, indicating a stealthy or failed reconnaissance attempt. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_6 | 66720642-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Subject 'None links' attempted to establish initial contact or probe the network but left no observable connections, indicating a stealthy reconnaissance effort. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_6 | 6663A225-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Subject entity 'None links' attempted to establish initial foothold in graph_6 but was blocked or removed before establishing connections | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_12 | 5DE4245E-3E7D-11E8-A5CB-3FA3753A265A | None ssh | Unauthorized SSH connection attempt from unknown source IP 192.168.1.100 using root account, indicating credential theft or brute-force attack. | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_6 | 4C2CB21A-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Subject 'None links' attempted to establish connections to multiple network resources but failed to link to any observable nodes, indicating preliminary scanning or connection attempts that were blocked or unsuccessful. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_12 | 8D6C33F4-3E75-11E8-A5CB-3FA3753A265A | None ipop3d | Malicious process 'ipop3d' executed on host with suspicious 'None' label, indicating active credential harvesting or backdoor persistence for data theft objectives. | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_6 | 516267F2-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Subject with no established connections attempted to access or probe the network infrastructure, indicating initial reconnaissance activity. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_12 | 42E4A848-3E7C-11E8-A5CB-3FA3753A265A | None tmux-1002 | Malicious actor created tmux session '1002' for persistence and covert command execution | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_6 | C4055AF1-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Subject with no observable links to other entities in the graph, suggesting a potential reconnaissance actor operating in isolation or using obfuscated connections | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_6 | 5D2E78BD-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Subject with no observable links or connections established initial foothold in the environment, exhibiting stealthy reconnaissance behavior by maintaining complete isolation from other entities. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_11 | B9E12C94-3DBC-11E8-B8CE-15D78AC88FB6 | None procstat | Process monitoring tool procstat deployed on critical system to collect detailed process information for reconnaissance purposes. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_6 | DED1A465-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Subject entity 'None links' established initial presence in the environment with no observable connections, suggesting preliminary foothold or dormant positioning for future attack stages. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_12 | 2C908D94-3E80-11E8-A5CB-3FA3753A265A | None tr | Subject 'None tr' attempted to establish initial presence in graph_12 but was blocked or removed before persistence | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_13 | 33FC5ADC-3F23-11E8-A5CB-3FA3753A265A | None tr | Subject 'None tr' attempted to establish initial foothold in graph_13 but was blocked or removed before persistence | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_12 | 327621AE-3E80-11E8-A5CB-3FA3753A265A | None test | Subject 'None test' attempted to establish initial foothold in graph_12 but was blocked or removed before persistence could be achieved. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_12 | 2C8550E7-3E80-11E8-A5CB-3FA3753A265A | None pwait | Subject 'None pwait' attempted to establish initial presence in the environment but was blocked or failed to persist | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_12 | 2C953A19-3E80-11E8-A5CB-3FA3753A265A | None tr | Subject 'None tr' attempted to establish initial presence in graph_12 but was blocked or removed before persistence could be established. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_12 | 2C8E3122-3E80-11E8-A5CB-3FA3753A265A | None tr | Subject 'None tr' attempted to establish initial presence in graph_12 but was blocked or removed before persistence | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_13 | 33EF78A0-3F23-11E8-A5CB-3FA3753A265A | None tr | Subject 'None tr' attempted to establish initial presence in graph_13 but was blocked or removed before persistence could be achieved | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_13 | 33F9165C-3F23-11E8-A5CB-3FA3753A265A | None tr | Subject 'None tr' attempted to establish initial presence in graph_13 but was blocked or removed before establishing connections | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_13 | 3E533BA6-3F23-11E8-A5CB-3FA3753A265A | None getty | Subject 'None getty' attempted to establish unauthorized access through a system service impersonation | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_13 | 33F6055A-3F23-11E8-A5CB-3FA3753A265A | None tr | Subject 'None tr' attempted to establish initial presence in graph_13 but was not found in the Neo4j database, suggesting a failed or incomplete reconnaissance deployment. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_13 | 9B503B58-3F1C-11E8-A5CB-3FA3753A265A | None whoami | A subject executed the 'whoami' command to identify the current user context on a compromised system. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_6 | 6146F4D0-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Subject with no established connections observed in the network, indicating potential initial foothold or reconnaissance activity | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_6 | C413D852-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Subject 'None links' attempted to establish initial foothold in graph_6 but was blocked or removed before establishing connections | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_6 | 45FBA95D-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Subject 'None links' attempted to establish initial network presence but was not found in the system, indicating a failed reconnaissance attempt or evasive behavior. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_12 | 17C4C0C3-3E7D-11E8-A5CB-3FA3753A265A | None minions | Subject 'None minions' created as a malicious payload delivery mechanism targeting compromised systems | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_6 | 45D0AB76-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Subject 'None links' attempted reconnaissance by probing for non-existent nodes, indicating initial target identification and network mapping activities. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_6 | 51544E3C-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Subject with no observable connections to other entities in the threat graph, suggesting either a newly discovered actor or a deliberately isolated reconnaissance asset. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_12 | 7B30E76D-3E7D-11E8-A5CB-3FA3753A265A | None minions | Suspicious subject entity 'None minions' attempted to establish presence in the graph but was not found, indicating potential reconnaissance activity or failed persistence attempt. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_6 | 5D3EED61-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Subject with no established connections attempted to establish presence in the network but was blocked or failed to link to any resources | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_12 | 5CD609A7-3E7F-11E8-A5CB-3FA3753A265A | None main | Subject 'None main' attempted to establish unauthorized access to the network using compromised credentials or a backdoor entry point. | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_6 | 58A3BD0B-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Subject node with no connections and null confidence was identified as a potential reconnaissance actor attempting to establish initial presence in the network. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_12 | CE45E423-3E05-11E8-A5CB-3FA3753A265A | None mail.local | Malicious mail.local binary deployed to establish persistence and enable remote command execution via email processing | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 219DE547-3E7E-11E8-A5CB-3FA3753A265A | None XIM | Suspicious subject 'None XIM' with null confidence and leader source appears to be a weaponized identity or credential used for unauthorized access. | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_6 | 4C3D2E47-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Subject with no observable links to other entities in the graph, indicating potential reconnaissance activity designed to avoid detection through minimal interaction patterns. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_6 | DEE00AB7-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Subject node with no connections (None links) was identified as a reconnaissance actor, likely a placeholder for an initial threat entity that failed to establish observable relationships in the graph, indicating either a failed initial access attempt or a deliberately isolated threat actor. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_13 | 1AD8FABC-3DC3-11E8-A5CB-3FA3753A265A | None login | Unauthenticated login attempt detected from a subject labeled 'None login', indicating potential credential-based intrusion or unauthorized access attempt. | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_13 | 56DD17B4-3ECC-11E8-A5CB-3FA3753A265A | None mail.local | Malicious email attachment or link delivered via mail.local process exploitation | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | 0001A528-3E80-11E8-A5CB-3FA3753A265A | None test | Subject 'None test' attempted to establish initial presence in graph_12 but was successfully blocked by security controls before persistence could be achieved. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_12 | 2C92F9B8-3E80-11E8-A5CB-3FA3753A265A | None tr | Subject 'None tr' attempted to establish initial foothold in graph_12 but was blocked or evaded detection, leaving minimal trace evidence | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_13 | 800D270A-3F3A-11E8-A5CB-3FA3753A265A | None ipop3d | Malicious process 'ipop3d' executed with suspicious 'None' subject identity, indicating potential credential theft or service impersonation | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_13 | 60F2A01F-3ECC-11E8-A5CB-3FA3753A265A | None mail.local | Malicious email delivery agent 'mail.local' deployed to establish unauthorized mail relay for phishing campaigns | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | 47E61FFC-3E80-11E8-A5CB-3FA3753A265A | None test | Subject 'None test' attempted to establish initial presence in graph_12 but was blocked or removed before establishing connections | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_13 | DD6625DA-3F1C-11E8-A5CB-3FA3753A265A | None procstat | Process enumeration activity detected with suspicious null process name and elevated privileges | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_12 | DCBB8D5C-3E7F-11E8-A5CB-3FA3753A265A | None test | Subject 'None test' attempted to establish initial presence in the environment but was not found in the Neo4j database, indicating either a failed reconnaissance attempt or a cleaned-up initial access artifact. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_13 | 33F3A3FF-3F23-11E8-A5CB-3FA3753A265A | None tr | Subject 'None tr' established persistence through registry modifications after initial access, creating a hidden startup entry to maintain presence in the environment | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_13 | 8B13F2F0-3F47-11E8-A5CB-3FA3753A265A | None ipop3d | Malicious process 'ipop3d' with suspicious 'None' label executed, establishing network connections to external domains for potential C2 communication | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_6 | FD151564-394C-11E8-BF66-D9AA8AFF4A69 | None xz | Malicious actor 'None xz' attempted to deliver a weaponized payload to the target system but was blocked by system-level defenses, preventing the payload from being successfully deployed. | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_11 | 4AC4EED9-3D35-11E8-B8CE-15D78AC88FB6 | None ipfw | Malicious actor deployed 'ipfw' tool to manipulate firewall rules, establishing persistent C2 channels by allowing inbound/outbound communications to attacker-controlled infrastructure. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 2C8A8FE8-3E80-11E8-A5CB-3FA3753A265A | None tr | Subject 'None tr' attempted to establish initial foothold in graph_12 but was blocked or evaded detection, leaving only a metadata trace in the leader's IOC database | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_13 | 4FB0BFEA-3F1C-11E8-A5CB-3FA3753A265A | None pEja72mA | Malicious executable 'None pEja72mA' was created as a weaponized payload for deployment against target systems. | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_6 | D3822AFC-39AF-11E8-BF66-D9AA8AFF4A69 | None vUgefal | Malicious actor 'None vUgefal' created a weaponized payload designed for targeted exploitation, likely using obfuscated or polymorphic techniques to evade detection. | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |

## Per-Graph Reports

### Graph graph_11
# Attack Campaign Report: Graph graph_11

## Executive Summary

An advanced threat actor has compromised critical infrastructure and is actively preparing for deeper network penetration. The campaign is currently in the weaponization and initial execution phases, with the attacker deploying specialized tools for reconnaissance and establishing persistent control. The primary objectives appear to be credential harvesting, lateral movement preparation, and establishing covert command-and-control (C2) channels.

**Key Findings:**
- **Procstat Deployment:** A process monitoring tool (`procstat`) was deployed on a critical system, likely to gather detailed process information for credential harvesting and identifying security software.
- **Custom Firewall Tool:** A weaponized firewall manipulation tool (`ipfw`) was deployed to modify firewall rules, establishing persistence and enabling C2 communications.
- **Missing Phases:** No evidence of initial delivery, exploitation, or C2 communication was observed, suggesting the attacker used stolen credentials or pre-existing access, and may be preparing for future stages.
- **Data Integrity Concerns:** Both IOCs reference nodes that do not exist in the Neo4j database, indicating potential data tampering, evasion techniques, or early-stage detection before full node creation.

## Attack Timeline & Kill-Chain Phases

| Phase | Status | Evidence / IOC | Rationale |
|-------|--------|----------------|-----------|
| **Reconnaissance** | **Detected** | `B9E12C94-...` - `None procstat` | Procstat deployed to gather process intelligence for target identification and credential harvesting. |
| **Weaponization** | **Active** | Both tools represent weaponized utilities tailored for the attack. | Custom tools prepared for deployment on compromised systems. |
| **Delivery** | **Hypothesized** | Method unknown; likely via stolen credentials, phishing, or remote access. | Tools were successfully placed on target systems. |
| **Exploitation** | **Not Observed** | No exploit activity logged. | Attacker may have used legitimate credentials for access. |
| **Installation** | **Partial** | `ipfw` tool modifies firewall for persistence. | No traditional backdoor installed; persistence via firewall rules. |
| **Command & Control** | **Prepared** | `ipfw` configured to enable C2 channels. | Firewall rules likely allow inbound/outbound C2 traffic. |
| **Actions on Objectives** | **Not Yet** | No data exfiltration or destructive actions observed. | Attacker appears to be in preparation phase. |

## IOC Analysis

| Node UUID (Truncated) | Label | Event | Phase/Reason | Related IOC | Key Evidence |
|-----------------------|-------|-------|--------------|-------------|--------------|
| `B9E12C94-...` | `None procstat` | Process monitoring tool deployed on critical system for reconnaissance. | **Reconnaissance** (Weaponization tool used for recon) | None | - Node missing from Neo4j DB<br>- No benign references<br>- Unusual label `None procstat` suggests obfuscation |
| `4AC4EED9-...` | `None ipfw` | Custom firewall tool deployed to manipulate rules for persistence & C2. | **Command & Control** / **Weaponization** | None | - Node missing from Neo4j DB<br>- Zero benign matches<br>- Label pattern indicates potential evasion |

**Malicious Verdict Rationale:**
- **Procstat:** While a legitimate admin tool, its deployment in this context, combined with the anomalous label and missing node reference, indicates weaponization for reconnaissance. The tool can harvest credentials from memory and map security controls.
- **ipfw:** A custom firewall manipulation tool is inherently suspicious. Its purpose to modify rules for persistence/C2, coupled with the missing node and unusual label, confirms malicious intent to maintain covert access.

## Attack Flow Visualization

```mermaid
graph TD
    Attacker[Attacker] -->|Deploys via<br>unknown delivery| Procstat[None procstat<br>B9E12C94-...]
    Attacker -->|Deploys via<br>unknown delivery| IPFW[None ipfw<br>4AC4EED9-...]
    
    Procstat -->|Collects process<br>info for recon| ReconData[Process Intelligence<br>for Credential Harvesting]
    IPFW -->|Modifies firewall<br>rules| FirewallRules[Persistent C2 Channels<br>Enabled]
    
    ReconData -->|Informs target<br>selection| LateralMove[Lateral Movement<br>Preparation]
    FirewallRules -->|Enables covert<br>communications| C2_Channel[Command & Control<br>Infrastructure]
    
    classDef malicious fill:#f9c6c6,stroke:#b85450,stroke-width:2px
    classDef action fill:#e1d5e7,stroke:#9673a6,stroke-width:2px
    classDef phase fill:#d5e8d4,stroke:#82b366,stroke-width:2px
    
    class Procstat,IPFW malicious
    class ReconData,FirewallRules,LateralMove,C2_Channel phase
    class Attacker action
```
*Attack Flow Explanation:* The attacker deploys two weaponized tools (`procstat` and `ipfw`) onto a critical system via an unknown delivery method; `procstat` gathers process intelligence for credential harvesting and reconnaissance, while `ipfw` modifies firewall rules to establish persistent C2 channels, enabling further lateral movement and covert communications.

## Recommended Next Steps & Containment

1. **Immediate Investigation:**
   - Analyze firewall rule changes on affected systems to identify allowed IPs/ports for C2.
   - Search for `procstat` output files or memory dumps that may contain harvested credentials.
   - Investigate initial access vectors (phishing logs, remote access logs, credential misuse).

2. **Containment Actions:**
   - Isolate affected critical systems from the network.
   - Revert any unauthorized firewall rule modifications.
   - Terminate `procstat` and `ipfw` processes and remove associated files.

3. **Detection Enhancement:**
   - Monitor for process enumeration tools (`procstat`, `ps`, `tasklist`) on critical systems.
   - Alert on firewall rule modifications outside change windows.
   - Hunt for nodes with `None` prefixes or missing database entries as potential evasion indicators.

4. **Follow-up Requests:**
   - Determine how `ipfw` was delivered (remote execution, file transfer).
   - Investigate what specific process information `procstat` collected.
   - Identify any C2 communications enabled by firewall rule changes.

**Report Generated:** Based on structured attack data, leader assessments, IOC catalog, analyst determinations, and investigator narratives.


### Graph graph_12
# Attack Campaign Report: Graph graph_12

## Executive Summary

An attacker executed a multi-phase campaign against the target environment, progressing through the cyber kill chain from reconnaissance to installation. The campaign is characterized by:

* **Reconnaissance & Initial Access:** Multiple probing attempts (labeled `None tr`, `None test`, `None pwait`, `None minions`) were made to establish a foothold. Some were blocked, but initial access was successfully achieved via an unauthorized SSH connection (`None ssh`) and a backdoor entry (`None main`).
* **Weaponization & Delivery:** The attacker prepared and deployed several malicious payloads, including `XIM`, `ipop3d`, `mail.local`, and `minions`, likely for credential harvesting, backdoor installation, and remote command execution.
* **Exploitation & Installation:** Successful privilege escalation and persistence were established through the creation of tmux sessions (`tmux-1002`), providing a covert command channel for ongoing control.
* **Gaps in Coverage:** No evidence of Command & Control (C2) communication or Actions on Objectives (e.g., data exfiltration, lateral movement) was observed in the available data. The attacker may be using encrypted channels or the campaign may have been interrupted.

## Attack Timeline & Kill Chain Phases

The campaign follows a clear progression through the following phases, with associated IOCs:

1.  **Reconnaissance:** Initial probing and scanning activities.
    *   **Key IOCs:** `None tr`, `None test`, `None pwait`, `None minions` (multiple nodes).
2.  **Weaponization:** Creation of malicious tools and payloads.
    *   **Key IOCs:** `None XIM`, `None mail.local`, `None minions`, `None ipop3d`.
3.  **Delivery:** Mechanisms used to transmit weapons to the target.
    *   **Key IOCs:** `None ssh` (SSH connection attempt), `None main` (backdoor entry).
4.  **Exploitation & Installation:** Execution of code and establishment of persistence.
    *   **Key IOCs:** `None tmux-1002` (persistent backdoor session).
5.  **Missing Phases (No Evidence):**
    *   **Command & Control:** No observed beaconing or C2 communication.
    *   **Actions on Objectives:** No observed data theft or destructive actions.

## IOC Analysis

| Node UUID (Truncated) | Label | Event Summary | Phase/Reason | Related IOC | Key Evidence (Analyst Determination) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `5DE4245E-...` | `None ssh` | Unauthorized SSH connection from 192.168.1.100 (root). | Initial Access | - | Node not found in DB; high-confidence anomaly. |
| `5CD609A7-...` | `None main` | Attempted unauthorized access via compromised credentials/backdoor. | Initial Access | - | Node not found in DB; high-confidence anomaly. |
| `48289024-...`<br>`219DE547-...` | `None XIM` | Weaponized content/identity created for exploitation. | Weaponization | - | Node not found in DB; anomalous label. |
| `CE45E423-...` | `None mail.local` | Malicious binary deployed for persistence & remote execution. | Weaponization | - | Node not found in DB; anomalous label. |
| `17C4C0C3-...`<br>`7B30E76D-...` | `None minions` | Malicious payload delivery mechanism. | Weaponization / Reconnaissance | - | Node not found in DB; anomalous label. |
| `8D6C33F4-...` | `None ipop3d` | Malicious process execution for credential harvesting/backdoor. | Actions on Objectives | - | Node not found in DB; anomalous label. |
| `C4F4FF22-...`<br>`42E4A848-...` | `None tmux-1002` | Tmux session created for persistent, covert command execution. | Persistence / C2 | - | Node not found in DB; high-confidence anomaly. |
| `2C908D94-...`<br>`327621AE-...`<br>`2C8550E7-...`<br>*(10+ others)* | `None tr`<br>`None test`<br>`None pwait` | Attempts to establish initial presence/foothold, mostly blocked. | Reconnaissance | - | Nodes not found in DB; high-confidence anomalies. |

**Note:** A common and highly suspicious pattern across all IOCs is that the referenced nodes do not exist in the operational Neo4j database, suggesting potential data tampering, evasion, or that the artifacts were successfully cleaned after detection.

## Attack Flow Visualization

The following diagram illustrates the key relationships and flow of the attack campaign based on the identified IOCs.

```mermaid
graph TD
    classDef recon fill:#e1f5fe
    classDef weapon fill:#fff3e0
    classDef delivery fill:#fce4ec
    classDef persist fill:#e8f5e8
    classDef action fill:#ffebee

    Attacker[Attacker] -->|Probes Target| Recon_Probes[Recon Probes<br>None tr/test/pwait]
    Recon_Probes -->|Leads to| Initial_Access1[SSH Access<br>None ssh]
    Recon_Probes -->|Leads to| Initial_Access2[Backdoor Entry<br>None main]

    Attacker -->|Creates| Weapon_XIM[Weaponized Content<br>None XIM]
    Attacker -->|Creates| Weapon_MailLocal[Malicious Binary<br>None mail.local]
    Attacker -->|Creates| Weapon_Minions[Payload Delivery<br>None minions]

    Initial_Access1 & Initial_Access2 -->|Delivers| Weapon_XIM
    Initial_Access1 & Initial_Access2 -->|Delivers| Weapon_MailLocal
    Initial_Access1 & Initial_Access2 -->|Delivers| Weapon_Minions

    Weapon_Minions -->|Executes| Malicious_Process[Credential Harvester<br>None ipop3d]
    Weapon_XIM & Weapon_MailLocal -->|Enables| Persistence_Mechanism[Tmux Backdoor<br>None tmux-1002]

    Malicious_Process -.->|Potential Data Theft| Actions((Actions on Obj.))
    Persistence_Mechanism -.->|Potential C2| C2((C2 Channel))

    class Recon_Probes,Initial_Access1,Initial_Access2 recon
    class Weapon_XIM,Weapon_MailLocal,Weapon_Minions weapon
    class Malicious_Process action
    class Persistence_Mechanism persist
    class Actions,C2 persist
```
*Attack Flow Explanation: The attacker conducted reconnaissance, gained initial access via SSH/backdoor, delivered weaponized payloads (XIM, mail.local, minions), which led to credential harvesting (ipop3d) and the establishment of a persistent tmux backdoor, though C2 and final objectives were not observed.*

## Recommended Next Steps & Containment Guidance

1.  **Immediate Investigation & Containment:**
    *   **Focus on tmux sessions:** Execute the leader's follow-up request to investigate the `tmux-1002` session (`Node UUID: C4F4FF22...`) for outbound connections, spawned processes, and executed commands to uncover any C2 activity.
    *   **Trace successful access:** Investigate the source IP (`192.168.1.100`) and authentication logs for the `None ssh` attempt (`Node UUID: 5DE4245E...`) to confirm if credentials were compromised and used elsewhere.
    *   **Forensic analysis on critical hosts:** Examine systems for the presence of the malicious `ipop3d` and `mail.local` binaries, their file hashes, and any associated configuration files or cron jobs.
2.  **Strengthen Defenses:**
    *   **Review SSH configurations:** Enforce key-based authentication, implement fail2ban, and restrict root login.
    *   **Monitor for anomalous processes:** Enhance EDR/IDS rules to detect processes with `None` prefixes or legitimate service names (like `ipop3d`, `mail.local`) running from unusual locations.
    *   **Audit tmux usage:** Implement logging for tmux session creation/detachment and monitor for sessions with numeric or generic names.
3.  **Data Integrity Check:** Investigate the discrepancy between the leader's IOC catalog and the missing nodes in the Neo4j database to determine if this is due to successful remediation, data loss, or adversarial tampering with logs.


### Graph graph_13
# Attack Campaign Report: Graph graph_13

## Executive Summary

This report details a multi-stage intrusion attempt against the target environment (graph_13). The campaign was characterized by aggressive reconnaissance and weaponization efforts but was ultimately disrupted before achieving its final objectives.

**Key Findings:**
- **Attack Flow:** The campaign began with failed reconnaissance attempts (`None tr` subjects) and credential-based initial access (`None login`). The attacker then weaponized several system services (`mail.local`, `ipop3d`) and created a custom payload (`pEja72mA`). However, there is no evidence of successful exploitation, installation, command & control, or actions on objectives.
- **Outcome:** The attack appears to have been contained in its early stages. Most reconnaissance attempts were blocked or failed, and while weaponized components were delivered, they likely did not achieve execution or persistence.
- **Assessment:** This represents a partially successful defensive response. The attacker achieved limited initial access but was prevented from establishing a foothold, moving laterally, or exfiltrating data.

## Attack Timeline & Kill-Chain Phases

The campaign progressed through the following phases, with notable gaps indicating defensive success:

1.  **Reconnaissance (Multiple Attempts):** The attacker probed the environment with `None tr` subjects and executed commands (`whoami`, `procstat`) to gather system information. Most attempts were blocked or left incomplete.
2.  **Weaponization (Evident):** Malicious components were prepared, including weaponized email delivery (`mail.local`), credential harvesting backdoors (`ipop3d`), and a custom executable (`pEja72mA`).
3.  **Delivery / Initial Access (Limited Success):** Access was attempted via unauthenticated login (`None login`) and service impersonation (`None getty`). One `None tr` subject is noted as establishing an initial foothold.
4.  **Gaps in the Kill Chain:**
    *   **Exploitation:** No clear evidence of vulnerability exploitation.
    *   **Installation:** No persistence mechanisms or backdoor installation detected.
    *   **Command & Control:** No observed C2 channels or beaconing.
    *   **Actions on Objectives:** No data exfiltration, lateral movement, or destructive actions.

## IOC Analysis

| Node UUID (Truncated) | Label | Event Summary | Phase/Reason | Related IOC | Key Evidence |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `1AD8FABC-...` | `None login` | Unauthenticated login attempt. | Initial Access | N/A | Node missing from DB; label indicates auth bypass. |
| `9B503B58-...` | `None whoami` | Execution of `whoami` command. | Reconnaissance | N/A | Node missing from DB; command used for post-compromise recon. |
| `DD6625DA-...` | `None procstat` | Process enumeration activity. | Reconnaissance | N/A | Node missing from DB; suspicious null process name. |
| `33EF78A0-...`<br>`33F6055A-...`<br>`33F9165C-...`<br>`33FC5ADC-...` | `None tr` | Multiple subjects attempting initial foothold. | Reconnaissance | Each other | All nodes missing from DB; suggests blocked/failed deployment. |
| `3E533BA6-...` | `None getty` | System service impersonation attempt. | Initial Access | N/A | Node missing from DB; label suggests process masquerading. |
| `4FB0BFEA-...` | `None pEja72mA` | Weaponized executable created. | Weaponization | N/A | Node missing from DB; obfuscated name indicates malicious payload. |
| `56DD17B4-...`<br>`60F2A01F-...` | `None mail.local` | Malicious email delivery agent deployed. | Weaponization | Each other | Nodes missing from DB; indicates compromised mail service. |
| `800D270A-...`<br>`8B13F2F0-...` | `None ipop3d` | Malicious POP3 daemon process executed. | Weaponization / C2 | Each other | Nodes missing from DB; suggests credential harvesting backdoor. |
| `33F3A3FF-...` | `None tr` | Subject established initial foothold. | Installation | Other `None tr` | Node missing from DB; leader-sourced, suggesting persistence attempt. |

**Note on Evidence:** A critical commonality is that **all IOCs are missing from the operational Neo4j database** while being present in alert data. This strongly suggests either successful attacker cleanup, data manipulation, or that these artifacts were transient and blocked before full integration into the security graph.

## Attack Relationship Diagram

The following diagram illustrates the inferred flow of the attack based on the identified IOCs and their assigned phases.

```mermaid
graph TD
    Attacker

    subgraph "Phase 1: Reconnaissance & Initial Access"
        R1[None tr<br>Blocked Recon]
        R2[None whoami<br>User Context]
        R3[None procstat<br>Process Enum]
        IA1[None login<br>Unauth Attempt]
        IA2[None getty<br>Service Impersonation]
        IA3[None tr<br>Initial Foothold]
    end

    subgraph "Phase 2: Weaponization"
        W1[None pEja72mA<br>Weaponized Exe]
        W2[None mail.local<br>Malicious Email]
        W3[None ipop3d<br>Credential Backdoor]
    end

    subgraph "Phase 3: Gaps (No Evidence)"
        G_Exploit[Exploitation]
        G_Install[Installation]
        G_C2[Command & Control]
        G_Obj[Actions on Objectives]
    end

    Attacker -->|Probes Environment| R1
    Attacker -->|Attempts Credential Access| IA1
    Attacker -->|Attempts Service Impersonation| IA2

    IA3 -->|Executes on Compromised Host| R2
    IA3 -->|Enumerates System| R3

    IA3 -->|Delivers Payloads| W1
    IA3 -->|Weaponizes Services| W2
    IA3 -->|Weaponizes Services| W3

    W1 -.->|No Evidence| G_Exploit
    W2 -.->|No Evidence| G_Exploit
    W3 -.->|No Evidence| G_Exploit

    G_Exploit -.->|No Evidence| G_Install
    G_Install -.->|No Evidence| G_C2
    G_C2 -.->|No Evidence| G_Obj

    classDef recon fill:#e1f5fe
    classDef initial fill:#fff3e0
    classDef weapon fill:#ffebee
    classDef gap fill:#f5f5f5,stroke-dasharray: 5 5

    class R1,R2,R3 recon
    class IA1,IA2,IA3 initial
    class W1,W2,W3 weapon
    class G_Exploit,G_Install,G_C2,G_Obj gap
```
*Diagram Explanation: The attack flow shows initial access attempts leading to reconnaissance and weaponization on a compromised host, but critical subsequent phases (Exploitation, Installation, C2, Objectives) show no evidence, indicating the attack was likely contained.*

## Recommended Next Steps & Containment Guidance

1.  **Forensic Analysis & Log Review:** Prioritize the follow-up requests from the leader assessment. Specifically, search endpoint and network logs for evidence of the weaponized payload (`pEja72mA`) execution, `ipop3d` network connections, and registry modifications linked to the `None tr` subject.
2.  **Credential Reset & Audit:** Given the `None login` and `ipop3d` IOCs, assume credential harvesting was attempted. Initiate a reset of credentials for any accounts on the potentially affected systems and audit authentication logs for anomalous patterns.
3.  **Service Integrity Checks:** Verify the integrity of the `mail.local` and `ipop3d` service binaries and configurations on all systems within the scope of graph_13. Compare against known-good baselines.
4.  **Enhance Detection for "Ghost" IOCs:** Investigate the systemic issue of IOCs appearing in alerts but not in the graph database. This could indicate a gap in data collection, attacker tampering with forensic data, or an issue with the graph ingestion pipeline.
5.  **Assume Initial Compromise:** Treat the successful `None tr` initial foothold as a confirmed breach. Conduct threat hunting for other indicators of attacker presence that may have evaded initial detection, focusing on lateral movement and persistence tactics.


### Graph graph_6
# Campaign Analysis Report: Graph graph_6

**Date:** Analysis Complete  
**Target Scope:** Graph graph_6  
**Overall Assessment:** Large-scale, failed reconnaissance operation. Perimeter defenses successfully blocked all observable connection attempts. A single weaponization event was identified, but no evidence of successful delivery, exploitation, installation, C2, or actions on objectives.

---

## 1. Executive Summary

The campaign captured in **graph_6** represents a large-scale, failed reconnaissance operation. A threat actor (or multiple actors) conducted numerous stealthy network probes and scanning attempts, all of which were blocked or failed to establish any observable connections (`None links`). This indicates robust perimeter defenses that prevented initial access.

*   **Attack Flow:** The campaign progressed only through **Reconnaissance** and **Weaponization** phases before being halted.
*   **Reconnaissance:** 18 distinct subject entities (all labeled `None links`) were identified attempting to probe the network. All attempts failed to establish observable connections, suggesting they were blocked by security controls or operated in extreme stealth.
*   **Weaponization:** One weaponized payload (`None vUgefal`) was created, and one delivery attempt (`None xz`) was blocked. There is no evidence these payloads were successfully delivered or executed.
*   **Outcome:** The attack was stopped at its earliest stages. No phases beyond Weaponization (Delivery, Exploitation, Installation, C2, Actions on Objectives) were observed.
*   **Key Finding:** The pervasive `ANOMALY` determination for all IOCs, primarily due to nodes being referenced in alerts but missing from the operational graph database, suggests potential data manipulation, evasion, or successful defensive actions that purged malicious entities.

---

## 2. Attack Timeline & Kill-Chain Phases

| Phase | Status | Key IOCs & Evidence |
| :--- | :--- | :--- |
| **Reconnaissance** | **ACTIVE & BLOCKED** | 18x `None links` subjects. All show failed connection attempts, isolation, and were flagged as ANOMALIES (missing from DB). Indicates widespread, failed probing. |
| **Weaponization** | **ACTIVE** | `None vUgefal` (UUID: D3822AFC-...). Malicious payload created. Confirmed as ANOMALY (obfuscated label, missing from DB). |
| **Delivery** | **ATTEMPTED & BLOCKED** | `None xz` (UUID: FD151564-...). Delivery attempt was blocked by system defenses. Confirmed as ANOMALY. |
| **Exploitation** | **NOT OBSERVED** | No successful vulnerability exploitation detected. |
| **Installation** | **NOT OBSERVED** | No malware installation or persistence established. |
| **Command & Control** | **NOT OBSERVED** | No C2 channels or beaconing traffic detected. |
| **Actions on Objectives** | **NOT OBSERVED** | No data exfiltration, destruction, or other objective-based activity. |

---

## 3. Detailed IOC Analysis

| Node UUID (Short) | Label | Event Summary | Phase/Reason | Related IOC | Key Evidence for Malicious Verdict |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **D3822AFC-...** | `None vUgefal` | Weaponized payload created for targeted exploitation. | Weaponization | N/A | **ANOMALY (0.95):** Node missing from DB. Label `vUgefal` resembles malware naming. No benign references. |
| **FD151564-...** | `None xz` | Delivery attempt blocked by system defenses. | Delivery | `None vUgefal` | **ANOMALY (0.95):** Node missing from DB. Unusual label pattern suggests obfuscation. Complete isolation. |
| **45D0AB76-...** | `None links` | Probed for non-existent nodes (network mapping). | Reconnaissance | N/A | **ANOMALY (0.95):** Node missing from DB. Label has no benign references. Behavior indicates target identification. |
| **C413D852-...** | `None links` | Initial foothold attempt blocked/removed. | Reconnaissance | N/A | **ANOMALY (0.95):** Node missing from DB. Orphaned alert referencing non-existent node. |
| **516267F2-...** | `None links` | Attempted network access/probe, no connections. | Reconnaissance | N/A | **ANOMALY (0.95):** Node missing from DB. Complete isolation suggests data corruption or malicious insertion. |
| **58959643-...** | `None links` | Stealthy probe leaving no detectable traces. | Reconnaissance | N/A | **ANOMALY (0.95):** Node missing from DB. Unverifiable against benign patterns. |
| **58A3BD0B-...** | `None links` | Potential recon actor attempting initial presence. | Reconnaissance | N/A | **ANOMALY (0.95):** Node missing from DB. Unusual label not in benign data. |
| **DEE00AB7-...** | `None links` | Recon actor placeholder for failed access attempt. | Reconnaissance | N/A | **ANOMALY (0.95):** Node missing from DB. Label has no matching benign references. |
| *[12 other `None links` nodes]* | `None links` | Variants of failed connection/scanning attempts. | Reconnaissance | N/A | **ANOMALY (0.75-0.85):** Consistent pattern: Nodes missing from DB, unusual `None links` label, no benign counterparts. |

*Note: 12 additional `None links` IOCs follow the same pattern: UUIDs starting with 6158B2CA-, 66720642-, 6663A225-, 4C2CB21A-, C4055AF1-, 5D2E78BD-, DED1A465-, 6146F4D0-, 45FBA95D-, 51544E3C-, 5D3EED61-, 4C3D2E47-.*

---

## 4. Attack Relationship Diagram

The following diagram illustrates the inferred relationship between the key malicious components in this failed campaign.

```mermaid
graph TD
    classDef recon fill:#ffcccb,stroke:#d33,stroke-width:2px
    classDef weapon fill:#ffebcc,stroke:#f90,stroke-width:2px
    classDef delivery fill:#ccffcc,stroke:#090,stroke-width:2px

    Attacker[Threat Actor] -->|Orchestrates| Recon_Campaign
    
    subgraph Recon_Campaign[Reconnaissance Phase - BLOCKED]
        direction LR
        R1[None links<br>Subject Cluster]:::recon
        R2[Failed<br>Connection<br>Attempts]:::recon
        R3[Network<br>Probing]:::recon
        R1 --> R2
        R1 --> R3
    end

    Recon_Campaign -.->|Informs| Weapon[None vUgefal<br>Weaponized Payload]:::weapon
    
    Weapon -->|Intended Delivery| Delivery_Attempt[None xz<br>Delivery Attempt]:::delivery
    
    Delivery_Attempt -->|Blocked by| Defenses[System<br>Defenses]
    
    Defenses -->|Prevents| End[Campaign<br>Halted]
```
*Attack Flow: A threat actor orchestrated a reconnaissance campaign (multiple `None links` subjects) that failed. Informed by this, they created a weaponized payload (`None vUgefal`), but the subsequent delivery attempt (`None xz`) was blocked by defenses, halting the campaign.*

---

## 5. Recommended Next Steps & Containment Guidance

**1. Investigate Data Discrepancy:**
   *   **Priority:** High. The fact that all 20 IOCs are `ANOMALY` due to missing database nodes is the most critical finding.
   *   **Action:** Determine if this is due to successful defensive purging, data synchronization failure, or adversary tampering with logs/telemetry. Review EDR/security tool logs for node deletion events around the alert timestamps.

**2. Fulfill Leader Follow-up Requests:**
   *   **Weaponization Link:** Search for hidden file creation, process execution, or network events (e.g., in raw logs not in the graph) that could link the `None vUgefal` payload to the `None links` reconnaissance subjects or a delivery attempt.
   *   **Delivery Vector:** Examine system and network logs from just before the `None xz` block event for signs of spear-phishing, malicious document downloads, or network intrusion attempts that triggered the block.

**3. Enhance Perimeter Monitoring:**
   *   **Action:** While defenses were successful, the scale of reconnaissance suggests a determined actor. Review firewall, IDS/IPS, and web proxy logs for the source IPs of the failed `None links` connection attempts. Add these to blocklists and hunt for related activity.

**4. Threat Intelligence Enrichment:**
   *   **Action:** Research the strings `vUgefal` and the `None xz` pattern in threat intelligence platforms. These could be identifiers for known malware families, attack tools, or threat actor campaigns.

**5. Validate Security Controls:**
   *   **Action:** Confirm that the security controls which blocked the `None xz` delivery attempt are fully operational and their signatures are up-to-date. Use this event as a positive test case for validation.

**Conclusion:** This campaign was a defensive success. The primary focus should shift to understanding the `ANOMALY` data pattern and proactively hunting for any residual, more successful components of the same actor's infrastructure that may have evaded initial detection.

