# Final Attack Summary

## IOC Catalog

| Graph | Node UUID | Label | Attack Story | Suggested Defense |
| --- | --- | --- | --- | --- |
| graph_10 | 4E18B22A-0000-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | See graph-specific section | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_10 | 0758775E-0000-0000-0000-000000000020 | /usr/bin/sudo | Sudo process modified kernel parameters and established persistent shell access via terminal device | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_10 | 00061000-0000-0000-0000-000000000020 | /usr/bin/python2.7 | Python 2.7 process weaponized to spawn 10 identical clones in rapid succession, indicating automated malicious script deployment | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_10 | D0187D2D-0000-0000-0000-000000000020 | /home/admin/clean (deleted) | Suspicious executable file '/home/admin/clean' was deleted after establishing outbound network connection to external IP | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_10 | 6D18C82B-0000-0000-0000-000000000020 | /home/admin/clean (deleted) | Subject 'clean' exfiltrated data to a remote IP after reading sensitive system file /etc/passwd, then deleted itself to evade detection. | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_10 | 32142B1F-0000-0000-0000-000000000020 | /home/admin/Downloads/firefox/crashreporter | Suspicious crashreporter process spawned from untrusted Downloads location and established network communication | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_10 | 81169128-0000-0000-0000-000000000020 | /home/admin/Downloads/firefox/crashreporter | Malicious crashreporter binary executed network communication and system reconnaissance after being spawned by suspicious Firefox binary | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_10 | A413041F-0000-0000-0000-000000000020 | /home/admin/Downloads/firefox/crashreporter | Suspicious crashreporter executable launched from Downloads folder, performed network connection and executed dbus-launch | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_10 | FB1F9E30-0000-0000-0000-000000000020 | /home/admin/profile | Malware profile binary executed and established C2 communication while spawning multiple deleted process instances | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | D1187E2D-0000-0000-0000-000000000020 | /home/admin/clean (deleted) | Malicious binary '/home/admin/clean' executed network exfiltration to external IP after process cloning and system directory access | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_10 | 8018A52C-0000-0000-0000-000000000020 | /home/admin/clean (deleted) | Deleted binary 'clean' established outbound connection to suspicious IP 161.116.88.72:80 after file system reconnaissance | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_10 | E913141F-0000-0000-0000-000000000020 | /home/admin/Downloads/firefox/crashreporter | Suspicious crashreporter binary executed from Downloads directory, spawned multiple instances and performed system reconnaissance | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_10 | 6818A92B-0000-0000-0000-000000000020 | /home/admin/clean | Malicious process /home/admin/clean established C2 communication with external IP 161.116.88.72 over HTTP while spawning multiple deleted clones | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | 79188C2C-0000-0000-0000-000000000020 | /home/admin/clean (deleted) | Suspicious process '/home/admin/clean' executed, cloned itself, accessed /root directory, and established outbound network connection before being deleted | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_10 | 29202531-0000-0000-0000-000000000020 | /home/admin/profile (deleted) | Compromised admin profile deleted after sensitive data exfiltration | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_12 | EB3597B7-0200-0000-0000-000000000020 | /home/admin/profile (deleted) | Deleted user profile after establishing outbound connection to external IP, indicating potential data exfiltration cleanup | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_12 | C2357BB6-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | Firefox native messaging host component executed reconnaissance and established outbound connection to suspicious external IP | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_12 | C1357AB6-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | Firefox native messaging host gtcache established outbound C2 communication to suspicious external IP | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | C935BBB6-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | Malicious Firefox native messaging host installation for persistent browser-based communication channel | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_12 | B73501B6-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | Firefox native messaging host component used to execute malicious shell commands and establish C2 communication | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | BD353EB6-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | Firefox native messaging host gtcache accessed system files and established network connection to external IP | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | EC3598B7-0200-0000-0000-000000000020 | /home/admin/profile (deleted) | Admin profile file deleted after suspicious network communication and log access | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | ED35A9B7-0200-0000-0000-000000000020 | /home/admin/profile (deleted) | Malicious actor deleted the /home/admin/profile file after exfiltrating data to a remote IP, indicating cleanup to conceal activity. | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_12 | 4A2B712B-0300-0000-0000-000000000020 | /home/admin/qt-opensource-linux-x64-5.10.1.run | Suspicious Qt installer downloaded to admin home directory and executed via bash | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_12 | C72B412E-0300-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | Malicious Firefox binary delivered via network connection to Downloads directory | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_13 | CD3CA6BD-0300-0000-0000-000000000020 | /usr/sbin/logrotate | logrotate spawned /bin/dash shell process to establish persistence through log manipulation | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_10 | 27071100-0000-0000-0000-000000000020 | /usr/bin/unity-2d-panel | Suspicious network reconnaissance activity from a legitimate system binary | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_12 | 8F3745BA-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | Firefox native messaging host hijacked to execute malicious shell commands and establish outbound C2 communication | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 033690B8-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | Firefox native messaging host hijacked to execute malicious shell commands via /bin/dash | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 0836A1B8-0200-0000-0000-000000000020 | /home/admin/profile (deleted) | Sensitive user profile data exfiltrated to external IP after being cloned and deleted locally | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_12 | 7737F1B9-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | Malicious Firefox native messaging host created to establish persistence and execute commands via dash shell | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | D137D4BA-0200-0000-0000-000000000020 | /home/admin/profile (deleted) | Sensitive profile data exfiltrated to external IP after file deletion | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_12 | 043694B8-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | Firefox native messaging host hijacked to execute malicious commands via /bin/dash shell | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 56361CB9-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | Firefox native messaging host created and used to execute malicious shell script that exfiltrated data to external IP | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_12 | 4036C6B8-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | Firefox native messaging host component executed network communication and spawned shell process | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_12 | 7837F1B9-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | Firefox native messaging host manipulation for persistent backdoor access | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | CB37BFBA-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | Firefox native messaging host registration for malicious payload execution | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_12 | D237D6BA-0200-0000-0000-000000000020 | /home/admin/profile (deleted) | Compromised admin profile cloned and used to exfiltrate data to external IP | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_12 | CD37C5BA-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | Firefox native messaging host hijacked to execute malicious shell commands and establish C2 communication | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 903745BA-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | Firefox native messaging host abused for privilege escalation and memory analysis | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | 293847BC-0200-0000-0000-000000000020 | /var/log/mail | Mail log process spawned a reconnaissance utility to gather system information | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_12 | 223838BC-0200-0000-0000-000000000020 | /home/admin/profile (deleted) | Subject /home/admin/profile was deleted after suspicious network activity and log manipulation | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | 54387BBE-0200-0000-0000-000000000020 | /home/admin/profile (deleted) | Sensitive profile data deleted after network transmission to external IP | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_13 | 1035ECB3-0200-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | Firefox binary executed from suspicious Downloads directory, attempting network communication on local port | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_13 | AD3C9CBD-0300-0000-0000-000000000020 | /usr/sbin/logrotate | Logrotate process spawned multiple dash shells in suspicious execution chain | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_13 | FE72D1F6-0300-0000-0000-000000000020 | /usr/bin/sudo | sudo process executed sysctl to modify kernel parameters and spawned a bash shell | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_13 | 2D492FDA-0300-0000-0000-000000000020 | /usr/bin/sudo | sudo executed sysctl to modify kernel parameters while spawning a bash shell, indicating privilege abuse for system manipulation | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_10 | 3B010E00-0000-0000-0000-000000000020 | /sbin/upstart-udev-bridge | Upstart-udev-bridge process engaged in suspicious network communication via LOCAL socket, potentially exploiting udev subsystem for privilege escalation | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_10 | D618C22D-0000-0000-0000-000000000020 | /home/admin/clean (deleted) | Suspicious deletion of a system cleaning script after accessing shared system directories | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_10 | 7E18A32C-0000-0000-0000-000000000020 | /home/admin/clean (deleted) | Malicious executable 'clean' was executed from /home/admin/ directory and subsequently deleted to hide evidence | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_10 | 1A20AE30-0000-0000-0000-000000000020 | /home/admin/profile (deleted) | Deleted user profile file was exfiltrated to external IP address 161.116.88.72 over HTTP | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_10 | 78188B2C-0000-0000-0000-000000000020 | /home/admin/clean (deleted) | A suspicious process 'clean' was deleted after establishing an outbound connection to a remote IP, indicating potential cleanup after data exfiltration. | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_10 | 8718032D-0000-0000-0000-000000000020 | /home/admin/clean (deleted) | Deleted executable 'clean' established network connection to external IP before removal | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_10 | CE186C2D-0000-0000-0000-000000000020 | /home/admin/clean (deleted) | Malicious executable 'clean' was created in admin's home directory, executed to establish outbound C2 communication, then deleted to evade detection | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | 7F18A52C-0000-0000-0000-000000000020 | /home/admin/clean (deleted) | Process '/home/admin/clean' deleted after establishing an outbound network connection to a remote IP, indicating potential cleanup after data exfiltration or payload delivery. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | 84169128-0000-0000-0000-000000000020 | /home/admin/Downloads/firefox/crashreporter | Suspicious Firefox crashreporter binary executed from Downloads directory and initiated network communication | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_10 | A213041F-0000-0000-0000-000000000020 | /home/admin/Downloads/firefox/crashreporter | Malicious crashreporter binary executed from suspicious Downloads location, spawned multiple child processes and performed system reconnaissance | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_10 | EB13141F-0000-0000-0000-000000000020 | /home/admin/Downloads/firefox/crashreporter | Suspicious Firefox crashreporter binary executed from Downloads directory, performed network connection and spawned D-Bus launcher | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_10 | 6918A92B-0000-0000-0000-000000000020 | /home/admin/clean | Malicious process '/home/admin/clean' established outbound network communication to suspicious external IP while attempting to gather system information | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | 8318AC2C-0000-0000-0000-000000000020 | /home/admin/clean (deleted) | Subject '/home/admin/clean (deleted)' executed network communication to a remote IP after cloning itself and accessing system directory /etc, indicating potential C2 activity. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | 7D18A12C-0000-0000-0000-000000000020 | /home/admin/clean (deleted) | Suspicious process '/home/admin/clean' executed, cloned itself, accessed sensitive directory /root/Documents, then established outbound network connection before being deleted | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_10 | 1B20AF30-0000-0000-0000-000000000020 | /home/admin/profile (deleted) | Sensitive profile data deleted after outbound network transfer to suspicious external IP | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_10 | 8118AB2C-0000-0000-0000-000000000020 | /home/admin/clean (deleted) | Malicious executable '/home/admin/clean' was executed, established outbound C2 connection, then deleted to cover tracks | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | 26200C31-0000-0000-0000-000000000020 | /home/admin/profile (deleted) | Malicious process deleted its profile file after exfiltrating data to external IP | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_10 | 7B18A02C-0000-0000-0000-000000000020 | /home/admin/clean (deleted) | A deleted executable '/home/admin/clean' was cloned and then used to send network traffic to a remote IP address. | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | 7135AAB4-0200-0000-0000-000000000020 | /home/admin/profile (deleted) | Deleted user profile after establishing outbound connection to suspicious external IP | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_10 | A113041F-0000-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | Firefox binary executed from suspicious Downloads location, spawned crash reporter processes, and wrote crash data to Firefox profile | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_12 | C43590B6-0200-0000-0000-000000000020 | /home/admin/profile (deleted) | Sensitive user profile file deleted after data exfiltration to external IP | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_10 | 80370C6E-64B2-A174-5848-500000000040 | 128.55.12.110:45668->161.116.88.72:80 | Suspected data exfiltration of admin profile information to external IP 161.116.88.72 via HTTP | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_12 | C835BAB6-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | Firefox native messaging host registration for suspicious 'gtcache' component, enabling persistent browser-based command execution | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | C6359FB6-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | Firefox native messaging host hijacked to establish C2 communication via /bin/dash spawning network connection | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | BC353DB6-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | Firefox native messaging host component executed /bin/dash to clone a process and read /etc/passwd while establishing outbound network connection to suspicious IP | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | B43501B6-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/pass_mgr | Firefox native messaging host registration for password manager manipulation | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | C735BAB6-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | Firefox native messaging host gtcache executed by /bin/dash to establish outbound network connection to suspicious IP | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | 80370C6E-64B2-A174-5848-500000000040 | 128.55.12.110:45668->161.116.88.72:80 | See graph-specific section | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | 8F0C800F-0000-0000-0000-000000000020 | /usr/bin/dbus-launch | D-Bus launch process establishing covert communication channel via local socket | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_12 | F335D6B7-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | Firefox native messaging host configuration file modification to establish persistence through browser extensions | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_10 | D241214E-0000-0000-0000-000000000020 | /usr/bin/sudo | Sudo process modified kernel memory parameters and spawned bash shell with elevated privileges | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | 80370C6E-39C2-9299-4497-500000000040 | 128.55.12.110:49721->146.153.68.151:80 | Malicious Firefox extension 'gtcache' established C2 channel via /bin/dash to external IP 146.153.68.151 over HTTP | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | CA35BBB6-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | Firefox native messaging host component executed suspicious processes including shell access and network communications | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_12 | FB34ECB3-0200-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | A suspicious Firefox binary executed from a non-standard Downloads location, forked 91 child processes, and attempted network communication to localhost. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_12 | FB1F9E30-0000-0000-0000-000000000020 | /home/admin/profile | See graph-specific section | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | 3536B9B8-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | A Firefox native messaging host configuration file was used to execute /bin/dash, which then initiated a network connection to a suspicious external IP. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_12 | 0100D00F-1425-1E00-0000-000048F78F1C | /var/log | Malicious process accessed /var/log directory to potentially tamper with or exfiltrate log files | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_12 | 9F376ABA-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | Malicious Firefox native messaging host registration for persistence and data exfiltration | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_12 | 5336F2B8-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | Firefox native messaging host hijacked to execute malicious shared object and establish outbound C2 connection | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | A1377EBA-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | Firefox native messaging host hijacked to execute malicious shell script that establishes C2 communication | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | EE35ABB7-0200-0000-0000-000000000020 | /home/admin/profile (deleted) | Malicious actor deleted the admin profile after exfiltrating data to external IP | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_12 | 0A36B3B8-0200-0000-0000-000000000020 | /home/admin/profile (deleted) | Compromised user profile file deleted after exfiltration attempt to external IP | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_12 | F235D6B7-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | Firefox native messaging host manipulation for persistent malware execution | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_12 | 55361BB9-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | Firefox native messaging host configuration modified to establish persistence through browser extension communication | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | 07369EB8-0200-0000-0000-000000000020 | /home/admin/profile (deleted) | Deleted user profile used to exfiltrate data to external IP via HTTP connection | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_12 | 3F36C5B8-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | Firefox native messaging host component established outbound connection to suspicious IP address | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_12 | 01368CB8-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | Firefox native messaging host directory used for persistence and command execution via cloned shell process | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | CA37B9BA-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | Firefox native messaging host gtcache used to execute /bin/dash and initiate outbound network communication to a remote IP | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 0100D00F-A000-0400-0000-00004870FC18 | /bin/uname | Legitimate system utility /bin/uname was executed 1,076+ times by multiple shell processes, indicating systematic reconnaissance of system information | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_12 | D037D3BA-0200-0000-0000-000000000020 | /home/admin/profile (deleted) | Sensitive system file access followed by outbound network transmission after profile deletion | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_12 | C337B3BA-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | Malicious Firefox native messaging host registration to maintain persistent access | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | C437B3BA-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | Malicious Firefox native messaging host executed /bin/dash to spawn a shell and performed memory introspection via /proc/14228/maps, while establishing both local SSH tunneling and external C2 communication. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | CE37C9BA-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | Firefox native messaging host component gtcache was leveraged to execute /bin/dash and establish outbound network communication to suspicious external IP | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | 03000000-98CA-0C00-0000-000000000000 | /proc/13776/maps | Process memory mapping analysis to identify browser extension manipulation capabilities | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | 1D38E3BB-0200-0000-0000-000000000020 | /home/admin/profile (deleted) | Attacker cloned user profile after establishing external C2 connection, then deleted it to cover tracks | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 23383FBC-0200-0000-0000-000000000020 | /home/admin/profile (deleted) | Admin profile file deleted after establishing outbound connection to suspicious external IP | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | DE263D1A-0300-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | Suspicious Firefox binary executed from non-standard Downloads directory, establishing local network communication | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_12 | 45280B21-0300-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | Firefox binary executed from unusual Downloads directory established network communication to localhost port 0 | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 0B290526-0300-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | Firefox executable placed in atypical download directory and attempting network communication | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | C8294E28-0300-0000-0000-000000000020 | /usr/bin/rsync | rsync process executed by sshd wrote a suspicious file masquerading as Qt installer | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_12 | 55387DBE-0200-0000-0000-000000000020 | /home/admin/profile (deleted) | Deleted user profile directory after establishing outbound network connection to suspicious external IP | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_12 | 452B712B-0300-0000-0000-000000000020 | /home/admin/qt-opensource-linux-x64-5.10.1.run | Suspicious Qt installer execution performing system reconnaissance and network communication | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_13 | C037A0BA-0200-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | A suspicious Firefox binary executed from a non-standard user Downloads directory, initiating a network connection. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_13 | 403539B4-0200-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | Firefox binary executed from suspicious Downloads location and wrote temporary thumbnail file to browser cache | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_13 | 943D25C0-0300-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | Malicious Firefox binary executed from suspicious Downloads location, performing local network reconnaissance and system fingerprinting | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_13 | 1635ECB3-0200-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | Firefox binary executed from suspicious Downloads directory and spawned multiple clones of itself | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_13 | 6A21ED22-0400-0000-0000-000000000020 | /usr/bin/sudo | /usr/bin/sudo was used to execute sysctl with elevated privileges, modifying kernel parameters and spawning a bash shell | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_10 | 80370C6E-AAB0-A174-5848-500000000040 | 128.55.12.110:45226->161.116.88.72:80 | Malicious process /home/admin/clean established outbound HTTP connection to external IP 161.116.88.72 after receiving data, indicating potential data exfiltration | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_10 | 1A06D3A8-0000-0000-0000-000000000020 | /usr/bin/python2.7 | Python interpreter spawning child process and accessing SaltStack infrastructure files for potential command execution | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 0100D00F-A60F-2400-0000-0000A43DD030 | /tmp/memtrace.so | Malicious shared library /tmp/memtrace.so registered as Firefox native messaging host to maintain persistence | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_12 | B53501B6-0200-0000-0000-000000000020 | /bin/dash | /bin/dash executed malicious Firefox extension component and spawned multiple processes while establishing network connections to suspicious external IP | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_12 | B33501B6-0200-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | Firefox binary in suspicious Downloads location communicated with external IP and spawned password management utility that accessed credential files | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_10 | D141214E-0000-0000-0000-000000000020 | /bin/bash | /bin/bash spawned by SSH session executed sudo to gain elevated privileges | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | 0100D00F-A84B-1E00-0000-000049134A16 | /var/log/wdev | Malicious file /var/log/wdev used to maintain persistence by writing to Firefox native messaging hosts directory and accessing deleted profile data | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_12 | 03000000-6615-0000-0000-000000000000 | /proc/570/cmdline | Process command line inspection revealing execution of bash processes with suspicious file access patterns | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 0100D00F-A84B-1E00-0000-00008C1CB31C | /var/log/mail | Malware accessed and potentially modified mail log file to hide command and control communications or exfiltration activity | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | C7294E28-0300-0000-0000-000000000020 | /usr/sbin/sshd | SSHD process spawned an unexpected rsync process, indicating potential abuse of SSH for data exfiltration or internal propagation | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_12 | 0100D00F-5FC5-0600-0000-00008441BC36 | /home/admin/.qt-opensource-linux-x64-5.10.1.run.XhFAC2 | Suspicious Qt installer file executed by bash with rsync activity, indicating potential payload deployment | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_12 | 0100D00F-B700-2800-0000-00002BDE0334 | /etc/firefox/native-messaging-hosts/gtcache | Firefox native messaging host file created for persistence through browser extensions | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | 80370C6E-4396-8D2B-B0CB-500000000040 | 128.55.12.110:38467->141.43.176.203:80 | Internal host 128.55.12.110 established an outbound HTTP connection from a high port to external IP 141.43.176.203, initiated by a suspicious Firefox binary in a non-standard Downloads directory, indicating potential malware communication. | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | 0100D00F-0D01-2800-0000-00000A315129 | /etc/firefox/native-messaging-hosts/passwordfile.dat | Firefox browser instances from suspicious download location repeatedly accessing and writing to password storage file in native messaging hosts directory | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | 0100D00F-1D12-1E00-0000-00009F8F0C12 | /var/log/xdev | Malicious file /var/log/xdev harvested browser credentials from deleted admin profile for credential access and persistence | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | 980A5F85-0200-0000-0000-000000000020 | /home/admin/profile (deleted) | Malicious process conducted system reconnaissance by scanning /proc filesystem and reading sensitive system files, then exfiltrated data to external IP | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_10 | 2F142B1F-0000-0000-0000-000000000020 | /home/admin/Downloads/firefox/crashreporter | Suspicious crashreporter binary executed from non-standard Firefox download location, spawning clones and gathering system information | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | CC3499B3-0200-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | Firefox binary executed from suspicious Downloads location and wrote to native messaging hosts configuration | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | EF34BCB3-0200-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | Malicious Firefox binary executed from user downloads directory, manipulated Firefox native messaging configuration to execute password manager malware | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | CD34A2B3-0200-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | Firefox binary executed from suspicious Downloads location and accessed password management files | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | 0100D00F-0A01-2800-0000-00006A2F0F27 | /etc/firefox/native-messaging-hosts/pass_mgr | Malicious browser extension registration file created in Firefox native messaging hosts directory to maintain persistent access | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | A7737D73-0200-0000-0000-000000000020 | /bin/bash | /bin/bash spawned a child process that executed /bin/uname to gather system reconnaissance information | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_12 | 423539B4-0200-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | Suspicious Firefox binary execution from non-standard Downloads directory indicating potential malware deployment | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_10 | 5818FF2A-0000-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | Malicious Firefox binary delivered to Downloads folder via suspicious download activity | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_10 | 0A00063C-D141-0A00-063C-000000000040 | NETLINK:16849->NETLINK:0 | Malicious /bin/bash process established Netlink socket communication (PID 16849) for covert C2 channel | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_13 | BD125E13-0400-0000-0000-000000000020 | /usr/bin/sudo | Sudo process modified kernel memory management parameter (/proc/sys/vm/dirty_ratio) while accessing sensitive system files including /etc/passwd and process file descriptors | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |

## Per-Graph Reports

### Graph graph_10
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

### Graph graph_12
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

### Graph graph_13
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
