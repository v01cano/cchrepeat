## Graph graph_13 – Mail-Service–Centric Intrusion Campaign

---

### 1. Executive Summary

- Adversary activity in **graph_13** focuses on **abuse of mail-related services** (POP3 `ipop3d` and local mail delivery `mail.local`) as ingress, potential exploitation vectors, and covert command channels.
- Initial foothold appears to involve **anomalous authentication (`None login`)** against a local/remote service, followed closely by **lightweight local reconnaissance** via transient processes (`whoami`, multiple `tr`-labelled subjects, and a `procstat`-only process).
- Two **`ipop3d` POP3 daemon IOCs** indicate abuse of a misconfigured POP3 service for **delivery** and likely **exploitation/installation** of a backdoored daemon instance (one being orphaned from normal service-management hierarchy).
- A short‑lived **`getty` IOC** likely represents an abnormal terminal/login handler used as a **transient interactive delivery channel** (backdoor console session) to stage payloads.
- **`mail.local` IOCs** (both missing from the graph backend) are assessed as **email-based Command & Control and exfiltration relays**, where crafted messages/forwarding rules carry commands and stolen data.
- Several anonymous subjects (`pEja72mA`, `XIM`) are only preserved as **confirmed IOCs with no remaining telemetry**, pointing to **post-compromise Actions on Objectives** (mailbox tampering, data access, or exfiltration) whose edges were pruned or never ingested.
- Overall, the campaign illustrates: 
  - **Reconnaissance** → **Exploitation via login and POP3 abuse** → **Installation of backdoored mail daemons** → **Mail-based C2/exfiltration** → **Unobserved but likely data-access objectives**, with substantial **telemetry gaps** around short-lived and pruned nodes.

---

### 2. Timeline by Kill-Chain Phase and Related IOCs

> Note: Many nodes are missing from Neo4j; phase mapping is based on leader assessment, catalog reasons, and investigator narratives.

#### Reconnaissance

- **`None whoami`** – `9B503B58-3F1C-11E8-A5CB-3FA3753A265A`
  - Local command execution to identify current user context; classic early host discovery.
- **`None tr` cluster** – transient text-processing utilities likely used to massage discovery output:
  - `33F3A3FF-3F23-11E8-A5CB-3FA3753A265A` – `tr` used for data inspection/cleanup (recon), node now missing.
  - `33EF78A0-3F23-11E8-A5CB-3FA3753A265A` – short-lived `tr` process, likely combined with other discovery commands.
  - `33F9165C-3F23-11E8-A5CB-3FA3753A265A` – `tr` used to manipulate/filter recon data.
  - `33FC5ADC-3F23-11E8-A5CB-3FA3753A265A` – unresolved recon component (script/scanner) with no surviving edges.
  - `33F6055A-3F23-11E8-A5CB-3FA3753A265A` – IOC with no observable context; phase uncertain in catalog but leader tentatively maps into recon cluster.
- **`None procstat`** – `DD6625DA-3F1C-11E8-A5CB-3FA3753A265A`
  - Only visible via a procstat snapshot; likely short-lived in‑memory recon/staging with no other telemetry.

#### Credential Access / Exploitation of Authentication Surface

- **`None login`** – `1AD8FABC-3DC3-11E8-A5CB-3FA3753A265A`
  - Malformed or anomalous login attempts, probably automated credential stuffing / brute-force; classified as **Exploitation** of an auth service.

#### Delivery (Service Abuse & Transient Footholds)

- **`None ipop3d` (misconfigured POP3 service)** – `800D270A-3F3A-11E8-A5CB-3FA3753A265A`
  - POP3 daemon abused as an **initial access and payload delivery endpoint** (malware via email/POP3 retrieval). Some narratives also frame this as Installation, but primary role in the visible chain is Delivery into the host via POP3.
- **`None getty`** – `3E533BA6-3F23-11E8-A5CB-3FA3753A265A`
  - Short-lived nonstandard `getty` instance likely used to spawn an interactive session or backdoor TTY to **deliver and stage payloads** after login or exploit.

#### Exploitation (Service Compromise)

- **`None ipop3d` (orphaned POP3 daemon)** – `8B13F2F0-3F47-11E8-A5CB-3FA3753A265A`
  - Orphaned ipop3d process suggests **exploitation of the POP3 service**, leading to abnormal, unsupervised daemon used as a foothold.
- **`None login`** – `1AD8FABC-3DC3-11E8-A5CB-3FA3753A265A` (above)
  - Same IOC viewed as concrete **auth-surface exploitation** of guessed/stolen credentials.

#### Installation (Persistence via Mail Daemon Tampering)

- **`None ipop3d` (misconfigured POP3 used for persistence)** – `800D270A-3F3A-11E8-A5CB-3FA3753A265A`
  - Narrative highlights likely **file drops and service configuration changes** post-abuse, implying installation of persistent components.
- **`None ipop3d` (orphaned backdoored daemon)** – `8B13F2F0-3F47-11E8-A5CB-3FA3753A265A`
  - Orphaned ipop3d treated as a **backdoored persistent POP3 service** running outside normal service management.

#### Command & Control (Mail-Based C2 / Exfiltration)

- **`None mail.local`** – `60F2A01F-3ECC-11E8-A5CB-3FA3753A265A`
  - Local mail service repurposed as an **email-based C2 relay**, exchanging crafted messages embedding commands/results.
- **`None mail.local`** – `56DD17B4-3ECC-11E8-A5CB-3FA3753A265A`
  - Same component type, explicitly **covert C2/exfil relay** via automatic forwarding or structured outgoing mail.

#### Actions on Objectives (Post-Compromise Data Access / Mailbox Abuse)

- **`None pEja72mA`** – `4FB0BFEA-3F1C-11E8-A5CB-3FA3753A265A`
  - Previously compromised subject likely performed **data access against mail stores, file shares, or DBs**; all edges now absent.
- **`None XIM`** – `48289024-3E7E-11E8-A5CB-3FA3753A265A`
  - Identity/account likely used for **mailbox manipulation or data access** in late-stage activity; again, no surviving graph context.

---

### 3. IOC Analysis Table

> All IOCs belong to **graph_13**. Many are absent from Neo4j; key evidence is derived from catalog reasons, leader phase assignments, and analyst determinations.

| Node UUID | Label | Event (Short) | Phase / Reason | Related IOC | Key Evidence |
| --- | --- | --- | --- | --- | --- |
| 9B503B58-3F1C-11E8-A5CB-3FA3753A265A | None whoami | `whoami` execution to identify current user | Reconnaissance | Recon cluster (`tr`, procstat) | Classic local discovery; anomalous subject label; missing from Neo4j; no benign analogs. |
| 33F3A3FF-3F23-11E8-A5CB-3FA3753A265A | None tr | Likely `tr` used for early data inspection | Reconnaissance | Other `tr` IOCs | Short-lived, no graph record; label unseen in benign graphs; leader reason = Recon. |
| 33EF78A0-3F23-11E8-A5CB-3FA3753A265A | None tr | Ephemeral `tr` process used in low-footprint recon | Reconnaissance | `whoami`, other recon commands (hyp.) | IOC missing; described as created then removed/hidden; fits short-lived recon helper profile. |
| 33F9165C-3F23-11E8-A5CB-3FA3753A265A | None tr | Transient `tr` process manipulating/filtering data | Reconnaissance | Other `tr` nodes | Confirmed IOC; no graph node; label cluster tied to early recon. |
| 33FC5ADC-3F23-11E8-A5CB-3FA3753A265A | None tr | Short-lived recon component (script/scanner) | Reconnaissance (leader) / Unknown (catalog) | `tr` recon cluster | Confirmed IOC but missing node; cluster-level recon labeling; telemetry gap acknowledged. |
| 33F6055A-3F23-11E8-A5CB-3FA3753A265A | None tr | Unresolved subject, no actions observed | Unknown | None | Node absent; no logs or neighbors; insufficient evidence for phase despite cluster context. |
| DD6625DA-3F1C-11E8-A5CB-3FA3753A265A | None procstat | Procstat-only short-lived process | Reconnaissance | Recon commands around same window (hyp.) | Only seen in procstat; no process tree; pattern consistent with stealthy recon/staging. |
| 1AD8FABC-3DC3-11E8-A5CB-3FA3753A265A | None login | Malformed/anonymous login attempts | Exploitation (auth surface) | Potentially upstream of `getty`/mail abuse | No Neo4j node; unusual label; large volume or anomalous pattern suggests credential stuffing/brute-force. |
| 800D270A-3F3A-11E8-A5CB-3FA3753A265A | None ipop3d | Misconfigured POP3 service used to drop/fetch malware | Delivery + Installation | 8B13F2F0 (backdoored ipop3d) | POP3 daemon abused for initial access; catalog says service then used to install persistence; label absent in benign data. |
| 8B13F2F0-3F47-11E8-A5CB-3FA3753A265A | None ipop3d | Orphaned ipop3d used as backdoored POP3 daemon | Exploitation + Installation | 800D270A | Missing parent; no normal service lineage; indicative of exploited / re-launched service for persistence. |
| 3E533BA6-3F23-11E8-A5CB-3FA3753A265A | None getty | Short-lived getty likely delivering interactive shell | Delivery | Possibly chained from `login` or remote access | Anomalous, non‑benign label; node missing; leader describes as transient foothold/delivery mechanism. |
| 60F2A01F-3ECC-11E8-A5CB-3FA3753A265A | None mail.local | Local mail service used as email-based C2 relay | Command & Control | 56DD17B4 | Absent from Neo4j; label unseen in benign graphs; leader + narratives explicitly state email-based C2. |
| 56DD17B4-3ECC-11E8-A5CB-3FA3753A265A | None mail.local | Local mail service abused for C2 and exfil via forwarding | Command & Control | 60F2A01F | Missing node; structural inconsistency; upstream labeling and narrative detail exfil via outbound mail. |
| 4FB0BFEA-3F1C-11E8-A5CB-3FA3753A265A | None pEja72mA | Previously compromised subject performing post-compromise data access | Actions on Objectives | Possibly related to mail.local/ipop3d window | Confirmed IOC; no graph context; leader calls it likely post-compromise access to mail stores/DBs. |
| 48289024-3E7E-11E8-A5CB-3FA3753A265A | None XIM | XIM-related subject used for business-impacting actions | Actions on Objectives | Possibly identity/mailbox pivot | Missing from Neo4j; anomalous label; leader maps to late-stage mailbox/data tampering. |

---

### 4. Attack Flow Diagram (Mermaid)

```mermaid
graph TD
  classDef recon fill=#fff3cd,stroke=#b58105,stroke-width=1px;
  classDef exploit fill=#f8d7da,stroke=#842029,stroke-width=1px;
  classDef delivery fill=#cfe2ff,stroke=#084298,stroke-width=1px;
  classDef install fill=#e2e3e5,stroke=#41464b,stroke-width=1px;
  classDef c2 fill=#d1e7dd,stroke=#0f5132,stroke-width=1px;
  classDef actions fill=#fce2ff,stroke=#663259,stroke-width=1px;

  Attacker[Attacker]:::exploit
  Login_1AD8FABC[None login<br>1AD8FABC-...]:::exploit
  Getty_3E533B[None getty<br>3E533BA6-...]:::delivery
  Ipop3dA_800D27[None ipop3d<br>800D270A-...]:::delivery
  Ipop3dB_8B13F2F[None ipop3d<br>8B13F2F0-...]:::install
  MailLocalA_60F2A0[None mail.local<br>60F2A01F-...]:::c2
  MailLocalB_56DD17[None mail.local<br>56DD17B4-...]:::c2
  Whoami_9B503B[None whoami<br>9B503B58-...]:::recon
  Tr_33F3A3F[None tr<br>33F3A3FF-...]:::recon
  Procstat_DD66[None procstat<br>DD6625DA-...]:::recon
  PEja_4FB0BF[None pEja72mA<br>4FB0BFEA-...]:::actions
  XIM_4828902[None XIM<br>48289024-...]:::actions

  Attacker -->|Credential probing| Login_1AD8FABC
  Login_1AD8FABC -->|Spawn abnormal TTY| Getty_3E533B
  Attacker -->|Abuse POP3 service| Ipop3dA_800D27
  Ipop3dA_800D27 -->|Exploit POP3 / deploy backdoor| Ipop3dB_8B13F2F
  Ipop3dB_8B13F2F -->|Use mail stack| MailLocalA_60F2A0
  Ipop3dB_8B13F2F -->|Use mail stack| MailLocalB_56DD17
  Getty_3E533B -->|Post-login shell| Whoami_9B503B
  Whoami_9B503B -->|Follow-on recon| Tr_33F3A3F
  Tr_33F3A3F -->|Ephemeral recon| Procstat_DD66
  MailLocalA_60F2A0 -->|Email C2 / exfil| PEja_4FB0BF
  MailLocalB_56DD17 -->|Mailbox abuse / exfil| XIM_4828902
```

**Diagram summary:** The attacker probes authentication and POP3 surfaces, gains interactive access via `getty` and a misconfigured `ipop3d`, then uses a backdoored POP3 daemon and `mail.local` to run mail-based C2 and exfiltration, supported by short-lived recon utilities and ending in opaque post-compromise actions.

---

### 5. Recommended Next Steps / Containment Guidance

#### 5.1 Immediate Containment

1. **Isolate and triage mail/POP3 hosts**
   - Immediately **isolate any hosts running `ipop3d` and `mail.local`** implicated by these IOCs from external networks and from critical internal segments.
   - Stop or firewall **POP3 (TCP/110, 995) and local mail services** on those hosts until triage is complete.

2. **Block suspected C2 mechanisms**
   - Temporarily **block or rate-limit outbound SMTP/IMAP/POP3** from affected hosts except to known-good relays.
   - Add temporary **DLP-style controls** on outbound mail for large attachments, archives, or unusual destinations while the incident is investigated.

3. **Credential protection**
   - Force **password resets and session invalidation** for accounts that may have been targeted by `None login` and used on `getty` or POP3 sessions.
   - Monitor for **new failed-login spikes** post-reset as an indicator of attacker re-attempts.

4. **Quarantine suspect binaries and configs**
   - Snapshot and then **quarantine `ipop3d` binaries and configuration files** (`/usr/sbin/ipop3d`, inetd/xinetd/systemd units, POP3 configs) on affected hosts.
   - Do the same for **getty-related service files** and any nonstandard `getty` units.

#### 5.2 Forensic Investigation Priorities

1. **Rebuild missing context around short-lived recon**
   - Pull **shell histories, audit logs, and EDR process trees** around the times associated with:
     - `None whoami` (9B503B58-...),
     - all `None tr` IOCs (33F3A3FF, 33EF78A0, 33F9165C, 33FC5ADC, 33F6055A),
     - `None procstat` (DD6625DA-...).
   - Objective: identify parent shells, remote sessions (SSH, RDP, etc.), and command sequences (e.g., `whoami`, `id`, `hostname`, `netstat`, `cat /etc/passwd` pipelines).

2. **POP3 exploitation and installation analysis**
   - From mail/POP3 hosts:
     - Collect **mail and POP3 server logs** around suspected windows; identify IPs, usernames, and anomalous commands tied to `None ipop3d` IOCs.
     - Examine **service configs and binary hashes** for ipop3d; look for unexpected modification times, nonstandard paths, or LD_PRELOAD-based injections.
     - Reconstruct **process trees** to identify **child shells or unusual listeners** spawned by ipop3d.

3. **Mail-based C2 and exfiltration investigation**
   - On the `mail.local` system(s):
     - Review **message metadata** and mail logs for:
       - Repeated communication with **rare external domains**.
       - **High-entropy message bodies/attachments** that may contain encoded commands or data.
       - **Auto-forwarding rules** or transport rules sending mail to attacker-controlled destinations.
     - Map internal endpoints that communicate with `mail.local` on a **regular, beacon-like schedule**.

4. **Actions on Objectives reconstruction**
   - For `pEja72mA` (4FB0BFEA-...) and `XIM` (48289024-...):
     - Use their detection timestamps to query **file-access logs, DB audit logs, and mail store access logs**.
     - Hunt for **bulk data reads, mailbox exports, unusual SQL queries, or file share access** aligning with those times.
     - Correlate with **outbound network logs** (proxy, firewall) to identify potential large data transfers.

5. **Data integrity and ingestion validation**
   - Numerous IOCs do not exist in Neo4j despite being referenced in alerts; this is a risk for blind spots.
   - Validate **graph ingestion pipelines and retention policies** to ensure malicious nodes are not being dropped or pruned prematurely.
   - Run integrity checks for **time ranges with suspiciously low event volume** around IOC timestamps.

#### 5.3 Hardening & Long-Term Mitigation

1. **Mail and POP3 service hardening**
   - **Disable legacy POP3** (`ipop3d`) if not strictly required; prefer secure, audited mail access protocols.
   - Enforce **strong authentication (MFA)** and **TLS-only** access for any remaining POP3/IMAP services.
   - Regularly patch mail and POP3 daemons; cross-check against **known CVEs** affecting ipop3d in your distribution.

2. **Authentication and login protections**
   - Implement **lockout and throttling** for failed logins to reduce brute-force/credential stuffing impact.
   - Deploy anomaly detection for **“None”/anonymous-style login records** or malformed auth payloads.

3. **Monitoring for mail-based C2 patterns**
   - Add detections for:
     - **High-entropy or heavily encoded content** in internal mail flows.
     - **Unusual forwarding rules** from sensitive mailboxes.
     - Hosts or processes sending mail **without user interaction** (e.g., non-mailserver endpoints running SMTP clients).

4. **Process-tree and ephemeral activity monitoring**
   - Ensure EDR/telemetry captures **short-lived processes**, including utilities like `whoami`, `tr`, etc., with full parent/child context.
   - Add alerts for **orphaned daemons** (e.g., `ipop3d`, `getty`) that are not children of expected service managers (systemd/init).

5. **Incident-wide scoping**
   - Use all IOCs (UUIDs, labels, POP3/mail domains, attacker IPs, attachment hashes, and suspicious domains) to search:
     - Across **other graphs/tenants**.
     - In **SIEM, NDR, and EDR** for recurrence.
   - Objective: determine whether this is a **single-host compromise** or part of a wider **mail-infrastructure–targeting campaign**.

---

This report should be used as a pivot map: each IOC and phase points to targeted log types and hosts where the missing parts of the campaign can be reconstructed and eradicated.