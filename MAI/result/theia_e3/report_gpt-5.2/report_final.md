# Final Attack Summary

## IOC Catalog

| Graph | Node UUID | Label | Attack Story | Suggested Defense |
| --- | --- | --- | --- | --- |
| graph_12 | 7F000001-CFA9-7F00-0001-160000000040 | 127.0.0.1:43471->127.0.0.1:22 | A local process initiated an SSH connection over loopback (127.0.0.1:43471 -> 127.0.0.1:22), consistent with a hidden local tunnel or backdoor-style control channel. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | 7D18A12C-0000-0000-0000-000000000020 | /home/admin/clean (deleted) | /home/admin/clean (later deleted) opened /root/Documents and transmitted data over HTTP to 161.116.88.72:80 (from 128.55.12.110:45226), consistent with document collection and exfiltration. | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_10 | 78188B2C-0000-0000-0000-000000000020 | /home/admin/clean (deleted) | Deleted binary/process '/home/admin/clean' initiated an outbound HTTP connection to 161.116.88.72:80 from 128.55.12.110:45226. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | 7F18A52C-0000-0000-0000-000000000020 | /home/admin/clean (deleted) | Deleted executable /home/admin/clean initiated an outbound connection from 128.55.12.110:45226 to 161.116.88.72:80 (HTTP), indicating active C2 or data transfer. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | 1B20AF30-0000-0000-0000-000000000020 | /home/admin/profile (deleted) | A deleted subject (/home/admin/profile) accessed /var/log and sent network traffic to 161.116.88.72:80, consistent with post-activity log inspection/cleanup and external communications from an ephemeral process context. | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_10 | 79188C2C-0000-0000-0000-000000000020 | /home/admin/clean (deleted) | Deleted executable `/home/admin/clean` accessed `/root` and initiated an outbound HTTP connection to 161.116.88.72:80 (netflow 128.55.12.110:45226->161.116.88.72:80). | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | FB1F9E30-0000-0000-0000-000000000020 | /home/admin/profile | Executed /home/admin/profile, forked multiple child processes, and established HTTP communication to 161.116.88.72:80 while accessing /dev/urandom (likely for session keys/identifiers). | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | 8318AC2C-0000-0000-0000-000000000020 | /home/admin/clean (deleted) | Deleted process '/home/admin/clean' accessed /etc and sent outbound traffic to 161.116.88.72:80 from 128.55.12.110:45226. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | 32220A33-0000-0000-0000-000000000020 | /home/admin/profile (deleted) | Deleted /home/admin/profile process cloned itself/another subject and sent outbound traffic to 161.116.88.72:80 from 128.55.12.110:45668, suggesting C2 beacons or data exfil over HTTP followed by artifact removal. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | B73501B6-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | Executed /etc/firefox/native-messaging-hosts/gtcache (via /bin/dash), performed light host recon (CPU online state), and received HTTP traffic from 146.153.68.151:80. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_12 | B43501B6-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/pass_mgr | Native-messaging host binary `/etc/firefox/native-messaging-hosts/pass_mgr` executed and spawned `/bin/dash` processes, indicating browser-assisted execution of a local payload. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_12 | C1357AB6-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | A process masquerading as a Firefox native-messaging host at /etc/firefox/native-messaging-hosts/gtcache spawned /bin/dash and generated outbound HTTP traffic to 146.153.68.151:80. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | ED35A9B7-0200-0000-0000-000000000020 | /home/admin/profile (deleted) | Deleted /home/admin/profile process read/wrote unusual files under /var/log and sent HTTP traffic to 161.116.88.72:80 after cloning, consistent with a malicious process performing log manipulation and C2 communication. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | F135CDB7-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | Native-messaging host artifact at /etc/firefox/native-messaging-hosts/gtcache initiated an outbound HTTP connection to 146.153.68.151:80, likely as a persistence-backed C2 channel. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | D037D3BA-0200-0000-0000-000000000020 | /home/admin/profile (deleted) | Cloned execution of /home/admin/profile read /etc/passwd and sent the collected data to external host 161.116.88.72:80 over HTTP. | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_13 | BD125E13-0400-0000-0000-000000000020 | /usr/bin/sudo | /usr/bin/sudo executed /sbin/sysctl to change kernel writeback behavior by writing to /proc/sys/vm/dirty_ratio, likely to optimize/accelerate high-volume disk writes for subsequent malicious activity. | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_10 | D618C22D-0000-0000-0000-000000000020 | /home/admin/clean (deleted) | A subject executing as /home/admin/clean (later deleted) cloned itself and accessed /usr/share, consistent with a staged tool that ran then removed its on-disk footprint. | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_10 | CD186B2D-0000-0000-0000-000000000020 | /home/admin/clean (deleted) | Deleted process /home/admin/clean initiated an outbound connection (sendto) from 128.55.12.110:45226 to 161.116.88.72:80 and then spawned/cloned another process. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | 7E18A32C-0000-0000-0000-000000000020 | /home/admin/clean (deleted) | Deleted process/artifact "/home/admin/clean" initiated outbound HTTP traffic to 161.116.88.72:80 from 128.55.12.110:45226, consistent with a C2 beacon or exfil channel followed by cleanup. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | 1A20AE30-0000-0000-0000-000000000020 | /home/admin/profile (deleted) | Deleted the admin user’s profile while maintaining outbound HTTP communication to 161.116.88.72:80. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 0836A1B8-0200-0000-0000-000000000020 | /home/admin/profile (deleted) | A deleted admin-owned process (/home/admin/profile) performed outbound network communication to 161.116.88.72:80 and was spawned/cloned from another /home/admin/profile subject, consistent with attacker activity attempting to hide execution and maintain continuity. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_12 | 0A36B3B8-0200-0000-0000-000000000020 | /home/admin/profile (deleted) | A (now-deleted) /home/admin/profile subject initiated an outbound HTTP connection to 161.116.88.72:80 and performed a clone operation of itself, consistent with execution from a transient/cleaned-up process while communicating externally. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | C337B3BA-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | Process associated with /etc/firefox/native-messaging-hosts/gtcache initiated outbound HTTP communication to 146.153.68.151:80 (from 128.55.12.110:49721), consistent with a browser-native-messaging backdoor phoning home. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | A1377EBA-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | A suspicious Firefox native-messaging host entry named 'gtcache' executed via /bin/dash, accessed /tmp, and initiated an outbound HTTP connection to 146.153.68.151:80. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 4036C6B8-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | Native messaging host component 'gtcache' executed from /etc/firefox/native-messaging-hosts and spawned /bin/dash, accessed /tmp, and initiated outbound HTTP traffic to 146.153.68.151:80. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_12 | CB37BFBA-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | Established a Firefox Native Messaging Host entry at /etc/firefox/native-messaging-hosts/gtcache and used it to spawn /bin/dash and contact 146.153.68.151:80. | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | 223838BC-0200-0000-0000-000000000020 | /home/admin/profile (deleted) | Deleted process /home/admin/profile initiated an outbound HTTP connection to 161.116.88.72:80 and wrote to /var/log/mail, consistent with a stealthy C2-beaconing process modifying local artifacts. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | D237D6BA-0200-0000-0000-000000000020 | /home/admin/profile (deleted) | A deleted executable/session (/home/admin/profile) opened log directories and sent outbound HTTP traffic to 161.116.88.72:80, consistent with running a transient payload and cleaning up evidence. | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_12 | 462B712B-0300-0000-0000-000000000020 | /home/admin/qt-opensource-linux-x64-5.10.1.run | The executable /home/admin/qt-opensource-linux-x64-5.10.1.run initiated an outbound network connection (EVENT_CONNECT) to an unspecified remote destination (netflow::LOCAL:0->NA:0), consistent with a trojanized installer establishing C2 or downloading follow-on payloads. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | D0187D2D-0000-0000-0000-000000000020 | /home/admin/clean (deleted) | Deleted executable '/home/admin/clean' initiated an outbound HTTP connection to 161.116.88.72:80 (from 128.55.12.110:45226), consistent with C2 beaconing or data exfiltration followed by cleanup. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | 32142B1F-0000-0000-0000-000000000020 | /home/admin/Downloads/firefox/crashreporter | Masqueraded 'crashreporter' executed from /home/admin/Downloads/firefox and performed sendmsg/recvmsg activity associated with a netflow connection, then cloned to create a new process. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | 8018A52C-0000-0000-0000-000000000020 | /home/admin/clean (deleted) | Process /home/admin/clean (deleted) cloned itself, accessed filesystem root (/), and sent outbound traffic to 161.116.88.72:80 from 128.55.12.110:45226. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | 8718032D-0000-0000-0000-000000000020 | /home/admin/clean (deleted) | Deleted process /home/admin/clean initiated outbound HTTP communication (128.55.12.110:45226 -> 161.116.88.72:80) and performed a clone action consistent with process replication/evasion. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | EC13141F-0000-0000-0000-000000000020 | /home/admin/Downloads/firefox/crashreporter | A binary named '/home/admin/Downloads/firefox/crashreporter' executed and cloned a child process, then exchanged messages over a netflow session to an unresolved external endpoint (LOCAL:0->NA:0). | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_10 | 7B18A02C-0000-0000-0000-000000000020 | /home/admin/clean (deleted) | Deleted subject “/home/admin/clean” initiated an outbound network send (HTTP/80) from 128.55.12.110:45226 to 161.116.88.72:80, consistent with C2 communications and subsequent cleanup/anti-forensics. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | 5818FF2A-0000-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | Suspicious binary masquerading as Firefox read /etc/passwd and /etc/group and initiated an outbound HTTP connection to 146.153.68.151:80. | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_10 | 8118AB2C-0000-0000-0000-000000000020 | /home/admin/clean (deleted) | Deleted executable /home/admin/clean initiated an outbound HTTP connection (128.55.12.110:45226 -> 161.116.88.72:80), consistent with C2 or data exfiltration. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | FC1F9E30-0000-0000-0000-000000000020 | /home/admin/profile | Process /home/admin/profile cloned, read /sys/devices/system/cpu/online to fingerprint the system, then received data over HTTP from 161.116.88.72:80. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | 6918A92B-0000-0000-0000-000000000020 | /home/admin/clean | Process /home/admin/clean clones, reads /sys/devices/system/cpu/online to profile the host, and is associated with receiving HTTP traffic from 161.116.88.72:80. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_10 | 26200C31-0000-0000-0000-000000000020 | /home/admin/profile (deleted) | Deleted executable /home/admin/profile wrote to /var/log/xdev and sent HTTP traffic to 161.116.88.72:80. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | 84169128-0000-0000-0000-000000000020 | /home/admin/Downloads/firefox/crashreporter | Executed a Firefox-named binary from a user Downloads path and spawned a cloned process, indicating likely masquerading or trojanized crash reporter activity with IPC/network interaction. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_10 | D518C12D-0000-0000-0000-000000000020 | /home/admin/clean (deleted) | Deleted binary/process /home/admin/clean opened an outbound HTTP connection to 161.116.88.72:80 (from 128.55.12.110:45226), indicating C2-like network activity. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | A513041F-0000-0000-0000-000000000020 | /home/admin/Downloads/firefox/crashreporter | Executed /home/admin/Downloads/firefox/crashreporter, which cloned itself and exchanged messages tied to a netflow channel (LOCAL:0->NA:0), indicating coordinated execution and likely C2-style IPC/network interaction from a masqueraded binary. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | D1187E2D-0000-0000-0000-000000000020 | /home/admin/clean (deleted) | Deleted executable /home/admin/clean initiated outbound HTTP traffic to 161.116.88.72:80 and performed process cloning while accessing /usr. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | CE186C2D-0000-0000-0000-000000000020 | /home/admin/clean (deleted) | Deleted process /home/admin/clean opened the filesystem root and sent outbound traffic from 128.55.12.110:45226 to 161.116.88.72:80. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | 6D18C82B-0000-0000-0000-000000000020 | /home/admin/clean (deleted) | Deleted process `/home/admin/clean` read `/etc/passwd` and sent data to 161.116.88.72:80 over HTTP. | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_10 | 2F142B1F-0000-0000-0000-000000000020 | /home/admin/Downloads/firefox/crashreporter | crashreporter (spawned from a Firefox binary in Downloads) reads /var/lib/dbus/machine-id and initiates local network send/connect activity, consistent with host fingerprinting and outbound communications from a trojanized browser bundle. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | 6818A92B-0000-0000-0000-000000000020 | /home/admin/clean | Executed /home/admin/clean, forked into many processes, and established outbound HTTP traffic to 161.116.88.72:80 with bidirectional send/receive. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | A213041F-0000-0000-0000-000000000020 | /home/admin/Downloads/firefox/crashreporter | crashreporter spawned by a user-space Firefox binary fingerprinted the host (machine-id, CPU online state) and initiated network communication via sockets. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | E913141F-0000-0000-0000-000000000020 | /home/admin/Downloads/firefox/crashreporter | Execution of /home/admin/Downloads/firefox/crashreporter which reads host identifiers (/var/lib/dbus/machine-id, /sys/devices/system/cpu/online), forks additional instances, and performs network connect/send operations. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 03000000-95CA-0C00-0000-000000000000 | /proc/13776/task | A process associated with /proc/13776/task accessed Firefox’s Native Messaging host entry (/etc/firefox/native-messaging-hosts/gtcache), consistent with installing/using a malicious native messaging host for persistence and browser data access. | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_12 | BD353EB6-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | Process masquerading as a Firefox native messaging host (/etc/firefox/native-messaging-hosts/gtcache) reads /etc/passwd and numerous /proc/* files for system/process discovery and sends outbound HTTP traffic to 146.153.68.151:80. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_10 | 29202531-0000-0000-0000-000000000020 | /home/admin/profile (deleted) | Deleted process /home/admin/profile read /etc/passwd and sent outbound traffic to 161.116.88.72:80. | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_12 | 7135AAB4-0200-0000-0000-000000000020 | /home/admin/profile (deleted) | A (now-deleted) subject at /home/admin/profile initiated an outbound HTTP connection from 128.55.12.110:45668 to 161.116.88.72:80 and shows a clone event, suggesting a short-lived process used for external communication and evasion. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | BC353DB6-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | Masqueraded Firefox native-messaging host (/etc/firefox/native-messaging-hosts/gtcache) read /etc/passwd and sent outbound HTTP traffic to 146.153.68.151:80. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | C6359FB6-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | Created/used a Firefox Native Messaging host entry at /etc/firefox/native-messaging-hosts/gtcache and used it to spawn /bin/dash which initiated an outbound HTTP connection to 146.153.68.151:80. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | C43590B6-0200-0000-0000-000000000020 | /home/admin/profile (deleted) | Deleted /home/admin/profile-associated subject initiated outbound HTTP traffic (128.55.12.110:45668 -> 161.116.88.72:80) and performed a clone action, consistent with staged execution followed by cleanup and possible C2/exfil. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | C835BAB6-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | Process associated with Firefox native-messaging host path (/etc/firefox/native-messaging-hosts/gtcache) initiated outbound network sendto to 146.153.68.151:80, consistent with a malicious browser-extension/native-host C2 channel. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | C735BAB6-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | A suspicious Firefox Native Messaging host entry (/etc/firefox/native-messaging-hosts/gtcache) executed/was leveraged to initiate outbound HTTP communication to 146.153.68.151:80 and is associated with shell-based process cloning (/bin/dash -> EVENT_CLONE). | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_12 | C2357BB6-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | Masqueraded Firefox native-messaging host "gtcache" (spawned via /bin/dash) enumerated local accounts (/etc/passwd, /etc/group), touched /var/log, then sent outbound traffic to 146.153.68.151:80. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | C935BBB6-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | Created/used a suspicious Firefox native-messaging-host entry at /etc/firefox/native-messaging-hosts/gtcache and performed outbound HTTP communication to 146.153.68.151:80, consistent with persistence + C2 staging. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | EB3597B7-0200-0000-0000-000000000020 | /home/admin/profile (deleted) | Deleted/terminated subject "/home/admin/profile" after initiating outbound HTTP traffic to 161.116.88.72:80, consistent with post-action cleanup. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_12 | EC3598B7-0200-0000-0000-000000000020 | /home/admin/profile (deleted) | Deleted process context “/home/admin/profile” opened /var/log and sent outbound HTTP traffic to 161.116.88.72:80, consistent with log-tampering plus C2/exfil activity. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | B63501B6-0200-0000-0000-000000000020 | /bin/dash | /bin/dash executed and immediately cloned/exec'd /etc/firefox/native-messaging-hosts/pass_mgr while opening /dev/null (likely to redirect output for stealth). | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_12 | 0100D00F-A84B-1E00-0000-000049134A16 | /var/log/wdev | A deleted subject process wrote to /var/log/wdev, suggesting attacker-controlled logging/output used to hide activity or persist operator data under a log-like path. | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_12 | 80370C6E-64B2-A174-5848-500000000040 | 128.55.12.110:45668->161.116.88.72:80 | HTTP network flow from 128.55.12.110:45668 to 161.116.88.72:80 is repeatedly driven by execution of /home/admin/profile, indicating a C2-style beacon or tasking channel over port 80. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | EE35ABB7-0200-0000-0000-000000000020 | /home/admin/profile (deleted) | A suspicious subject (/home/admin/profile, later deleted) opened /var/log and initiated an outbound HTTP connection to 161.116.88.72:80, suggesting log access and potential staging/command traffic before deletion to evade investigation. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | CA35BBB6-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | Native-messaging-host-like component "gtcache" sent outbound traffic to 146.153.68.151:80 and interacted with local SSH (127.0.0.1:22), consistent with a persistence-backed C2 channel and access maintenance. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | F235D6B7-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | Process tied to /etc/firefox/native-messaging-hosts/gtcache sent outbound HTTP traffic to 146.153.68.151:80 from 128.55.12.110:49721. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 033690B8-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | A process associated with a Firefox native-messaging host path (/etc/firefox/native-messaging-hosts/gtcache) sent network traffic to 146.153.68.151:80, indicating likely C2/beaconing via a browser-extension/native host mechanism. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | FB1F9E30-0000-0000-0000-000000000020 | /home/admin/profile | See graph-specific section | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | 07369EB8-0200-0000-0000-000000000020 | /home/admin/profile (deleted) | A deleted subject (/home/admin/profile) initiated an outbound HTTP connection to 161.116.88.72:80 and performed a clone of itself (/home/admin/profile -> EVENT_CLONE), consistent with staging/copying and subsequent cleanup. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 03000000-5AD4-0C00-0000-000000000000 | /proc/14228/maps | A Python2.7 process associated with a Firefox native-messaging host (gtcache) opened and read /proc/14228/maps to enumerate another process’s memory mappings. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_12 | 01368CB8-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | A suspicious Firefox Native Messaging Host entry (/etc/firefox/native-messaging-hosts/gtcache) executed via /bin/dash, accessed logs, and initiated outbound HTTP traffic to 146.153.68.151:80. | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | 043694B8-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | A process associated with the Firefox native-messaging host path (/etc/firefox/native-messaging-hosts/gtcache) spawned /bin/dash, accessed /var/log, and initiated an outbound HTTP connection to 146.153.68.151:80. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 3536B9B8-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | A suspicious Firefox native-messaging-host entry (/etc/firefox/native-messaging-hosts/gtcache) executed a /bin/dash child process and initiated outbound HTTP traffic to 146.153.68.151:80, consistent with native-host abuse for C2. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | F335D6B7-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | Process associated with /etc/firefox/native-messaging-hosts/gtcache performed outbound HTTP communication and wrote to a suspicious /dev/* path, consistent with a native-messaging-based persistence implant with C2 activity. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 0100D00F-1D12-1E00-0000-00009F8F0C12 | /var/log/xdev | See graph-specific section | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | 9F376ABA-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | A process identified as /etc/firefox/native-messaging-hosts/gtcache initiated outbound HTTP communication to 146.153.68.151:80, consistent with a malicious native-messaging host used for persistent C2. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 3F36C5B8-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | A process associated with /etc/firefox/native-messaging-hosts/gtcache initiated outbound network communication (sendto) to 146.153.68.151:80, consistent with a malicious native-messaging host enabling persistent C2 via the browser. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | CA37B9BA-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | A suspicious Firefox native-messaging-host-like subject (/etc/firefox/native-messaging-hosts/gtcache) spawned a shell (/bin/dash), interacted with /tmp, and sent outbound HTTP traffic to 146.153.68.151:80. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 7837F1B9-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | Suspicious native-messaging host component "gtcache" executed from /etc/firefox/native-messaging-hosts, performed process/memory inspection via /proc, connected to local SSH, and sent traffic to an external HTTP endpoint. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 5336F2B8-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | Abused a Firefox native-messaging host path (gtcache) to run /bin/dash, drop /tmp/memtrace.so, and beacon to 146.153.68.151:80. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_12 | 8F3745BA-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | Registered/used a Firefox native-messaging host entry at /etc/firefox/native-messaging-hosts/gtcache to enable persistent browser-to-local process execution and outbound communication. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_12 | D137D4BA-0200-0000-0000-000000000020 | /home/admin/profile (deleted) | A deleted subject/process associated with /home/admin/profile cloned itself and initiated an outbound HTTP connection to 161.116.88.72:80, consistent with execution plus attempted trace removal. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | CD37C5BA-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | Masqueraded Firefox native-messaging host “gtcache” executed via /bin/dash, touched /tmp, and sent outbound HTTP traffic to 146.153.68.151:80. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 55361BB9-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | A suspicious Firefox native-messaging host entry (/etc/firefox/native-messaging-hosts/gtcache) executed via /bin/dash and initiated an outbound HTTP connection to 146.153.68.151:80. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | CE37C9BA-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | Created/used a file at /etc/firefox/native-messaging-hosts/gtcache as a Firefox Native Messaging host artifact, then spawned /bin/dash and initiated outbound HTTP traffic to 146.153.68.151:80. | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | 7737F1B9-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | Process at /etc/firefox/native-messaging-hosts/gtcache sent outbound traffic to 146.153.68.151:80 (from 128.55.12.110:49721), indicating possible C2 over HTTP. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 56361CB9-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | A process associated with /etc/firefox/native-messaging-hosts/gtcache performed network egress to 146.153.68.151:80 and interacted with a suspicious in-memory/temporary shared object (/tmp/memtrace.so), consistent with a malicious Firefox native-messaging host used for persistence and C2. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 03000000-98CA-0C00-0000-000000000000 | /proc/13776/maps | Processes /etc/firefox/native-messaging-hosts/gtcache and /usr/bin/python2.7 opened and read /proc/13776/maps to enumerate the target process's memory mappings. | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | 23383FBC-0200-0000-0000-000000000020 | /home/admin/profile (deleted) | Deleted or removed the subject/executable at /home/admin/profile after activity, consistent with cleanup to hinder investigation. | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | 903745BA-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | Process associated with /etc/firefox/native-messaging-hosts/gtcache accessed another process’s memory maps (via /proc/14204/maps), loaded a suspicious /tmp/memtrace.so, and communicated outbound over HTTP—consistent with a malicious Firefox native-messaging host used for data theft/persistence. | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_12 | C437B3BA-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | Process tied to /etc/firefox/native-messaging-hosts/gtcache interacted with memory-tracing artifacts and performed outbound HTTP plus local SSH activity, consistent with a malicious Firefox Native Messaging host used for persistence and C2/data handling. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 1D38E3BB-0200-0000-0000-000000000020 | /home/admin/profile (deleted) | Deleted process `/home/admin/profile` opened `/var/log`, cloned another `/home/admin/profile` subject, and sent outbound HTTP traffic to 161.116.88.72:80. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 55387DBE-0200-0000-0000-000000000020 | /home/admin/profile (deleted) | Deleted subject /home/admin/profile initiated an outbound HTTP connection (128.55.12.110:45668 -> 161.116.88.72:80), suggesting C2 beacons/data egress followed by process cloning for persistence/evasion. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 273847BC-0200-0000-0000-000000000020 | /home/admin/profile (deleted) | Deleted subject /home/admin/profile wrote to /dev/glx_alsa_675 and sent HTTP traffic from 128.55.12.110:45668 to 161.116.88.72:80, consistent with covert staging and external C2 communication. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 54387BBE-0200-0000-0000-000000000020 | /home/admin/profile (deleted) | Deleted process /home/admin/profile initiated an outbound HTTP connection to 161.116.88.72:80 and accessed /var/log, consistent with a tampered/masquerading user-land implant attempting C2 and covering tracks. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 4D38FABD-0200-0000-0000-000000000020 | /var/log/mail | A process running under the /var/log/mail subject context cloned itself and executed /bin/uname to enumerate host OS/kernel details, while loading libc via ld.so cache. | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | 482B712B-0300-0000-0000-000000000020 | /home/admin/qt-opensource-linux-x64-5.10.1.run | Executed /home/admin/qt-opensource-linux-x64-5.10.1.run, which spawned a bash process, read /var/lib/dbus/machine-id for host identification, and initiated socket communications (connect/send) indicative of command-and-control or downloader behavior. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 452B712B-0300-0000-0000-000000000020 | /home/admin/qt-opensource-linux-x64-5.10.1.run | Executed /home/admin/qt-opensource-linux-x64-5.10.1.run from /bin/bash, performed CPU availability check via /sys/devices/system/cpu/online, and received data over a local netflow socket/IPC channel. | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_10 | 4E18B22A-0000-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | A suspicious Firefox binary executed from /home/admin/Downloads/firefox/firefox spawned multiple child processes, read entropy from /dev/urandom, and initiated outbound HTTP traffic to 146.153.68.151:80. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_13 | 2D492FDA-0300-0000-0000-000000000020 | /usr/bin/sudo | /usr/bin/sudo was used to run /sbin/sysctl and write to /proc/sys/vm/dirty_ratio (kernel tuning), indicating privileged system configuration change. | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_10 | 0100D00F-0100-0A00-0000-0000486B1212 | /root | A suspicious (later-deleted) process opened the /root directory, indicating attempted access to root-owned data or preparation for privileged persistence. | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_12 | B53501B6-0200-0000-0000-000000000020 | /bin/dash | /bin/dash spawned/exec'd a suspicious native-messaging-hosts program (gtcache) and established outbound HTTP traffic to 146.153.68.151:80. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 0100D00F-1425-1E00-0000-000048F78F1C | /var/log | Multiple suspicious processes (bash, a Firefox native-messaging host entry, and a deleted admin profile) opened /var/log, consistent with log inspection or tampering to hide activity. | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_10 | 80370C6E-42AD-9299-4497-500000000040 | 128.55.12.110:44354->146.153.68.151:80 | A binary at /home/admin/Downloads/firefox/firefox initiated and used an outbound HTTP connection from 128.55.12.110:44354 to 146.153.68.151:80 (connect + send/receive), indicative of C2 or staged download activity. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 03000000-31BF-0C00-0000-000000000000 | /proc/1226/maps | A Python 2.7 process opened and read /proc/1226/maps to enumerate another process’s memory mappings (likely for inspection, injection targeting, or credential theft). | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | 0100D00F-5FC5-0600-0000-00008441BC36 | /home/admin/.qt-opensource-linux-x64-5.10.1.run.XhFAC2 | A hidden Qt installer-lookalike file (/home/admin/.qt-opensource-linux-x64-5.10.1.run.XhFAC2) was written via rsync and then repeatedly opened/read and executed by /bin/bash, indicating staged payload execution. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 80370C6E-39C2-9299-4497-500000000040 | 128.55.12.110:49721->146.153.68.151:80 | A suspicious Firefox native-messaging host (gtcache) and /bin/dash generated repeated outbound HTTP traffic from 128.55.12.110:49721 to 146.153.68.151:80, consistent with malware-controlled beaconing or tasking over cleartext web. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | FC1F9E30-0000-0000-0000-000000000020 | /home/admin/profile | See graph-specific section | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_10 | 80370C6E-AAB0-A174-5848-500000000040 | 128.55.12.110:45226->161.116.88.72:80 | /home/admin/clean established an outbound HTTP connection to 161.116.88.72:80 and exchanged data (send/recv), consistent with C2 communications over TCP/80. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | 80370C6E-64B2-A174-5848-500000000040 | 128.55.12.110:45668->161.116.88.72:80 | Process /home/admin/profile opened and used an outbound HTTP (TCP/80) session from 128.55.12.110:45668 to 161.116.88.72:80, sending data and receiving responses consistent with C2 communications and/or exfiltration over HTTP. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | 0100D00F-1D12-1E00-0000-00009F8F0C12 | /var/log/xdev | Deleted executable /home/admin/profile opened and wrote data into /var/log/xdev, creating/modifying a stealthy log-like file likely used for attacker state, configuration, or staging as part of installation. | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_13 | 6A21ED22-0400-0000-0000-000000000020 | /usr/bin/sudo | /usr/bin/sudo was spawned from an interactive /bin/bash (TTY /dev/pts/2) and used to execute /sbin/sysctl, performing privileged writes to /proc/sys/vm/dirty_ratio to change a kernel VM tunable. | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_13 | 670B4F0D-0400-0000-0000-000000000020 | /usr/bin/sudo | /usr/bin/sudo (spawned by /bin/bash) executed /sbin/sysctl and wrote to /proc/sys/vm/dirty_ratio via an interactive TTY (/dev/pts/2), changing a kernel VM parameter under elevated privileges. | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | 05000000-1F32-0000-0000-000000000000 | /dev/glx_alsa_675 | /usr/bin/fluxbox repeatedly opened, read from, and wrote to a suspicious pseudo-device path (/dev/glx_alsa_675), consistent with covert staging/IPC or data buffering under a device-like filename. | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_12 | 7F000001-9DA8-7F00-0001-160000000040 | 127.0.0.1:43165->127.0.0.1:22 | Local process initiated an SSH connection from 127.0.0.1:43165 to 127.0.0.1:22, likely to set up a loopback SSH tunnel or broker access through the local sshd. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 0100D00F-A84B-1E00-0000-00008C1CB31C | /var/log/mail | A process executed directly from /var/log/mail, indicating a disguised payload run from a log-path, with adjacent activity suggesting manipulation of a deleted admin profile context. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 03000000-C6CE-0C00-0000-000000000000 | /proc/14204/maps | python2.7 (and a Firefox native-messaging host at /etc/firefox/native-messaging-hosts/gtcache) opened and read /proc/14204/maps to inspect the memory mappings of PID 14204. | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | 7F000001-85AA-7F00-0001-160000000040 | 127.0.0.1:43653->127.0.0.1:22 | Local process established an SSH session on 127.0.0.1:22 (loopback), consistent with SSH port-forwarding/tunneling or a local pivot channel. | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | 03000000-C3CE-0C00-0000-000000000000 | /proc/14204/task | Opened /proc/14204/task to enumerate thread/task information for PID 14204, consistent with local process discovery in support of further manipulation or evasion. | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | 03000000-57D4-0C00-0000-000000000000 | /proc/14228/task | A process accessed /proc/14228/task while also opening /etc/firefox/native-messaging-hosts/gtcache, consistent with inspecting process threads and enumerating/validating a Firefox native-messaging host configuration used for browser integration/persistence. | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_10 | 0100D00F-5EC5-0600-0000-0000697C471C | /home/admin/profile | The file /home/admin/profile was dropped (written) by /home/admin/Downloads/firefox/firefox and then executed as a process, indicating a staged payload prepared for later actions (likely a loader/implant) masquerading as a benign user profile file. | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_10 | 4F18B22A-0000-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | A Firefox binary executed from a user Downloads directory and (directly or via its spawned process) participated in outbound HTTP communication to an external IP, consistent with a trojanized browser being used for C2/beaconing. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | 5318F12A-0000-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | Process masquerading as Firefox read /etc/passwd and sent outbound traffic to 146.153.68.151:80. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 0100D00F-0A01-2800-0000-00006A2F0F27 | /etc/firefox/native-messaging-hosts/pass_mgr | A native-messaging host entry named "pass_mgr" was placed under /etc/firefox/native-messaging-hosts, enabling a Firefox extension to launch a local helper for ongoing credential/password access. | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | 7F000001-04AB-7F00-0001-160000000040 | 127.0.0.1:43780->127.0.0.1:22 | A process tied to /etc/firefox/native-messaging-hosts/gtcache opened a localhost SSH connection (127.0.0.1:43780 -> 127.0.0.1:22), indicative of SSH-based tunneling/port-forwarding or a loopback control channel. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | BE6E0465-0200-0000-0000-000000000020 | /usr/bin/fluxbox | Fluxbox spawned and executed /home/admin/Downloads/firefox/firefox (and /bin/bash) and exchanged network traffic, indicating a user-session process launching a likely trojanized Firefox from Downloads and enabling C2-capable activity. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | 81169128-0000-0000-0000-000000000020 | /home/admin/Downloads/firefox/crashreporter | Masqueraded 'crashreporter' executed from /home/admin/Downloads/firefox/ performed host fingerprinting by reading /var/lib/dbus/machine-id and /sys/devices/system/cpu/online, then initiated network communications (connect/sendto/sendmsg) and spawned additional instances via clone. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | EF34BCB3-0200-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | Executed a suspicious /home/admin/Downloads/firefox/firefox binary that launched /etc/firefox/native-messaging-hosts/pass_mgr and wrote /etc/firefox/native-messaging-hosts/passwordfile.dat, consistent with installing/using a Firefox native-messaging credential stealer for persistence and password collection. | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_12 | CD34A2B3-0200-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | A Firefox binary staged in /home/admin/Downloads/firefox/firefox executed a native-messaging helper (pass_mgr) and read /etc/firefox/native-messaging-hosts/passwordfile.dat, consistent with credential access via a malicious browser add-on/bridge. | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_12 | CC3499B3-0200-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | Executed /home/admin/Downloads/firefox/firefox from a Downloads path, which then spawned activity to run /etc/firefox/native-messaging-hosts/pass_mgr and write /etc/firefox/native-messaging-hosts/passwordfile.dat. | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | 0100D00F-0D01-2800-0000-00000A315129 | /etc/firefox/native-messaging-hosts/passwordfile.dat | A suspicious Firefox binary repeatedly opened/read and wrote /etc/firefox/native-messaging-hosts/passwordfile.dat, consistent with creating/updating a credential stash or intermediate collection buffer tied to a browser-integration persistence mechanism. | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_10 | 0100D00F-44C5-0600-0000-00006E15B00E | /home/admin/clean | A payload at /home/admin/clean was dropped by /home/admin/Downloads/firefox/firefox and then executed as /home/admin/clean, indicating staged tooling execution. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_10 | 64189C2B-0000-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | A suspicious Firefox binary executed from a Downloads directory wrote a marker file (/home/admin/clean) and initiated outbound HTTP traffic to 146.153.68.151:80. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | F71F9730-0000-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | Executed /home/admin/Downloads/firefox/firefox, wrote to /home/admin/profile, cloned itself, and sent HTTP traffic to 146.153.68.151:80. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_10 | 6B18B82B-0000-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | Masquerading 'firefox' binary in Downloads establishes outbound HTTP connection from 128.55.12.110:44354 to 146.153.68.151:80 and performs process cloning activity. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | 80370C6E-7BAD-9299-4497-500000000040 | 128.55.12.110:44411->146.153.68.151:80 | A non-standard Firefox-named binary running from /home/admin/Downloads established and repeatedly exchanged HTTP traffic from 128.55.12.110:44411 to 146.153.68.151:80, consistent with retrieval/delivery of malicious content over web. | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_10 | 83169128-0000-0000-0000-000000000020 | /home/admin/Downloads/firefox/crashreporter | Executed a user-space binary masquerading as Firefox "crashreporter" which spawned a child process, interacted with X11 session artifacts, and initiated suspicious local socket network activity consistent with C2 or IPC abuse. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | F62A122B-0300-0000-0000-000000000020 | /bin/bash | /bin/bash spawned from sshd, attached to an interactive TTY, and executed a suspicious Qt .run installer from /home/admin, consistent with post-login payload execution over SSH. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | EE1F3230-0000-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | Executable masquerading as Firefox (/home/admin/Downloads/firefox/firefox) initiated outbound HTTP connection to 146.153.68.151:80 from 128.55.12.110:44411, consistent with C2/beaconing activity. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | 1920A530-0000-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | Masqueraded 'firefox' executable in Downloads initiates outbound TCP connection to 146.153.68.151:80 and performs a process clone. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | EB1F2430-0000-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | Masqueraded 'firefox' binary in Downloads reads /etc/passwd and sends data to 146.153.68.151:80 | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | FA1F9E30-0000-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | A suspicious binary named 'firefox' executed from /home/admin/Downloads, cloned a child process, wrote to a faux device file under /dev/, and made an outbound HTTP connection to 146.153.68.151:80. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | C31F0F30-0000-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | Trojanized /home/admin/Downloads/firefox/firefox spawns a child process (EVENT_CLONE) and is associated with inbound HTTP traffic (EVENT_RECVFROM) from 146.153.68.151:80 to 128.55.12.110:44411, consistent with C2/payload retrieval activity. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | EF1F3230-0000-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | Executed /home/admin/Downloads/firefox/firefox and initiated an outbound HTTP connection to 146.153.68.151:80 from 128.55.12.110:44411. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | C21F0F30-0000-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | Suspicious Firefox binary executed from Downloads spawned multiple child processes, read entropy from /dev/urandom, and exchanged network traffic with 146.153.68.151 over HTTP (port 80). | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 0B000000-0500-0000-0000-000000000000 | /dev/pts/2 | Remote interactive SSH session used /dev/pts/2 to exchange command input/output via sshd-spawned shells, including activity involving sudo and dash. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 0100D00F-B700-2800-0000-00002BDE0334 | /etc/firefox/native-messaging-hosts/gtcache | Created /etc/firefox/native-messaging-hosts/gtcache to register a Native Messaging host, enabling a browser extension/origin to invoke a local binary for ongoing control and data access. | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_12 | 0100D00F-A60F-2400-0000-0000A43DD030 | /tmp/memtrace.so | Used /tmp/memtrace.so while opening and writing /etc/firefox/native-messaging-hosts/gtcache to register a Firefox native-messaging host, enabling stealthy code execution/persistence via a shared library staged in /tmp. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_12 | 960A5385-0200-0000-0000-000000000020 | /home/admin/profile (deleted) | See graph-specific section | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | C8294E28-0300-0000-0000-000000000020 | /usr/bin/rsync | rsync (spawned by sshd) wrote /home/admin/.qt-opensource-linux-x64-5.10.1.run.XhFAC2, staging a suspicious installer-like binary in admin’s home via an SSH-mediated transfer. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | 0100D00F-E31A-2E00-0000-0000926A5538 | /root/Documents | See graph-specific section | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | B33501B6-0200-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | Executed fake Firefox from /home/admin/Downloads, wrote /etc/firefox/native-messaging-hosts/gtcache, spawned and executed /etc/firefox/native-messaging-hosts/pass_mgr, accessed passwordfile.dat, and exchanged HTTP traffic with 141.43.176.203:80. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 80370C6E-4396-8D2B-B0CB-500000000040 | 128.55.12.110:38467->141.43.176.203:80 | See graph-specific section | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_10 | D241214E-0000-0000-0000-000000000020 | /usr/bin/sudo | /usr/bin/sudo executed /sbin/sysctl and wrote to /proc/sys/vm/dirty_ratio, changing a kernel VM dirty-page threshold under elevated privileges. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_13 | C837B3BA-0200-0000-0000-000000000020 | /sbin/init | /sbin/init repeatedly cloned /usr/sbin/sshd (dozens of spawns), maintaining an always-on SSH access path consistent with SSH-based C2/remote operator control. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |

## Per-Graph Reports

### Graph graph_10
# Incident Report — graph_10 (Host 128.55.12.110)

## 1) Executive summary (attack flow)

- **Initial execution / masquerade:** A suspicious binary named **`firefox`** executed from a user Downloads directory (**`/home/admin/Downloads/firefox/firefox`**), an atypical location for a trusted browser install and consistent with a trojanized/portable bundle.
- **Stage-1 C2 / delivery:** The fake Firefox process established repeated **HTTP/80** sessions to **`146.153.68.151:80`** (netflows **`128.55.12.110:44354->146.153.68.151:80`** and **`128.55.12.110:44411->146.153.68.151:80`**), consistent with **beaconing and/or staged retrieval** of follow-on content.
- **Discovery and host profiling:** During execution, the stage-1 process accessed **`/etc/passwd`** and **`/etc/group`** (account/group enumeration) and entropy sources (e.g., **`/dev/urandom`**), consistent with implant initialization and discovery.
- **Stage-2 payloads dropped and executed:** The stage-1 binary **wrote and launched** two follow-on executables in the admin home directory: **`/home/admin/profile`** and **`/home/admin/clean`** (classic *drop-and-execute* chain).
- **Stage-2 C2 / exfil channel:** Both stage-2 payloads established HTTP communications to a second external endpoint **`161.116.88.72:80`** (netflows **`128.55.12.110:45668->161.116.88.72:80`** and **`128.55.12.110:45226->161.116.88.72:80`**), consistent with **tasking and potential exfiltration**.
- **Actions on objectives:** `/home/admin/clean` accessed **`/root`** and **`/root/Documents`** and then transmitted data over HTTP to **`161.116.88.72:80`**, strongly indicating **collection and possible exfiltration** from privileged locations.
- **Defense evasion / anti-forensics:** Multiple subject instances appear as **`(deleted)`** (e.g., `/home/admin/clean (deleted)` and `/home/admin/profile (deleted)`), consistent with **unlink-after-exec / cleanup** tradecraft. `/home/admin/profile (deleted)` also wrote to **`/var/log/xdev`**, likely to **masquerade attacker state as a log artifact**.
- **Privileged host change observed:** `sudo` executed `sysctl` and modified **`/proc/sys/vm/dirty_ratio`** (kernel VM tunable). This could be benign admin action, but in this intrusion context may represent **attacker “environment shaping”**.

---

## 2) Timeline by kill-chain phase (with key IOCs)

> Note: Exact timestamps are not present in the provided telemetry; ordering is reconstructed from causal relationships (write→execute, process lineage) and phase assignments.

### Phase: Exploitation / Execution (initial on-host activation)
- **IOC:** `/home/admin/Downloads/firefox/firefox` executed and began abnormal activity.
  - Related IOCs: **`80370C6E-42AD-...`**, **`80370C6E-7BAD-...`**

### Phase: Delivery (HTTP-based staging)
- **Netflow:** **`128.55.12.110:44354->146.153.68.151:80`** (C2/delivery)
  - IOC: **`80370C6E-42AD-9299-4497-500000000040`**
- **Netflow:** **`128.55.12.110:44411->146.153.68.151:80`** (repeated HTTP transactions)
  - IOC: **`80370C6E-7BAD-9299-4497-500000000040`**

### Phase: Reconnaissance / Discovery (local enumeration & profiling)
- Stage-1: `firefox` reads **`/etc/passwd`**, **`/etc/group`** (account/group discovery)
  - IOC examples: **`5818FF2A-...`**, **`5318F12A-...`**, **`EB1F2430-...`**
- Stage-2: `profile` and `clean` read **`/sys/devices/system/cpu/online`** (host profiling)
  - IOC examples: **`FC1F9E30-...`**, **`6918A92B-...`**

### Phase: Weaponization (on-host staging of second-stage payloads)
- `firefox` drops and executes:
  - **`/home/admin/profile`** — IOC: **`0100D00F-5EC5-0600-0000-0000697C471C`**
  - **`/home/admin/clean`** — IOC: **`0100D00F-44C5-0600-0000-00006E15B00E`**

### Phase: Command & Control (primary external control channels)
- Stage-1 C2:
  - **`146.153.68.151:80`** via stage-1 `firefox`
    - IOCs: **`80370C6E-42AD-...`**, **`80370C6E-7BAD-...`**
- Stage-2 C2:
  - **`161.116.88.72:80`** via `profile` and `clean`
    - IOCs: **`80370C6E-64B2-...`**, **`80370C6E-AAB0-...`**

### Phase: Actions on Objectives (collection / suspected exfiltration)
- `clean (deleted)` opens **`/root`** and **`/root/Documents`**, then sends data to **`161.116.88.72:80`**
  - IOC: **`7D18A12C-...`** (opens `/root/Documents` + transmits)

### Phase: Installation / Environment shaping (privileged modification)
- `sudo` runs `sysctl` and writes **`/proc/sys/vm/dirty_ratio`**
  - IOC: **`D241214E-...`**

### Phase: Defense evasion / Anti-forensics
- Self-deletion / deleted execution contexts:
  - `/home/admin/clean (deleted)` and `/home/admin/profile (deleted)` maintain network traffic while deleted.
- Suspicious log-path write:
  - `/home/admin/profile (deleted)` writes **`/var/log/xdev`**
    - IOC: **`26200C31-...`** and file IOC **`0100D00F-1D12-...`**

---

## 3) IOC analysis table

| Node UUID | Label | Event | Phase/Reason | Related IOC | Key Evidence (why malicious) |
|---|---|---|---|---|---|
| 5818FF2A-0000-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | Reads `/etc/passwd` and `/etc/group`; connects HTTP to 146.153.68.151:80 | Recon (user/group discovery) + C2 prep | 80370C6E-42AD-... (44354→146.153.68.151:80) | **Masquerade path** (Downloads), **account enumeration**, then **external HTTP** to fixed IP:80. |
| 80370C6E-42AD-9299-4497-500000000040 | 128.55.12.110:44354->146.153.68.151:80 | Outbound HTTP send/recv by Downloads `firefox` | Delivery / C2 | /home/admin/Downloads/firefox/firefox | Concrete **external HTTP/80** tied to suspicious executable; repeated sends suggest beaconing/tasking. |
| 80370C6E-7BAD-9299-4497-500000000040 | 128.55.12.110:44411->146.153.68.151:80 | Repeated HTTP transactions by Downloads `firefox` | Delivery (stage retrieval) | /home/admin/Downloads/firefox/firefox | **Repeated HTTP** from nonstandard “firefox” suggests **payload delivery** or C2 polling. |
| 0100D00F-5EC5-0600-0000-0000697C471C | /home/admin/profile | Dropped by Downloads `firefox` and executed | Weaponization (staged payload) | F71F9730-... (/Downloads/firefox/firefox) | **Write→execute chain** from suspicious launcher; filename resembles benign “profile” but is executed. |
| FB1F9E30-0000-0000-0000-000000000020 | /home/admin/profile | Executes; forks; reads `/dev/urandom`; HTTP to 161.116.88.72:80 | C2 / Execution | 80370C6E-64B2-... (45668→161.116.88.72:80) | Home-directory executable establishes **bidirectional HTTP**; `/dev/urandom` suggests session/crypto material; clone bursts align with implant behavior. |
| 80370C6E-64B2-A174-5848-500000000040 | 128.55.12.110:45668->161.116.88.72:80 | HTTP send/recv for `/home/admin/profile` | Command & Control | /home/admin/profile | External IP:80 plus repeated send activity and **deleted subject instances** strongly indicate C2/exfil channel. |
| 26200C31-0000-0000-0000-000000000020 | /home/admin/profile (deleted) | Writes `/var/log/xdev` and sends HTTP to 161.116.88.72:80 | C2 + Defense Evasion | 0100D00F-1D12-... (/var/log/xdev) | **Deleted executable** performing **log-path masquerade write** and external comms: consistent with stealth state/staging and anti-forensics. |
| 0100D00F-1D12-1E00-0000-00009F8F0C12 | /var/log/xdev | Open/write by `/home/admin/profile (deleted)` | Installation / Defense Evasion | 26200C31-... | Nonstandard log name; written by deleted home-directory payload (not system logger) → likely attacker state/staging artifact. |
| 0100D00F-44C5-0600-0000-00006E15B00E | /home/admin/clean | Dropped by Downloads `firefox` and executed | Weaponization (staged tool) | 64189C2B-... (/Downloads/firefox/firefox) | Another **write→execute** chain; name “clean” suggests cleanup utility; later behavior confirms. |
| 6818A92B-0000-0000-0000-000000000020 | /home/admin/clean | Executes; forks many processes; C2 to 161.116.88.72:80 | C2 | 80370C6E-AAB0-... (45226→161.116.88.72:80) | Home-directory binary initiating **external HTTP** with many short-lived clones; consistent with beacon/worker architecture. |
| 80370C6E-AAB0-A174-5848-500000000040 | 128.55.12.110:45226->161.116.88.72:80 | HTTP send/recv tied to `/home/admin/clean` | Command & Control | /home/admin/clean | Repeated sends from **`/home/admin/clean (deleted)`** instances (x16) suggests automated beacon/exfil loop + anti-forensics. |
| 7D18A12C-0000-0000-0000-000000000020 | /home/admin/clean (deleted) | Opens `/root/Documents` and transmits to 161.116.88.72:80 | Actions on Objectives | 80370C6E-AAB0-... | **Sensitive path access** under `/root` followed by **external HTTP egress**; deleted process indicates concealment after collection. |
| 79188C2C-0000-0000-0000-000000000020 | /home/admin/clean (deleted) | Opens `/root` and initiates outbound HTTP | Actions on Objectives / Defense Evasion | 80370C6E-AAB0-... | Privileged directory access by deleted home-directory tool + outbound comms → collection + reporting/exfil. |
| D241214E-0000-0000-0000-000000000020 | /usr/bin/sudo | Executes `sysctl`; writes `/proc/sys/vm/dirty_ratio` | Installation (privileged config change) | /sbin/sysctl, /proc/sys/vm/dirty_ratio | Kernel tunable modification under sudo in intrusion window; could support throughput/impact; needs validation via logs/argv. |

---

## 4) Graph scope

## Graph graph_10

### Campaign narrative (condensed)
1. **User-context execution** of a suspicious Firefox-labeled binary from **`/home/admin/Downloads/firefox/firefox`**.
2. **Stage-1 HTTP comms** to **`146.153.68.151:80`** (two flows), alongside **user/group enumeration** via `/etc/passwd` and `/etc/group`.
3. **Drop-and-execute** of stage-2 payloads: **`/home/admin/profile`** and **`/home/admin/clean`**.
4. **Stage-2 HTTP comms** to **`161.116.88.72:80`** from both payloads.
5. **Collection from privileged locations** (`/root`, `/root/Documents`) by `clean`, followed by outbound HTTP traffic to the stage-2 endpoint.
6. **Defense evasion**: processes appear as **(deleted)** during/after network activity; **`/var/log/xdev`** written as a stealth artifact.
7. **Privileged tuning**: `sudo` modifies `vm.dirty_ratio`.

**Benign context callouts:** Several LOCAL:0→NA:0 socket flows and desktop daemons were determined BENIGN; the malicious narrative primarily relies on **concrete external IP netflows** (146.153.68.151:80 and 161.116.88.72:80) and the **write→execute staging chain**.

---

## 5) Mermaid relationship diagram (key IOCs)

```mermaid
graph TD
  Attacker[Attacker<br>Unknown]:::actor

  FirefoxDropper[MaliciousProcess<br>Downloads_firefox]:::proc
  C2Stage1[C2_Server1<br>146_153_68_151_80]:::c2

  DropProfile[MaliciousFile<br>home_admin_profile]:::file
  ProcProfile[MaliciousProcess<br>home_admin_profile]:::proc

  DropClean[MaliciousFile<br>home_admin_clean]:::file
  ProcClean[MaliciousProcess<br>home_admin_clean]:::proc

  C2Stage2[C2_Server2<br>161_116_88_72_80]:::c2

  RootDocs[SensitiveData<br>root_Documents]:::data
  LogXdev[StealthArtifact<br>var_log_xdev]:::file
  SudoSysctl[PrivilegedAction<br>sudo_sysctl_dirty_ratio]:::priv

  Attacker -->|User delivers trojanized bundle| FirefoxDropper
  FirefoxDropper -->|HTTP beacon / retrieve tasks| C2Stage1
  FirefoxDropper -->|Drop and execute| DropProfile
  DropProfile -->|Execute| ProcProfile
  FirefoxDropper -->|Drop and execute| DropClean
  DropClean -->|Execute| ProcClean
  ProcProfile -->|HTTP C2| C2Stage2
  ProcProfile -->|Write masquerade log| LogXdev
  ProcClean -->|Access sensitive data| RootDocs
  ProcClean -->|HTTP exfil / C2| C2Stage2
  ProcClean -->|Anti-forensics delete on disk| ProcClean
  ProcProfile -->|Anti-forensics delete on disk| ProcProfile
  ProcClean -->|Possible environment shaping| SudoSysctl

  classDef actor fill:#f7f7f7,stroke:#333,stroke-width:1px;
  classDef proc fill:#ffe6e6,stroke:#b30000,stroke-width:1px;
  classDef file fill:#fff2cc,stroke:#b38600,stroke-width:1px;
  classDef c2 fill:#e6f2ff,stroke:#005a9c,stroke-width:1px;
  classDef data fill:#f0e6ff,stroke:#5a2ca0,stroke-width:1px;
  classDef priv fill:#e6ffe6,stroke:#1f7a1f,stroke-width:1px;
```

Attack flow explanation: a trojanized Firefox executed from Downloads beacons to **146.153.68.151**, drops **profile/clean** stage-2 payloads that communicate with **161.116.88.72**, access privileged data (e.g., `/root/Documents`), write a stealth log artifact (`/var/log/xdev`), and delete artifacts for evasion.

---

## 6) Recommended next steps / containment guidance

### Immediate containment (high priority)
- **Isolate host 128.55.12.110** from the network (or at minimum block egress) to prevent continued C2/exfil.
- **Block/denylist outbound traffic** to:
  - **146.153.68.151:80**
  - **161.116.88.72:80**
  at perimeter firewalls/proxies and host-based controls.
- **Quarantine artifacts** (if still present):
  - `/home/admin/Downloads/firefox/firefox`
  - `/home/admin/profile`
  - `/home/admin/clean`
  - `/var/log/xdev`

### Forensic validation & scoping
- **Recover deleted binaries** (`profile`, `clean`, and the trojanized `firefox`) from:
  - EDR file cache, filesystem journal, backups/snapshots, or unallocated space.
  - Compute hashes, run strings/YARA, and identify hardcoded URLs/paths.
- **Inspect HTTP metadata** (proxy/pcap) for both external endpoints:
  - Host header / URI, User-Agent, response sizes, timing periodicity.
  - Confirm whether responses from **146.153.68.151** contain payload bytes that map to `/home/admin/profile` and `/home/admin/clean`.
  - Compare bytes-out vs bytes-in on **161.116.88.72** flows to estimate exfil.
- **Determine what was accessed under `/root/Documents`**:
  - Enumerate file open/read events, correlate file sizes with outbound bytes on **`80370C6E-AAB0-...`**.
- **Investigate `/var/log/xdev`**:
  - Check file ownership, permissions, timestamps, and contents (high entropy/config blobs).
  - Search for references to `xdev` in cron/systemd/shell init scripts to confirm persistence/state usage.
- **Validate the privileged sysctl change**:
  - Review `/var/log/auth.log` (sudo) and shell history (if available) for the exact command line.
  - Check current `vm.dirty_ratio` and whether it was reverted.

### Enterprise-wide hunting
- Hunt for the same indicators across endpoints:
  - Execution from `~/Downloads/firefox/firefox`-like paths.
  - Files named `profile` or `clean` executed from home directories.
  - Connections to **146.153.68.151:80** and **161.116.88.72:80**.
  - Writes to **`/var/log/xdev`** or similar nonstandard log filenames.

### Remediation
- If compromise confirmed, perform **credential reset** for accounts present/used on the host (especially `admin` and any accounts with sudo access).
- Rebuild/reimage the host if integrity cannot be assured (given self-deletion and potential privileged changes).


### Graph graph_12
# Security Incident Report — Graph graph_12

## 1) Executive Summary (Attack Flow)

- **Primary infection path (user-space delivery → browser persistence):** A binary masquerading as Firefox was executed from **`/home/admin/Downloads/firefox/firefox`**. This executable exhibited **installer/dropper behavior** by writing into the privileged Firefox Native Messaging host directory (**`/etc/firefox/native-messaging-hosts/`**), including creation/use of **`gtcache`** and **`pass_mgr`** artifacts.
- **Persistence via Firefox Native Messaging abuse:** The campaign strongly centers on **Native Messaging host abuse** (system-wide under `/etc/`), enabling **browser-to-local execution**. The **`gtcache`** host repeatedly spawned **`/bin/dash`**, performed discovery, and maintained outbound communications.
- **C2 over HTTP (cleartext) as dominant control channel:** Repeated outbound HTTP traffic to **`146.153.68.151:80`** was attributed to **`gtcache`** and shell activity (**`/bin/dash`**), consistent with **beaconing/tasking**.
- **Credential access / collection indicators:** A suspicious credential-themed file **`/etc/firefox/native-messaging-hosts/passwordfile.dat`** was repeatedly read/written by the trojanized Firefox, and a helper named **`pass_mgr`** was executed—consistent with **credential stash/collection**.
- **Process/memory inspection capability staging:** A suspicious shared object **`/tmp/memtrace.so`** was dropped/used in conjunction with `gtcache`, alongside repeated reads of **`/proc/<pid>/maps`** and **`/proc/<pid>/task`**, consistent with **memory reconnaissance / injection/harvesting prep**.
- **Secondary implant/channel:** Multiple short-lived, **deleted** subjects labeled **`/home/admin/profile (deleted)`** performed **log-path interaction** (e.g., `/var/log/mail`, `/var/log/wdev`) and communicated outbound to **`161.116.88.72:80`**, consistent with an **alternate C2/exfil channel + cleanup**.
- **Access maintenance via local SSH tunneling:** Multiple **loopback SSH** flows (e.g., `127.0.0.1:* -> 127.0.0.1:22`) were initiated by `gtcache`, suggesting **local port-forwarding/tunnel-based control/pivoting**.
- **Hands-on-keyboard activity and staged tooling via SSH:** Telemetry indicates **interactive SSH** (`/dev/pts/2`) and **rsync staged** a hidden Qt-looking runfile **`/home/admin/.qt-opensource-linux-x64-5.10.1.run.XhFAC2`** which was executed by bash—consistent with **operator-driven secondary payload staging/execution**.

> Note on analyst determinations: some isolated “Firefox from Downloads” nodes were labeled **BENIGN** due to limited local-IPC-only evidence. However, multiple other nodes for the *same path* show privileged writes under `/etc/firefox/native-messaging-hosts/` and execution of `pass_mgr`, which are high-confidence malicious behaviors and outweigh benign-looking subsets.

---

## 2) Timeline (Kill-Chain Phases → Key IOCs)

> Times are not provided in the dataset; timeline is **logical/causal** ordering from observed relationships.

### Delivery
- **`/home/admin/Downloads/firefox/firefox`** (UUID: `CC3499B3-...`) executed from Downloads, consistent with initial payload staging.
- **`/usr/bin/rsync`** (UUID: `C8294E28-...`) spawned by **`sshd`**, wrote hidden Qt runfile **`/home/admin/.qt-opensource-linux-x64-5.10.1.run.XhFAC2`**.

### Exploitation / Initial Execution
- Trojanized Firefox wrote **`/etc/firefox/native-messaging-hosts/gtcache`** and executed **`/etc/firefox/native-messaging-hosts/pass_mgr`**.
- Shell involvement (`/bin/dash`) indicates scripted staging/launch chain.

### Installation / Persistence
- Creation/usage of **`/etc/firefox/native-messaging-hosts/gtcache`** (manifest/host artifact) as a durable **Native Messaging** foothold.
- Installation/placement of **`/etc/firefox/native-messaging-hosts/pass_mgr`** host entry.

### Reconnaissance / Discovery
- `gtcache` performed account and process discovery: `/etc/passwd`, `/etc/group`, extensive `/proc/*` enumeration, plus `/bin/uname` executed from a log-masqueraded context (`/var/log/mail`).
- Memory layout discovery via `/proc/<pid>/maps` and thread enumeration via `/proc/<pid>/task`.

### Command & Control
- **Primary HTTP channel:** `128.55.12.110:49721 -> 146.153.68.151:80` repeatedly driven by `gtcache` and `/bin/dash`.
- **Secondary HTTP channel:** `128.55.12.110:45668 -> 161.116.88.72:80` driven by transient/deleted `/home/admin/profile` subjects.
- **Local tunnel/control:** Loopback SSH flows `127.0.0.1:* -> 127.0.0.1:22` initiated by `gtcache`.

### Actions on Objectives (Collection/Exfil)
- Credential-themed file **`/etc/firefox/native-messaging-hosts/passwordfile.dat`** repeatedly read/written by the trojanized Firefox.
- `/home/admin/profile (deleted)` reads `/etc/passwd` then communicates to `161.116.88.72:80` (possible inventory exfil).

### Defense Evasion / Anti-Forensics
- Execution from deleted paths (`/home/admin/profile (deleted)`), repeated cloning, and interaction with log-like paths:
  - `/var/log/mail` (including “execution from log path” signal)
  - `/var/log/wdev`, `/var/log/xdev`
- Use of a masqueraded `/dev` path (`/dev/glx_alsa_675`) as covert staging/IPC.

---

## 3) IOC Analysis Table

| Node UUID | Label | Event | Phase / Reason | Related IOC | Key Evidence (Malicious Rationale) |
|---|---|---|---|---|---|
| CC3499B3-0200-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | Executed from Downloads; wrote/used passwordfile.dat; executed pass_mgr | **Delivery / Execution → Persistence** | pass_mgr (`0100D00F-0A01-...`) | Non-standard Firefox location + privileged writes under `/etc/firefox/native-messaging-hosts/` + native host execution strongly indicates trojan/dropper behavior. |
| B33501B6-0200-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | Wrote gtcache, spawned pass_mgr, accessed passwordfile.dat, HTTP to 141.43.176.203:80 | **Exploitation** | pass_mgr (`B43501B6-...`) | Cross-privilege modification under `/etc` + native host execution + external HTTP indicates compromise chain, not normal browser behavior. |
| 0100D00F-B700-2800-0000-00002BDE0334 | /etc/firefox/native-messaging-hosts/gtcache | Created/modified under /etc; linked to /bin/dash execution | **Installation (Persistence)** | Trojan Firefox (`B33501B6-...`) | Native Messaging host registration in `/etc` is a high-signal persistence mechanism enabling browser-triggered local execution. |
| B43501B6-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/pass_mgr | Executed and spawned /bin/dash | **Execution (Native Messaging abuse)** | Trojan Firefox (`B33501B6-...`) | Native host spawning shells is atypical; indicates command execution capability via browser bridge. |
| 0100D00F-0A01-2800-0000-00006A2F0F27 | /etc/firefox/native-messaging-hosts/pass_mgr | Host entry placed under /etc native-messaging-hosts | **Installation (Persistence)** | Trojan Firefox (`CC3499B3-...`) | System-wide Native Messaging host suggests durable persistence and credential-focused functionality (name “pass_mgr”). |
| 0100D00F-0D01-2800-0000-00000A315129 | /etc/firefox/native-messaging-hosts/passwordfile.dat | Repeated read/write by Downloads Firefox | **Actions on Objectives (Credential Access)** | Trojan Firefox (`CC3499B3-...`) | Password-themed data file in privileged Native Messaging directory suggests credential stash/collection buffer. |
| 7837F1B9-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | /proc maps/task inspection, local SSH loopback, outbound HTTP | **C2 + Recon + Evasion** | HTTP C2 (`80370C6E-39C2-...`) | Combines memory/process inspection, tunneling (localhost SSH), and external beacons—consistent with active implant. |
| 80370C6E-39C2-9299-4497-500000000040 | 128.55.12.110:49721->146.153.68.151:80 | Repeated outbound HTTP driven by gtcache and /bin/dash | **Command & Control** | gtcache (`B73501B6-...`) | Cleartext HTTP beaconing; abnormal that `/bin/dash` and native-messaging-host context drive sustained traffic (33+ sends). |
| B53501B6-0200-0000-0000-000000000020 | /bin/dash | Executes gtcache; performs outbound HTTP; clones gtcache repeatedly | **Execution / C2** | HTTP C2 (`80370C6E-39C2-...`) | Shell as network client to external IP:80 + repeated spawning of native-messaging host indicates scripted stager/beacon chain. |
| 5336F2B8-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | Dropped/used /tmp/memtrace.so then beaconed | **Execution / Exploitation support** | /tmp/memtrace.so (`0100D00F-A60F-...`) | Writing a .so into `/tmp` + immediate C2 beacon suggests staging a capability module (injection/scraping). |
| 0100D00F-A60F-2400-0000-0000A43DD030 | /tmp/memtrace.so | Staged shared object in /tmp; opened by gtcache | **Weaponization/Exploitation** | gtcache (`903745BA-...`) | `.so` in `/tmp` is classic transient payload location; tied to memory-map reads and suspected injection/credential access chain. |
| 03000000-C6CE-0C00-0000-000000000000 | /proc/14204/maps | Read by python2.7 and gtcache | **Recon (Memory layout discovery)** | gtcache (`903745BA-...`) | Targeted `/proc/<pid>/maps` reads indicate memory inspection/injection preparation. |
| 03000000-C3CE-0C00-0000-000000000000 | /proc/14204/task | Opened in gtcache context | **Recon (Thread enumeration)** | gtcache (`903745BA-...`) | `/proc/<pid>/task` access aligns with deeper process inspection supporting injection/evasion. |
| 7F000001-CFA9-7F00-0001-160000000040 | 127.0.0.1:43471->127.0.0.1:22 | Loopback SSH connection initiated by gtcache | **C2 / Pivot** | gtcache (`7837F1B9-...`) | Loopback SSH suggests port-forwarding/tunneling initiated by implant, not standard browser behavior. |
| 7F000001-04AB-7F00-0001-160000000040 | 127.0.0.1:43780->127.0.0.1:22 | Loopback SSH connection initiated by gtcache | **C2 / Pivot** | gtcache (`C437B3BA-...`) | Multiple local SSH sessions consistent with access maintenance/pivot channel. |
| 80370C6E-64B2-A174-5848-500000000040 | 128.55.12.110:45668->161.116.88.72:80 | Repeated outbound HTTP tied to deleted /home/admin/profile | **C2 / Potential Exfil** | /home/admin/profile (deleted) (`ED35A9B7-...`) | Repeated sends from deleted subject suggests beaconing/exfil plus anti-forensics (unlink-after-exec). |
| ED35A9B7-0200-0000-0000-000000000020 | /home/admin/profile (deleted) | Wrote /var/log/wdev; HTTP to 161.116.88.72:80; cloned | **Defense Evasion + C2** | netflow (`80370C6E-64B2-...`) | Deleted-on-disk execution + log-path tampering + outbound HTTP is a high-confidence malicious combo. |
| 0100D00F-A84B-1E00-0000-000049134A16 | /var/log/wdev | Written by deleted profile; opened by gtcache | **Defense Evasion (Masquerade)** | gtcache (`F335D6B7-...`) | Nonstandard log file used by two suspicious components suggests attacker staging/log tampering. |
| 0100D00F-A84B-1E00-0000-00008C1CB31C | /var/log/mail | Execution signal from log path; written by deleted profile | **Defense Evasion / Masquerading** | deleted profile (`223838BC-...`) | Executing from `/var/log` is highly abnormal; indicates disguised payload or telemetry-confirmed masquerade. |
| 05000000-1F32-0000-0000-000000000000 | /dev/glx_alsa_675 | Written by gtcache and deleted profile; also fluxbox I/O | **Defense Evasion / Covert IPC** | gtcache (`CA35BBB6-...`) | Unusual pseudo-device path used cross-process suggests covert buffer/IPC or hidden stash. |
| C8294E28-0300-0000-0000-000000000020 | /usr/bin/rsync | sshd-spawned rsync wrote hidden Qt .run payload | **Delivery (post-access staging)** | staged file (`0100D00F-5FC5-...`) | Operator-style staging: SSH session → rsync drops hidden executable-like file in admin home. |
| 0100D00F-5FC5-0600-0000-00008441BC36 | /home/admin/.qt-opensource-linux-x64-5.10.1.run.XhFAC2 | Written by rsync; read/executed by bash | **Execution (staged payload)** | rsync (`C8294E28-...`) | Hidden dotfile + random suffix + bash execution strongly matches attacker staging/execution pattern. |
| 0B000000-0500-0000-0000-000000000000 | /dev/pts/2 | Interactive SSH session TTY | **C2 (Hands-on-keyboard)** | sshd (`/usr/sbin/sshd`) | Heavy tty read/write with sshd/bash/sudo indicates live operator activity. |

---

## 4) Graph-Specific Narrative

## Graph graph_12

### Campaign Flow (Condensed)
1. **User-space execution:** Fluxbox session launches a Firefox binary from **Downloads**.
2. **Persistence installation:** The binary writes/creates **`/etc/firefox/native-messaging-hosts/gtcache`** and deploys/uses **`pass_mgr`**, enabling browser-triggered native execution.
3. **Credential collection:** The chain repeatedly reads/writes **`passwordfile.dat`** under the same privileged directory (highly anomalous) and repeatedly executes the helper.
4. **Implant execution & discovery:** The `gtcache` host repeatedly spawns **`/bin/dash`**, enumerates accounts/processes, reads `/proc/*` including memory maps/tasks.
5. **Capability staging:** **`/tmp/memtrace.so`** is dropped/used—consistent with memory tracing/hooking/injection support.
6. **C2 & access maintenance:** `gtcache` and `/bin/dash` beacon to **`146.153.68.151:80`**; `gtcache` also initiates **loopback SSH** to `127.0.0.1:22` consistent with tunneling.
7. **Secondary channel + evasion:** `/home/admin/profile (deleted)` repeatedly beacons to **`161.116.88.72:80`**, manipulates/masquerades as log artifacts (`/var/log/mail`, `/var/log/wdev`, `/var/log/xdev`), and deletes itself.
8. **Operator staging via SSH:** `sshd → rsync` drops hidden Qt-looking payload and executes it via an interactive bash session.

---

## 5) Mermaid Diagram (Key IOC Relationships)

```mermaid
graph TD
  Attacker[Attacker<br>Unknown]:::attacker

  Fluxbox[Launcher<br>fluxbox]:::proc
  FakeFirefox[MaliciousProc<br>Downloads_firefox]:::proc

  NM_gtcache[Persistence<br>native_gtcache]:::persist
  NM_passmgr[Helper<br>native_pass_mgr]:::persist
  PassFile[Cred_Artifact<br>passwordfile_dat]:::data

  Dash[Shell<br>bin_dash]:::proc
  Memtrace[Payload_SO<br>tmp_memtrace_so]:::malware

  C2A[C2_HTTP<br>146_153_68_151_80]:::c2
  SSHLoop[Loopback_SSH<br>127_0_0_1_22]:::tunnel

  ProfileDel[Ephemeral_Implant<br>admin_profile_deleted]:::malware
  C2B[C2_HTTP<br>161_116_88_72_80]:::c2
  LogMasq[Log_Masquerade<br>var_log_mail_wdev]:::evasion

  Attacker -->|User/initial delivery| Fluxbox
  Fluxbox -->|Launches| FakeFirefox
  FakeFirefox -->|Drops/Registers| NM_gtcache
  FakeFirefox -->|Executes native host| NM_passmgr
  FakeFirefox -->|Reads/Writes| PassFile

  NM_gtcache -->|Spawns| Dash
  NM_gtcache -->|Drops/Uses| Memtrace
  Dash -->|HTTP beacon/tasking| C2A
  NM_gtcache -->|HTTP beacon/tasking| C2A
  NM_gtcache -->|Creates tunnel| SSHLoop

  Attacker -->|Secondary implant| ProfileDel
  ProfileDel -->|HTTP beacon/exfil| C2B
  ProfileDel -->|Masquerade/tamper| LogMasq

classDef attacker fill:#222,color:#fff,stroke:#555;
classDef proc fill:#d9edf7,stroke:#31708f,color:#000;
classDef persist fill:#fcf8e3,stroke:#8a6d3b,color:#000;
classDef malware fill:#f2dede,stroke:#a94442,color:#000;
classDef c2 fill:#f8d7da,stroke:#721c24,color:#000;
classDef evasion fill:#fff3cd,stroke:#856404,color:#000;
classDef tunnel fill:#e2e3e5,stroke:#6c757d,color:#000;
classDef data fill:#e8f5e9,stroke:#2e7d32,color:#000;
```

Attack flow explanation: The attacker triggers a trojanized Firefox from Downloads that plants Firefox Native Messaging persistence (gtcache/pass_mgr), stages credential artifacts and a temp `.so`, beacons to external HTTP C2, uses loopback SSH for tunneling, and runs a secondary self-deleting `/home/admin/profile` component that tampers with logs and beacons to a second C2.

---

## 6) Recommended Next Steps / Containment Guidance

### Immediate containment (priority)
1. **Block egress** (at firewall/proxy) to:
   - `146.153.68.151:80`
   - `161.116.88.72:80`
2. **Isolate host** `128.55.12.110` from the network (or at least restrict outbound HTTP/80 and SSH) until persistence is removed.
3. **Disable Firefox Native Messaging persistence**:
   - Quarantine and remove suspicious entries under **`/etc/firefox/native-messaging-hosts/`** (preserve copies for forensics first).
4. **Hunt and stop running processes** tied to:
   - `gtcache`, `pass_mgr`, any processes with `(deleted)` in executable path
   - suspicious loopback SSH clients establishing `127.0.0.1:* -> 127.0.0.1:22`

### Forensic collection (to confirm scope and objectives)
1. **Acquire artifacts and compute hashes**:
   - `/etc/firefox/native-messaging-hosts/gtcache` (manifest contents: name, allowed_origins/extensions, path)
   - `/etc/firefox/native-messaging-hosts/pass_mgr`
   - `/etc/firefox/native-messaging-hosts/passwordfile.dat`
   - `/tmp/memtrace.so`
   - `/home/admin/.qt-opensource-linux-x64-5.10.1.run.XhFAC2` and `/home/admin/qt-opensource-linux-x64-5.10.1.run`
2. **Network enrichment:** Extract HTTP metadata (Host/URI/User-Agent, sizes, periodicity) for both C2 channels to classify **beacon vs exfil**.
3. **SSH investigation:** Correlate loopback SSH activity with:
   - `sshd` auth logs (Accepted/Failed, user, key fingerprints)
   - process command lines to identify `ssh -L/-R/-D/-N` port-forwarding
4. **Log integrity checks:** Review `/var/log/mail`, `/var/log/wdev`, `/var/log/xdev` for tampering, anomalous entries, or embedded payload content.

### Eradication & recovery
- Reinstall/repair Firefox (or redeploy from trusted package sources) and **remove untrusted extensions**; validate native messaging host directories are pristine.
- Rotate credentials potentially exposed (local accounts, browser-saved passwords, SSH keys, tokens). Assume credentials may be compromised given passwordfile/pass_mgr activity.
- Add detections:
  - Writes/exec from `/etc/firefox/native-messaging-hosts/`
  - Execution from deleted binaries and `/var/log/*` paths
  - `.so` loads from `/tmp`
  - loopback SSH tunnels initiated by non-ssh processes

---

### High-Confidence Major IOCs (for quick action)
- **C2:** `146.153.68.151:80`, `161.116.88.72:80`
- **Persistence:** `/etc/firefox/native-messaging-hosts/gtcache`, `/etc/firefox/native-messaging-hosts/pass_mgr`
- **Credential artifact:** `/etc/firefox/native-messaging-hosts/passwordfile.dat`
- **Payload module:** `/tmp/memtrace.so`
- **Evasion/masquerade:** `/var/log/mail`, `/var/log/wdev`, `/var/log/xdev`, `/dev/glx_alsa_675`
- **Staged payload:** `/home/admin/.qt-opensource-linux-x64-5.10.1.run.XhFAC2`


### Graph graph_13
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

