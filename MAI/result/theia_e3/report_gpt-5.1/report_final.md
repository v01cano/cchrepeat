# Final Attack Summary

## IOC Catalog

| Graph | Node UUID | Label | Attack Story | Suggested Defense |
| --- | --- | --- | --- | --- |
| graph_12 | C835BAB6-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | The binary masquerading as a Firefox native-messaging host (/etc/firefox/native-messaging-hosts/gtcache) spawns from /bin/dash and establishes outbound HTTP communication to a remote host (146.153.68.151:80), consistent with a backdoor or C2 beacon. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | 7B18A02C-0000-0000-0000-000000000020 | /home/admin/clean (deleted) | The deleted process /home/admin/clean initiated outbound network communication from 128.55.12.110:45226 to 161.116.88.72:80, likely acting as a transient C2 or exfiltration client before being removed. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | 7D18A12C-0000-0000-0000-000000000020 | /home/admin/clean (deleted) | The deleted process '/home/admin/clean' accessed '/root/Documents' and then sent data over HTTP to 161.116.88.72:80, indicating document theft and outbound exfiltration. | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_12 | 7135AAB4-0200-0000-0000-000000000020 | /home/admin/profile (deleted) | The deleted process "/home/admin/profile" established outbound network communications to 161.116.88.72:80 from 128.55.12.110:45668, indicating possible C2 traffic from a transient/malicious binary that was later removed. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | 7E18A32C-0000-0000-0000-000000000020 | /home/admin/clean (deleted) | /home/admin/clean (deleted) established outbound HTTP traffic to 161.116.88.72:80 from host 128.55.12.110, indicative of C2 beaconing or data exfiltration immediately prior to the process being removed. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | 1A20AE30-0000-0000-0000-000000000020 | /home/admin/profile (deleted) | The deleted process "/home/admin/profile" established an outbound network connection from 128.55.12.110:45668 to 161.116.88.72:80, indicative of command-and-control style activity before the process was removed. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | 26200C31-0000-0000-0000-000000000020 | /home/admin/profile (deleted) | The deleted process /home/admin/profile exfiltrated or relayed data over HTTP to remote host 161.116.88.72:80 while also writing to /var/log/xdev to potentially hide or stage activity. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | D241214E-0000-0000-0000-000000000020 | /usr/bin/sudo | /usr/bin/sudo is used to spawn /sbin/sysctl and modify the kernel dirty_ratio parameter via /proc/sys/vm/dirty_ratio, indicating privileged tampering with system memory-write behavior. | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | C735BAB6-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | A suspicious Firefox native messaging host binary (/etc/firefox/native-messaging-hosts/gtcache) spawned from /bin/dash and initiated outbound HTTP traffic to a remote IP over port 80, indicating potential command-and-control or data exfiltration activity via a browser integration mechanism. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | C2357BB6-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | The gtcache native-messaging host process, spawned from /bin/dash, accessed /etc/passwd and /etc/group repeatedly and then initiated an outbound HTTP connection to 146.153.68.151:80, consistent with credential/user enumeration followed by exfiltration or beaconing. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | ED35A9B7-0200-0000-0000-000000000020 | /home/admin/profile (deleted) | The deleted process `/home/admin/profile (deleted)` wrote to suspicious log-like files and then sent data over HTTP to 161.116.88.72:80, indicating outbound exfiltration activity from a likely tampered binary. | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_12 | 01368CB8-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | Malicious native-messaging host process /etc/firefox/native-messaging-hosts/gtcache, spawned from /bin/dash, accessed /var/log and initiated HTTP traffic from 128.55.12.110:49721 to 146.153.68.151:80, consistent with log exfiltration or covert C2 over web traffic. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 3F36C5B8-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | /etc/firefox/native-messaging-hosts/gtcache (a suspicious native-messaging host) spawns /bin/dash, which then initiates outbound HTTP traffic to 146.153.68.151:80, indicating interactive remote control via a browser-integrated backdoor. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 3536B9B8-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | The malicious Firefox native messaging host /etc/firefox/native-messaging-hosts/gtcache, spawned from /bin/dash, establishes outbound HTTP communication to 146.153.68.151:80, likely acting as a stealthy command-and-control channel. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 0836A1B8-0200-0000-0000-000000000020 | /home/admin/profile (deleted) | The deleted subject "/home/admin/profile" established outbound network communication from 128.55.12.110 to 161.116.88.72:80, consistent with a beacon or C2 callback, and then was cloned, indicating active use and evasive cleanup. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 7737F1B9-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | A suspicious Firefox native messaging host binary (/etc/firefox/native-messaging-hosts/gtcache) spawned from /bin/dash and initiated outbound HTTP traffic to 146.153.68.151:80, consistent with a command-and-control beacon or data exfiltration channel. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_13 | 012CAB42-0400-0000-0000-000000000020 | /usr/bin/sudo | A root-privileged /usr/bin/sudo session spawned an interactive /bin/bash shell and used /sbin/sysctl to modify /proc/sys/vm/dirty_ratio, directly changing kernel writeback behavior from an interactive terminal. | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_13 | AD3C9CBD-0300-0000-0000-000000000020 | /usr/sbin/logrotate | /usr/sbin/logrotate was exploited to spawn /bin/dash shells, indicating abuse of a scheduled maintenance utility for arbitrary code execution. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_10 | 8318AC2C-0000-0000-0000-000000000020 | /home/admin/clean (deleted) | The deleted process "/home/admin/clean" established outbound HTTP traffic from 128.55.12.110 to 161.116.88.72:80, likely functioning as a network beacon or C2 channel before being removed. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | 1B20AF30-0000-0000-0000-000000000020 | /home/admin/profile (deleted) | /home/admin/profile (deleted) established outbound HTTP C2 traffic while accessing /var/log, then the subject was deleted to cover its tracks. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | FC1F9E30-0000-0000-0000-000000000020 | /home/admin/profile | /home/admin/profile cloned and then queried /sys/devices/system/cpu/online while maintaining an active HTTP connection, consistent with environment reconnaissance by a potentially malicious process. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_10 | CE186C2D-0000-0000-0000-000000000020 | /home/admin/clean (deleted) | The deleted process /home/admin/clean established outbound network communication from 128.55.12.110 to 161.116.88.72 over TCP port 80, likely acting as a covert C2/beaconing client before terminating. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | C43590B6-0200-0000-0000-000000000020 | /home/admin/profile (deleted) | The deleted process /home/admin/profile established an outbound network connection from 128.55.12.110:45668 to 161.116.88.72:80, consistent with a potential C2 beacon or data exfiltration channel before the process was removed. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | 8718032D-0000-0000-0000-000000000020 | /home/admin/clean (deleted) | The deleted process '/home/admin/clean' established outbound HTTP communication from 128.55.12.110 to 161.116.88.72:80, indicating possible command-and-control traffic before the binary was removed. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | D0187D2D-0000-0000-0000-000000000020 | /home/admin/clean (deleted) | The suspicious binary /home/admin/clean (deleted) established outbound network communication from 128.55.12.110:45226 to 161.116.88.72:80, consistent with malware maintaining command-and-control over HTTP while attempting to evade detection by deleting its on-disk image. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | CD186B2D-0000-0000-0000-000000000020 | /home/admin/clean (deleted) | The deleted process "/home/admin/clean" established outbound network communication from 128.55.12.110 to 161.116.88.72 over TCP port 80, indicating it was likely acting as a C2 beacon or exfiltration agent before being removed. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | D518C12D-0000-0000-0000-000000000020 | /home/admin/clean (deleted) | The deleted process "/home/admin/clean" initiated outbound network traffic to 161.116.88.72:80, consistent with a concealed command-and-control beacon or data exfiltration channel. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | CE37C9BA-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | /etc/firefox/native-messaging-hosts/gtcache, likely a masquerading native-messaging host, spawns /bin/dash and initiates outbound HTTP traffic to 146.153.68.151:80, consistent with a C2 backdoor using the browser as a pivot. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | D037D3BA-0200-0000-0000-000000000020 | /home/admin/profile (deleted) | The deleted process /home/admin/profile read /etc/passwd and then sent data over HTTP (port 80) to 161.116.88.72, indicating credential harvesting or system enumeration followed by exfiltration to a remote server. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 1D38E3BB-0200-0000-0000-000000000020 | /home/admin/profile (deleted) | The deleted process /home/admin/profile cloned itself, accessed /var/log, and sent data over HTTP to 161.116.88.72:80, indicating log exfiltration or covert communication from a likely removed backdoor. | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_12 | 273847BC-0200-0000-0000-000000000020 | /home/admin/profile (deleted) | The deleted /home/admin/profile process exfiltrated data over HTTP to 161.116.88.72:80 while writing to a suspicious pseudo-device /dev/glx_alsa_675 and cloning itself, indicating an evasive C2/exfiltration tool running under the admin account. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 223838BC-0200-0000-0000-000000000020 | /home/admin/profile (deleted) | The deleted /home/admin/profile process exfiltrated data over HTTP to 161.116.88.72:80 while tampering with /var/log/mail to obscure its activity. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_13 | FE72D1F6-0300-0000-0000-000000000020 | /usr/bin/sudo | A sudo process, spawned from /bin/bash, executes /sbin/sysctl to modify the kernel VM setting /proc/sys/vm/dirty_ratio, indicating privileged tampering with system memory writeback behavior. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_10 | 8018A52C-0000-0000-0000-000000000020 | /home/admin/clean (deleted) | The deleted process /home/admin/clean established outbound HTTP traffic from 128.55.12.110 to 161.116.88.72:80, consistent with command-and-control communication before the process was removed. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | 32220A33-0000-0000-0000-000000000020 | /home/admin/profile (deleted) | The deleted process /home/admin/profile established an outbound network connection from 128.55.12.110:45668 to 161.116.88.72:80 and then cloned itself, indicating a likely attempt to persist or scale its activity while exfiltrating or receiving command data. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | BD353EB6-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | /etc/firefox/native-messaging-hosts/gtcache exfiltrates local account and process information to 146.153.68.151:80 over an outbound HTTP connection. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | BC353DB6-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | /etc/firefox/native-messaging-hosts/gtcache, spawned from /bin/dash, read /etc/passwd and then sent data over HTTP (port 80) to 146.153.68.151, indicating credential/user-enumeration data being exfiltrated to a remote server. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | 8118AB2C-0000-0000-0000-000000000020 | /home/admin/clean (deleted) | The deleted process /home/admin/clean established outbound network communication from 128.55.12.110:45226 to 161.116.88.72:80 and then cloned itself, behavior consistent with a transient C2/loader component attempting to evade forensics. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | 29202531-0000-0000-0000-000000000020 | /home/admin/profile (deleted) | A deleted process '/home/admin/profile' cloned, accessed /etc/passwd, and then sent data over HTTP to 161.116.88.72:80, indicating credential harvesting followed by exfiltration to an external server. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | 78188B2C-0000-0000-0000-000000000020 | /home/admin/clean (deleted) | The deleted process "/home/admin/clean" initiated outbound network communication from 128.55.12.110:45226 to 161.116.88.72:80, indicating a likely C2 beacon or data exfiltration by a transient malicious binary. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | B73501B6-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | A Firefox native-messaging host binary at /etc/firefox/native-messaging-hosts/gtcache, spawned via /bin/dash, reads /sys/devices/system/cpu/online to fingerprint available CPU cores while maintaining HTTP communication to 146.153.68.151:80. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_10 | D1187E2D-0000-0000-0000-000000000020 | /home/admin/clean (deleted) | The deleted process `/home/admin/clean` established outbound HTTP communication from 128.55.12.110:45226 to 161.116.88.72:80, likely acting as a transient C2 or data exfiltration client before being removed. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | 79188C2C-0000-0000-0000-000000000020 | /home/admin/clean (deleted) | The deleted process /home/admin/clean established outbound HTTP network communication from 128.55.12.110 to 161.116.88.72:80 while also accessing the /root directory, indicating likely backdoor or data exfiltration behavior under the guise of a benign-sounding binary. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | B43501B6-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/pass_mgr | A Firefox native messaging host binary at /etc/firefox/native-messaging-hosts/pass_mgr was launched by a non-standard Firefox installation and immediately spawned /bin/dash shells, indicating abuse of the native messaging interface to execute a system shell. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_12 | C1357AB6-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | A Firefox native messaging host binary at /etc/firefox/native-messaging-hosts/gtcache, spawned via /bin/dash, establishes outbound network communication to 146.153.68.151:80, consistent with a covert C2 backchannel masquerading as a browser integration component. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | EB3597B7-0200-0000-0000-000000000020 | /home/admin/profile (deleted) | The deleted process '/home/admin/profile' established an outbound network connection from 128.55.12.110:45668 to 161.116.88.72:80, consistent with command-and-control or data exfiltration activity, and was subsequently removed from disk to evade detection. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | 7F18A52C-0000-0000-0000-000000000020 | /home/admin/clean (deleted) | The deleted binary /home/admin/clean established an outbound HTTP connection to 161.116.88.72:80, likely for command-and-control or data exfiltration, and then was removed to cover its tracks. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | B53501B6-0200-0000-0000-000000000020 | /bin/dash | /bin/dash, spawned from a malicious Firefox native messaging host, establishes HTTP-based C2 over 128.55.12.110:49721->146.153.68.151:80 while forking multiple helper processes. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 0100D00F-1425-1E00-0000-000048F78F1C | /var/log | See graph-specific section | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | C6359FB6-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | A malicious Firefox native-messaging host binary installed at /etc/firefox/native-messaging-hosts/gtcache spawned a /bin/dash shell that established outbound HTTP-based communication to 146.153.68.151:80, consistent with an interactive command-and-control channel. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | EC3598B7-0200-0000-0000-000000000020 | /home/admin/profile (deleted) | The deleted process /home/admin/profile established outbound HTTP communication to 161.116.88.72:80 while accessing /var/log, consistent with a log-snooping agent exfiltrating or beaconing data to an external host. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 033690B8-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | A Firefox native messaging host binary at /etc/firefox/native-messaging-hosts/gtcache, spawned via /bin/dash, initiated outbound HTTP traffic to 146.153.68.151:80, consistent with a backdoor using the native messaging mechanism for command-and-control. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 5336F2B8-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | A process masquerading as a Firefox native messaging host at /etc/firefox/native-messaging-hosts/gtcache spawned /bin/dash, wrote a shared object to /tmp/memtrace.so, and communicated over HTTP to 146.153.68.151:80, indicating installation of a memory‑tracing payload and command channel. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | EE35ABB7-0200-0000-0000-000000000020 | /home/admin/profile (deleted) | The deleted process /home/admin/profile cloned itself, accessed /var/log, and initiated outbound HTTP traffic from 128.55.12.110:45668 to 161.116.88.72:80, consistent with a log-scraping beacon communicating with a remote server. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | C935BBB6-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | A Firefox native-messaging host binary masquerading as /etc/firefox/native-messaging-hosts/gtcache spawns a /bin/dash shell and initiates outbound HTTP traffic to 146.153.68.151:80, consistent with an interactive command-and-control backdoor. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | F335D6B7-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | A Firefox native-messaging host binary at /etc/firefox/native-messaging-hosts/gtcache, spawned via /bin/dash, sends outbound HTTP traffic while writing to an unusual device file and touching a suspicious log file, indicating use as a lightweight C2/implant component. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | F235D6B7-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | A process masquerading as a Firefox native-messaging host (/etc/firefox/native-messaging-hosts/gtcache), spawned from /bin/dash, established outbound network communication to a remote host over HTTP, consistent with command-and-control beaconing. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | F135CDB7-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | The malicious Firefox native-messaging host binary /etc/firefox/native-messaging-hosts/gtcache, spawned via /bin/dash, establishes outbound HTTP traffic to 146.153.68.151:80, consistent with command-and-control beaconing. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | FB1F9E30-0000-0000-0000-000000000020 | /home/admin/profile | See graph-specific section | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | 043694B8-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | A Firefox native-messaging host binary at /etc/firefox/native-messaging-hosts/gtcache, spawned from /bin/dash, opens /var/log and initiates outbound HTTP traffic to 146.153.68.151:80, consistent with a backdoor using the browser integration channel for command-and-control. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 07369EB8-0200-0000-0000-000000000020 | /home/admin/profile (deleted) | The deleted subject /home/admin/profile established an outbound network connection from 128.55.12.110:45668 to 161.116.88.72:80, consistent with beaconing or C2 traffic, after which the subject was cloned and the original deleted. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 8F3745BA-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | /etc/firefox/native-messaging-hosts/gtcache, spawned via /bin/dash, establishes outbound HTTP traffic (port 80) to remote host 146.153.68.151, consistent with a native-messaging backdoor using Firefox’s extension channel for C2. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 4036C6B8-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | A process masquerading as a Firefox native messaging host (/etc/firefox/native-messaging-hosts/gtcache) spawned from /bin/dash and opened /tmp while initiating outbound HTTP traffic to 146.153.68.151:80, consistent with a lightweight C2 or data staging component. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 0A36B3B8-0200-0000-0000-000000000020 | /home/admin/profile (deleted) | /home/admin/profile (deleted) established outbound network communication to 161.116.88.72:80, indicating possible command-and-control traffic followed by process termination or cleanup. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 55361BB9-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | A Firefox native-messaging host binary at /etc/firefox/native-messaging-hosts/gtcache, spawned from /bin/dash, establishes outbound HTTP communication to 146.153.68.151:80, indicating use of a masquerading host for command-and-control traffic. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | B33501B6-0200-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | /home/admin/Downloads/firefox/firefox spawns a password-stealing helper and reads a Firefox-native password store file, indicating credential harvesting via a rogue native-messaging host. | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | 56361CB9-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | Malicious Firefox native-messaging host process "/etc/firefox/native-messaging-hosts/gtcache" loads /tmp/memtrace.so, writes to a pseudo-device /dev/glx_alsa_675, and sends HTTP traffic from 128.55.12.110:49721 to 146.153.68.151:80, indicating a stealthy C2 channel using a browser integration. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | CA35BBB6-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | A Firefox native messaging host binary (/etc/firefox/native-messaging-hosts/gtcache) spawned via /bin/dash, read another process’s /proc/1226/maps, wrote to a suspicious device file (/dev/glx_alsa_675), and communicated over HTTP to 146.153.68.151:80, consistent with a stealthy C2/loader component abusing the Firefox native messaging host path. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 9F376ABA-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | A suspicious Firefox native messaging host binary (/etc/firefox/native-messaging-hosts/gtcache) spawned a /bin/dash shell that initiated outbound HTTP traffic to 146.153.68.151:80, indicating possible command-and-control activity via a browser-integrated backdoor. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | C337B3BA-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | A fraudulent Firefox native-messaging host binary (/etc/firefox/native-messaging-hosts/gtcache) spawned via /bin/dash establishes outbound HTTP traffic to 146.153.68.151:80, indicating command-and-control style communications from a privileged configuration path. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | CB37BFBA-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | The malicious native messaging host /etc/firefox/native-messaging-hosts/gtcache (running under /bin/dash) opens an outbound HTTP connection to 146.153.68.151:80, consistent with a backdoor or C2 beacon established via a Firefox native-messaging implant. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | A1377EBA-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | A Firefox native messaging host binary at /etc/firefox/native-messaging-hosts/gtcache, spawned from /bin/dash, opens /tmp and initiates outbound HTTP traffic to 146.153.68.151:80 from 128.55.12.110:49721, consistent with a covert C2 or data exfiltration channel. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | CA37B9BA-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | A Firefox native messaging host binary at /etc/firefox/native-messaging-hosts/gtcache, spawned from /bin/dash, opens /tmp and initiates outbound HTTP traffic to 146.153.68.151:80 from 128.55.12.110:49721, consistent with a headless backdoor using the browser plugin channel for C2. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | C437B3BA-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | A Firefox native-messaging host binary at /etc/firefox/native-messaging-hosts/gtcache, running as a shell-like process, injects a shared object from /tmp (memtrace.so), inspects another process’s /proc mappings, and maintains local SSH and outbound HTTP communications, indicating a stealthy backdoor or monitoring implant executing on the system. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_12 | 23383FBC-0200-0000-0000-000000000020 | /home/admin/profile (deleted) | The deleted process '/home/admin/profile' established an outbound network connection from 128.55.12.110:45668 to 161.116.88.72:80, consistent with a possible C2 or exfiltration channel, and then was cloned and later deleted to obscure its activity. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | CD37C5BA-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | A process masquerading as a Firefox native messaging host (/etc/firefox/native-messaging-hosts/gtcache) spawned from /bin/dash, accessed /tmp, and initiated outbound HTTP communication to 146.153.68.151:80, indicating use of the native-messaging host path as a persistence/launch point for a C2 beacon. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | D137D4BA-0200-0000-0000-000000000020 | /home/admin/profile (deleted) | /home/admin/profile (deleted) established outbound network communication to 161.116.88.72:80 and then was cloned, suggesting an external C2-driven process that was later removed to cover tracks. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | D237D6BA-0200-0000-0000-000000000020 | /home/admin/profile (deleted) | The deleted /home/admin/profile process cloned itself, accessed /var/log, and initiated an outbound HTTP connection from 128.55.12.110:45668 to 161.116.88.72:80, indicative of a log-snooping agent exfiltrating or beaconing to a remote server. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 54387BBE-0200-0000-0000-000000000020 | /home/admin/profile (deleted) | The deleted /home/admin/profile process cloned itself and sent outbound HTTP traffic to 161.116.88.72 over port 80 while accessing /var/log, indicating a likely backdoor or C2 beacon running under an admin user profile. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | 0100D00F-44C5-0600-0000-00006E15B00E | /home/admin/clean | A Firefox binary in /home/admin/Downloads/firefox/firefox opened and wrote to the file /home/admin/clean, which was then executed as a program, indicating a potentially dropped and run payload. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_12 | 903745BA-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | The malicious Firefox native messaging host binary /etc/firefox/native-messaging-hosts/gtcache exploits its browser persistence to spawn /bin/dash, inspect another process’s memory mappings via /proc/14204/maps, and load /tmp/memtrace.so, enabling in‑memory credential theft (likely from an SSH session on localhost:22) and exfiltration over HTTP. | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_12 | 0100D00F-1D12-1E00-0000-00009F8F0C12 | /var/log/xdev | The malicious native‑messaging host process /etc/firefox/native-messaging-hosts/gtcache opened and read the log file /var/log/xdev to harvest and potentially tamper with activity records, including data tied to the now-deleted /home/admin/profile session. | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_12 | 55387DBE-0200-0000-0000-000000000020 | /home/admin/profile (deleted) | The deleted process /home/admin/profile established outbound network communication from 128.55.12.110 to 161.116.88.72 over TCP port 80, consistent with beaconing or C2 traffic, and was subsequently cloned before deletion. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | 0100D00F-1425-1E00-0000-000048F78F1C | /var/log | A deleted user-space process (/home/admin/profile) opened and inspected the /var/log directory, likely to survey existing system and application logs prior to further malicious activity or log tampering. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_13 | BD125E13-0400-0000-0000-000000000020 | /usr/bin/sudo | /usr/bin/sudo (spawned from /bin/bash) is used with elevated privileges to execute /sbin/sysctl and write to /proc/sys/vm/dirty_ratio, directly modifying kernel VM settings at runtime. | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_10 | 0100D00F-0200-1C00-0000-0000486B1212 | /usr | A deleted process '/home/admin/clean' opened the system directory '/usr', indicating potential execution or loading of system binaries or libraries from a non‑standard, now‑removed executable. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_10 | 0100D00F-0100-0A00-0000-0000486B1212 | /root | A deleted process '/home/admin/clean' opened the file '/root', indicating direct access to the root user's directory by a non-root binary that has since been removed. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_13 | 6A21ED22-0400-0000-0000-000000000020 | /usr/bin/sudo | /usr/bin/sudo, spawned from /bin/bash, executes /sbin/sysctl and writes to /proc/sys/vm/dirty_ratio, indicating a privileged runtime change to kernel VM settings rather than a static configuration change. | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_13 | 670B4F0D-0400-0000-0000-000000000020 | /usr/bin/sudo | A privileged /usr/bin/sudo process, cloned from /bin/bash, executed /sbin/sysctl to modify the kernel vm.dirty_ratio parameter via /proc/sys/vm/dirty_ratio, indicating live tampering with kernel writeback behavior over an interactive terminal session. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_12 | 0100D00F-0200-2400-0000-0000486B1212 | /tmp | The window manager process /usr/bin/fluxbox repeatedly opened and read from the temporary directory /tmp, suggesting it is executing or consuming transient data or payloads staged there. | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_12 | 0100D00F-A60F-2400-0000-0000A43DD030 | /tmp/memtrace.so | A Firefox native-messaging host process repeatedly opened and wrote to the suspicious shared object /tmp/memtrace.so, indicating it was installing or updating a potentially malicious browser component outside normal extension paths. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_10 | 6D18C82B-0000-0000-0000-000000000020 | /home/admin/clean (deleted) | The deleted process '/home/admin/clean' cloned itself, accessed /etc/passwd, and sent data over an outbound HTTP connection, consistent with credential harvesting followed by exfiltration. | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_13 | CE3CA6BD-0300-0000-0000-000000000020 | /bin/dash | /bin/dash, spawned from /usr/sbin/logrotate, executes /sbin/initctl and engages in IPC/network-like communication, indicating a potentially hijacked logrotate context being used to run system-level commands. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 05000000-1F32-0000-0000-000000000000 | /dev/glx_alsa_675 | /usr/bin/fluxbox instances repeatedly open and read the pseudo-device-like file /dev/glx_alsa_675, while a Firefox native-messaging helper gtcache and a deleted /home/admin/profile process write to it, indicating a custom, non-standard IPC/data channel likely used to keep a malicious component stateful and resident across sessions. | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_10 | 80370C6E-AAB0-A174-5848-500000000040 | 128.55.12.110:45226->161.116.88.72:80 | The /home/admin/clean implant on 128.55.12.110 established an outbound HTTP session to 161.116.88.72:80 and repeatedly transmitted data over this connection before the process was deleted, consistent with active attacker-controlled command-and-control and possible exfiltration over HTTP. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | 0100D00F-1D12-1E00-0000-00009F8F0C12 | /var/log/xdev | The deleted subject process /home/admin/profile opened and wrote custom data to the nonstandard log file /var/log/xdev, likely using it as a covert storage location for results, staged data, or tampered log content. | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_13 | 2D492FDA-0300-0000-0000-000000000020 | /usr/bin/sudo | An interactive /bin/bash shell invoked /usr/bin/sudo to execute /sbin/sysctl and write to /proc/sys/vm/dirty_ratio, modifying a kernel VM parameter with elevated privileges from a TTY session. | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_13 | CD3CA6BD-0300-0000-0000-000000000020 | /usr/sbin/logrotate | /usr/sbin/logrotate, a trusted maintenance utility, is exploited to spawn /bin/dash shells, indicating that logrotate configuration or invocation was altered to execute arbitrary commands. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | 0100D00F-5EC5-0600-0000-0000697C471C | /home/admin/profile | A suspicious Firefox binary from /home/admin/Downloads executed and wrote to /home/admin/profile, which was then executed as a subject, indicating the creation and launch of a potentially malicious profile script under the admin account. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_12 | 7F000001-9DA8-7F00-0001-160000000040 | 127.0.0.1:43165->127.0.0.1:22 | A suspicious Firefox native messaging host binary (`gtcache`) established a localhost TCP connection from 127.0.0.1:43165 to 127.0.0.1:22, indicating that it may be tunneling SSH traffic or interacting with an SSH daemon locally for covert command and control. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 0100D00F-A84B-1E00-0000-00008C1CB31C | /var/log/mail | A process executed directly from the log file path /var/log/mail, indicating the log file was used or replaced as an executable payload. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_12 | 03000000-31BF-0C00-0000-000000000000 | /proc/1226/maps | A suspicious Firefox native-messaging host process and a Python 2.7 interpreter both opened and read the memory map file /proc/1226/maps, indicating targeted inspection of another process’s loaded memory regions. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_12 | B63501B6-0200-0000-0000-000000000020 | /bin/dash | /bin/dash spawned by suspicious native-messaging helper and immediately used as a non-interactive shell with I/O redirected to /dev/null, indicating a stealthy backdoor or scripted payload execution. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_12 | 7F000001-85AA-7F00-0001-160000000040 | 127.0.0.1:43653->127.0.0.1:22 | The Firefox native messaging host binary /etc/firefox/native-messaging-hosts/gtcache opened a loopback SSH connection from 127.0.0.1:43653 to 127.0.0.1:22, likely establishing a local SSH-based command channel or relay for covert C2. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 0100D00F-A84B-1E00-0000-000049134A16 | /var/log/wdev | /home/admin/profile (deleted) staged data into a covert log file /var/log/wdev, which was then consumed by the Firefox native messaging host /etc/firefox/native-messaging-hosts/gtcache, indicating a file-based C2/data exfiltration channel using a non-standard log path. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 03000000-6615-0000-0000-000000000000 | /proc/570/cmdline | /etc/firefox/native-messaging-hosts/gtcache process reads /proc/570/cmdline to inspect another process’s command line, indicating local process reconnaissance. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_13 | 6921ED22-0400-0000-0000-000000000020 | /bin/bash | /bin/bash spawned from sshd and immediately executed /usr/bin/sudo, reading sudoers and PAM configuration to elevate privileges. | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | 03000000-C6CE-0C00-0000-000000000000 | /proc/14204/maps | A Firefox native‑messaging host binary (gtcache) and a Python 2.7 process read the memory‑map file /proc/14204/maps, likely to inspect or interact with the address space of process 14204 as part of process‑aware exploitation or injection. | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | 03000000-7E15-0000-0000-000000000000 | /proc/636/cmdline | Multiple /bin/bash shells and a suspicious gtcache process read /proc/636/cmdline to inspect another process’s command line, indicating local process discovery that can support credential theft, evasion, or lateral movement. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | F71F9730-0000-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | A non-standard Firefox binary executed from /home/admin/Downloads initiated outbound HTTP traffic and wrote to a local profile file, indicating a potentially trojanized browser used for data collection and exfiltration. | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_10 | 64189C2B-0000-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | A non-standard Firefox binary executed from /home/admin/Downloads wrote a suspicious file named /home/admin/clean and established outbound HTTP traffic via 128.55.12.110:44354->146.153.68.151:80, indicating possible installation and staging of malware. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_12 | 03000000-95CA-0C00-0000-000000000000 | /proc/13776/task | A suspicious Firefox native-messaging host process accessed the /proc/13776/task interface to enumerate the threads of process 13776, likely to profile or manipulate that process at runtime. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_12 | 7F000001-CFA9-7F00-0001-160000000040 | 127.0.0.1:43471->127.0.0.1:22 | A suspicious Firefox native messaging host binary (/etc/firefox/native-messaging-hosts/gtcache) established an SSH connection over localhost (127.0.0.1:43471->127.0.0.1:22), likely to control or exfiltrate data from the same host while evading perimeter network monitoring. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 03000000-0100-0000-0000-000000000000 | /proc | Multiple /bin/bash shells and a Firefox native messaging host repeatedly opened /proc to enumerate running processes and system state, likely profiling high‑value targets (e.g., ssh/sudo/password-related processes) for follow-on compromise. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_10 | 0100D00F-E379-1800-0000-000091CF3724 | /etc/passwd | A trojanized /home/admin/Downloads/firefox/firefox process repeatedly opened and read /etc/passwd to enumerate local user accounts, supporting follow‑on credential abuse. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_12 | 03000000-98CA-0C00-0000-000000000000 | /proc/13776/maps | The gtcache process and a /usr/bin/python2.7 process both opened and read /proc/13776/maps to inspect another process’s in‑memory mappings, likely to prepare for in‑memory tampering or code injection while avoiding on‑disk artifacts. | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | 7F000001-04AB-7F00-0001-160000000040 | 127.0.0.1:43780->127.0.0.1:22 | A suspicious Firefox native messaging host binary (`gtcache`) established an SSH connection over localhost to port 22 (`127.0.0.1:43780->127.0.0.1:22`), likely using the local SSH service as a proxy tunnel for command-and-control traffic. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 03000000-5AD4-0C00-0000-000000000000 | /proc/14228/maps | A Python 2.7 process and a suspicious native-messaging host binary accessed /proc/14228/maps to enumerate the memory layout of another process (PID 14228), likely to support further process inspection or manipulation. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_12 | 980A5F85-0200-0000-0000-000000000020 | /home/admin/profile (deleted) | A suspicious process '/home/admin/profile' (now deleted) enumerated local users and running processes via /etc/passwd and extensive /proc reads, then initiated outbound HTTP traffic from 128.55.12.110:45668 to 161.116.88.72:80, consistent with host profiling followed by C2 communication. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | C21F0F30-0000-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | A Firefox binary executed from /home/admin/Downloads established HTTP communication from 128.55.12.110:44411 to 146.153.68.151:80 while rapidly forking multiple cloned processes and consuming /dev/urandom as an entropy source, indicative of a non-standard, potentially malicious browser implant using HTTP as a C2 channel. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 0100D00F-0A01-2800-0000-00006A2F0F27 | /etc/firefox/native-messaging-hosts/pass_mgr | A non-standard Firefox binary repeatedly installed and invoked a native messaging host binary named 'pass_mgr' from /etc/firefox/native-messaging-hosts, indicating the deployment of a system-level helper component masquerading as a password manager. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_12 | 0100D00F-0D01-2800-0000-00000A315129 | /etc/firefox/native-messaging-hosts/passwordfile.dat | A non-standard Firefox binary in /home/admin/Downloads/firefox/firefox repeatedly opened and read /etc/firefox/native-messaging-hosts/passwordfile.dat, likely harvesting stored credentials or secrets from the native messaging hosts configuration directory. | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | 80370C6E-4396-8D2B-B0CB-500000000040 | 128.55.12.110:38467->141.43.176.203:80 | A Firefox binary executed from /home/admin/Downloads initiated an HTTP session from 128.55.12.110:38467 to 141.43.176.203:80, consistent with downloading malicious payloads or configuration from a suspicious remote server. | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_10 | 80370C6E-42AD-9299-4497-500000000040 | 128.55.12.110:44354->146.153.68.151:80 | A non-standard Firefox binary in /home/admin/Downloads repeatedly established HTTP connections from 128.55.12.110:44354 to 146.153.68.151:80, exhibiting beacon-like send/receive patterns consistent with C2 over port 80. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | 80370C6E-7BAD-9299-4497-500000000040 | 128.55.12.110:44411->146.153.68.151:80 | A Firefox binary executed from /home/admin/Downloads established and maintained repeated HTTP-based command-and-control traffic from 128.55.12.110:44411 to external host 146.153.68.151:80, using SENDTO/RECVFROM operations over this flow to exchange instructions and data. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_13 | 660B4F0D-0400-0000-0000-000000000020 | /bin/bash | /bin/bash, spawned from sshd, invoked /usr/bin/sudo and accessed sudoers and PAM configuration to escalate privileges. | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_13 | FD72D1F6-0300-0000-0000-000000000020 | /bin/bash | /bin/bash spawned from sshd and immediately executed /usr/bin/sudo, leveraging PAM and sudoers configuration to attempt or perform a privilege-escalation sudo session. | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_13 | 0B000000-0500-0000-0000-000000000000 | /dev/pts/2 | An attacker-controlled SSH daemon (/usr/sbin/sshd) established an interactive remote shell on pseudoterminal /dev/pts/2, where the user ran multiple bash/dash commands, invoked sudo for privilege escalation, and used scp for file transfer, indicating active hands-on-keyboard command and control. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | BE6E0465-0200-0000-0000-000000000020 | /usr/bin/fluxbox | /usr/bin/fluxbox spawned multiple /home/admin/Downloads/firefox/firefox processes from an uncommon location, indicating execution of a non-standard browser binary that then accessed and modified Firefox profile data. | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_10 | FA1F9E30-0000-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | The downloaded Firefox binary under /home/admin/Downloads/firefox/firefox established outbound HTTP communication from 128.55.12.110:44411 to 146.153.68.151:80, suggesting potential C2 traffic from an untrusted, non-standard browser binary. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | EB1F2430-0000-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | A Firefox binary executed from /home/admin/Downloads accessed /etc/passwd and then communicated over HTTP to 146.153.68.151:80, indicating potential credential reconnaissance and exfiltration by a trojanized browser binary. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_12 | CC3499B3-0200-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | A non-standard Firefox binary run from /home/admin/Downloads launches a native messaging host binary /etc/firefox/native-messaging-hosts/pass_mgr and writes to a suspicious password-related file passwordfile.dat, indicating execution of a potentially malicious password manager/stealer component. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_12 | EF34BCB3-0200-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | A non-standard Firefox binary from /home/admin/Downloads/ launches a native messaging helper pass_mgr, which writes to /etc/firefox/native-messaging-hosts/passwordfile.dat, indicating likely harvesting and storage of credentials via a custom Firefox extension or plugin. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_12 | CD34A2B3-0200-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | A Firefox binary executed from /home/admin/Downloads spawned the native helper /etc/firefox/native-messaging-hosts/pass_mgr and read /etc/firefox/native-messaging-hosts/passwordfile.dat, indicating access to stored browser credentials from a non-standard Firefox installation path. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_12 | 3D3530B4-0200-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | /home/admin/Downloads/firefox/firefox clones and launches /etc/firefox/native-messaging-hosts/pass_mgr, which writes to passwordfile.dat in the Firefox native-messaging hosts directory, indicating collection/storage of credentials. | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_10 | 5318F12A-0000-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | A Firefox binary executed from /home/admin/Downloads accessed /etc/passwd and then initiated outbound HTTP traffic, indicating local credential data collection followed by potential exfiltration. | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_10 | 6B18B82B-0000-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | A Firefox binary executed from /home/admin/Downloads initiated outbound HTTP traffic (netflow 128.55.12.110:44354->146.153.68.151:80), exhibiting C2-like behavior from a non-standard, user-download location. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | 6718A92B-0000-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | A non-installed Firefox binary executed from /home/admin/Downloads establishes outbound HTTP traffic from 128.55.12.110:44354 to 146.153.68.151:80 and clones a new process while interacting with a suspicious device file /dev/glx_alsa_675. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | 4E18B22A-0000-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | /home/admin/Downloads/firefox/firefox (spawned by /usr/bin/fluxbox and repeatedly cloned) opens /dev/urandom for entropy and establishes an outbound HTTP connection from 128.55.12.110:44354 to 146.153.68.151:80, sending and receiving data consistent with a custom C2 beacon rather than normal browser use. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | 05000000-1F32-0000-0000-000000000000 | /dev/glx_alsa_675 | A trojanized Firefox build uses a covert character device (/dev/glx_alsa_675) as a shared side channel with the window manager (fluxbox) and Thunderbird, enabling it to silently probe and exchange UI/session state outside of normal browser IPC channels. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_13 | 12533BDB-0300-0000-0000-000000000020 | /bin/bash | /usr/sbin/sshd spawned an interactive /bin/bash session that then executed /bin/dash, indicating an interactive shell (likely remote) being chained into another shell. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_12 | 68355DB4-0200-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | A non-standard Firefox binary executed from /home/admin/Downloads, spawned a child process, and accessed /etc/firefox/native-messaging-hosts/passwordfile.dat via the pass_mgr helper to read stored browser credentials. | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | 673559B4-0200-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | /home/admin/Downloads/firefox/firefox, an untrusted browser binary run from the Downloads directory, spawns a helper (pass_mgr) and writes to /etc/firefox/native-messaging-hosts/passwordfile.dat, indicating use of a native messaging channel to stage or exfiltrate stored credentials. | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_12 | 6D3588B4-0200-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | /home/admin/Downloads/firefox/firefox spawns a native helper and reads /etc/firefox/native-messaging-hosts/passwordfile.dat to harvest stored browser credentials. | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | 6C3584B4-0200-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | /home/admin/Downloads/firefox/firefox writes to a suspicious Firefox native-messaging password file and launches a helper binary in /etc/firefox/native-messaging-hosts, indicating a likely credential-harvesting extension or trojanized browser binary. | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_13 | 0100D00F-3F00-1C00-0000-000048F10E08 | /sbin/initctl | /bin/dash repeatedly executed /sbin/initctl to directly manipulate the system init/service state, likely starting or stopping services to establish or maintain attacker objectives. | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_10 | C31F0F30-0000-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | A Firefox binary executed from /home/admin/Downloads/firefox/ cloned itself and established HTTP communication from 128.55.12.110:44411 to 146.153.68.151:80, consistent with a non-standard browser instance using outbound network traffic as command-and-control. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_13 | 0100D00F-6B10-1400-0000-000048DE0637 | /lib/x86_64-linux-gnu/libnih-dbus.so.1.0.0 | /bin/dash repeatedly opens and reads the shared library /lib/x86_64-linux-gnu/libnih-dbus.so.1.0.0 to load DBus-related functionality during shell execution. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_13 | C73C9CBD-0300-0000-0000-000000000020 | /bin/dash | See graph-specific section | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_10 | 4F18B22A-0000-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | The binary /home/admin/Downloads/firefox/firefox (likely a downloaded, non-standard Firefox executable) runs and communicates over HTTP with remote host 146.153.68.151 via TCP port 80, indicative of outbound command-and-control traffic rather than normal browser use. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | 06187E2A-0000-0000-0000-000000000020 | /usr/bin/fluxbox | The window-manager process /usr/bin/fluxbox spawned an unusual Firefox binary from the user Downloads directory and that browser wrote to Firefox profile key/cert and cookies databases while the process communicated over HTTP to 141.43.176.203:80, indicating potential credential/session theft under the guise of a benign GUI process. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_13 | C13C9CBD-0300-0000-0000-000000000020 | /bin/dash | /bin/dash spawned a child shell that executed /sbin/initctl, interacting with the init control interface in a suspicious context | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_13 | C53C9CBD-0300-0000-0000-000000000020 | /bin/dash | /bin/dash spawned a child shell that executed /sbin/initctl while also engaging in local IPC-style network communications, consistent with a script or attacker-driven shell interacting with the init system. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_12 | 7235B0B4-0200-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | A Firefox binary executed from /home/admin/Downloads invoked a native messaging helper pass_mgr to read /etc/firefox/native-messaging-hosts/passwordfile.dat, then communicated over HTTP to 141.43.176.203:80, indicating possible browser credential theft and exfiltration. | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_12 | F534ECB3-0200-0000-0000-000000000020 | /usr/bin/fluxbox | /usr/bin/fluxbox spawned and repeatedly cloned a non-standard Firefox binary from /home/admin/Downloads, which in turn accessed Firefox profile cookies/history and performed network I/O, indicating execution of a potentially trojanized browser delivered through the user’s desktop session. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_13 | 0100D00F-A506-1800-0000-000048494C2C | /etc/logrotate.d/apport | /bin/dash opened and read /etc/logrotate.d/apport to gather information about how apport logs are rotated, likely to understand or plan log-based evasion or persistence without yet modifying configuration. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_10 | 0100D00F-951A-2E00-0000-0000DD8A3F03 | /home/admin/.mozilla/firefox/pe11scpa.default/key3.db | A downloaded Firefox crashreporter binary under /home/admin/Downloads directly opened and read the Firefox profile key3.db file, likely to harvest stored browser credentials as a final objective. | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_13 | 0100D00F-AD06-1800-0000-000048494C2C | /etc/logrotate.d/rsyslog | /bin/dash opened and read /etc/logrotate.d/rsyslog to inspect rsyslog log rotation settings, likely to understand or plan manipulation of logging behavior. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_12 | 80370C6E-2D96-8D2B-B0CB-500000000040 | 128.55.12.110:38445->141.43.176.203:80 | A Firefox binary executed from /home/admin/Downloads initiated HTTP communication from 128.55.12.110:38445 to 141.43.176.203:80, consistent with a potential outbound C2 channel over port 80. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | 801FD92F-0000-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | A non-standard Firefox binary executed from /home/admin/Downloads/firefox/firefox as a child of /usr/bin/fluxbox and immediately began reading its own /proc stat entries, consistent with runtime self-inspection often seen in custom or potentially tampered binaries. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_10 | 0100D00F-C600-2E00-0000-00005A259832 | /home/admin/.mozilla/firefox/pe11scpa.default/places.sqlite-shm | An untrusted Firefox executable from /home/admin/Downloads/firefox opened and wrote to the Firefox profile shared-memory history file places.sqlite-shm, indicating active collection or manipulation of browsing/session data. | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_13 | BE3C9CBD-0300-0000-0000-000000000020 | /bin/dash | /bin/dash repeatedly clones itself and silently executes /lib/init/upstart-job with output redirected to /dev/null, indicating a scripted shell-driven abuse of the init job mechanism to run jobs covertly. | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_13 | C03C9CBD-0300-0000-0000-000000000020 | /bin/dash | /bin/dash repeatedly clones itself, creating multiple shell processes in a tight sequence, indicating a scripted or automated malicious shell execution chain. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_10 | 07187E2A-0000-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | /usr/bin/fluxbox cloned a new process that executed /home/admin/Downloads/firefox/firefox and immediately began reading its own /proc stat entries, indicating a custom Firefox binary running from Downloads with process‑introspection behavior. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_10 | 0100D00F-941A-2E00-0000-0000DD8A3F03 | /home/admin/.mozilla/firefox/pe11scpa.default/cert8.db | A non-installed Firefox binary and associated crashreporter from /home/admin/Downloads accessed and modified the Firefox profile certificate database cert8.db, indicating potential manipulation or extraction of stored certificates/keys. | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_10 | A8130B1F-0000-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | A Firefox binary executed from a user Downloads directory spawned a crashreporter helper and read its own /proc stat entries, consistent with a potentially exploited browser process under inspection rather than a normal packaged installation. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_10 | B214541F-0000-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | A Thunderbird process cloned a new process that executed a Firefox binary from the admin user's Downloads directory and the resulting process inspected its own /proc status files. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_12 | 3A3530B4-0200-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | A non-standard Firefox binary located in /home/admin/Downloads/firefox/firefox was invoked by /usr/bin/fluxbox, suggesting it was previously delivered to the user’s Downloads directory (likely via browser or file transfer) rather than installed through normal package channels, and then used as the basis for spawning multiple cloned processes. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_12 | 0100D00F-B700-2800-0000-00002BDE0334 | /etc/firefox/native-messaging-hosts/gtcache | A Firefox binary executed from /home/admin/Downloads/firefox/firefox wrote a native-messaging-host binary at /etc/firefox/native-messaging-hosts/gtcache and then caused it to execute via /bin/dash, indicating installation of a persistent backdoor through Firefox’s native messaging mechanism. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_12 | 7837F1B9-0200-0000-0000-000000000020 | /etc/firefox/native-messaging-hosts/gtcache | A process masquerading as the Firefox native messaging host /etc/firefox/native-messaging-hosts/gtcache exploits a running process (PID 13776) by opening and reading its /proc/13776/maps and /proc/13776/task interfaces while using the suspicious shared object /tmp/memtrace.so, then spawns /bin/dash and establishes local SSH and outbound HTTP connections, behavior consistent with an injected backdoor leveraging in‑memory instrumentation for post‑exploitation control. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_12 | 80370C6E-39C2-9299-4497-500000000040 | 128.55.12.110:49721->146.153.68.151:80 | A /bin/dash shell invoked via the Firefox native messaging host /etc/firefox/native-messaging-hosts/gtcache used TCP 128.55.12.110:49721->146.153.68.151:80 as an HTTP-based C2 channel, repeatedly sending and receiving data to maintain remote control of the host. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 80370C6E-64B2-A174-5848-500000000040 | 128.55.12.110:45668->161.116.88.72:80 | The /home/admin/profile process communicated over HTTP from 128.55.12.110:45668 to 161.116.88.72:80, using repeated send operations consistent with a second-stage C2 channel rather than benign web browsing. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | FC1F9E30-0000-0000-0000-000000000020 | /home/admin/profile | See graph-specific section | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | 960A5385-0200-0000-0000-000000000020 | /home/admin/profile (deleted) | See graph-specific section | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | 970A5485-0200-0000-0000-000000000020 | /home/admin/profile (deleted) | See graph-specific section | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | DB6F556A-0200-0000-0000-000000000020 | /usr/bin/fluxbox | See graph-specific section | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_10 | 7F1FD92F-0000-0000-0000-000000000020 | /usr/bin/fluxbox | /usr/bin/fluxbox (desktop session) executes an untrusted Firefox binary located in /home/admin/Downloads/firefox/firefox, providing the user-driven launch point that delivers a credential‑stealing browser instance which then contacts 141.43.176.203:80 and accesses Firefox profile data. | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_10 | AF14541F-0000-0000-0000-000000000020 | /usr/lib/thunderbird/thunderbird | The Thunderbird client process repeatedly spawns a non-installed Firefox binary from /home/admin/Downloads/firefox/firefox, indicating that an email-driven or add-on–driven mechanism is being abused to deliver and launch an untrusted browser payload. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_10 | 0100D00F-A41A-2E00-0000-00009F3E6627 | /home/admin/.mozilla/firefox/pe11scpa.default/cookies.sqlite-shm | See graph-specific section | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_10 | 0100D00F-9A1A-2E00-0000-000082885D0E | /home/admin/.mozilla/firefox/pe11scpa.default/places.sqlite-shm | See graph-specific section | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_10 | 34142F1F-0000-0000-0000-000000000020 | /home/admin/Downloads/firefox/crashreporter | A Firefox crashreporter binary executed from a non-standard download directory modified the victim’s Firefox profile trust and state databases (cert8.db, key3.db, cookies.sqlite-shm, places.sqlite-shm, prefs-1.js) while spawning dozens of Firefox child processes and performing network I/O, consistent with installing a persistent man-in-the-browser foothold via altered certificates/keys and browser configuration. | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_10 | 35142F1F-0000-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | See graph-specific section | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_10 | 0100D00F-0507-3200-0000-000038901E36 | /home/admin/.cache/mozilla/firefox/pe11scpa.default/cache2/index.tmp | A non-standard Firefox binary executed from /home/admin/Downloads/firefox persistently opened and wrote to the Firefox profile cache index file cache2/index.tmp, indicating it is installing or staging data in the browser cache instead of behaving like a normal, system-installed browser. | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_10 | 6918A92B-0000-0000-0000-000000000020 | /home/admin/clean | See graph-specific section | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_10 | 80370C6E-64B2-A174-5848-500000000040 | 128.55.12.110:45668->161.116.88.72:80 | The /home/admin/profile process established an HTTP connection from 128.55.12.110:45668 to 161.116.88.72:80, sent outbound data likely containing previously staged information, and was then repeatedly deleted to maintain a short‑lived, fileless C2 channel and evade detection. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | A013041F-0000-0000-0000-000000000020 | /home/admin/Downloads/firefox/firefox | The downloaded Firefox binary crashed and generated a detailed minidump in the user’s Firefox profile, capturing process memory, environment variables, and process map/auxv data that can expose credentials and other sensitive information to any actor able to retrieve and analyze the dump. | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_10 | A7130B1F-0000-0000-0000-000000000020 | /home/admin/Downloads/firefox/crashreporter | A downloaded Firefox binary crashed and invoked its bundled crashreporter, which harvested in‑memory browser state (including history and cookies) and wrote minidump and crash artifacts to disk, exposing sensitive data as a side‑effect of an apparent exploit-triggered crash. | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_10 | 6818A92B-0000-0000-0000-000000000020 | /home/admin/clean | /home/admin/clean repeatedly executes and rapidly spawns many short‑lived clone processes that communicate over HTTP to 161.116.88.72:80, indicating deployment of a lightweight, memory‑resident C2 agent rather than a one‑off tool. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | FB1F9E30-0000-0000-0000-000000000020 | /home/admin/profile | /home/admin/profile was executed as a user-space process, immediately cloned multiple copies of itself, and established repeated HTTP communication with 161.116.88.72:80, consistent with a stealthy implant installing and maintaining a beaconing C2 agent. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_10 | 03000000-6984-0000-0000-000000000000 | /proc/5031/task/5032/stat | A Firefox binary executed from /home/admin/Downloads/firefox/firefox read the per-thread task statistics file /proc/5031/task/5032/stat, likely to profile its own runtime behavior or detect analysis conditions by inspecting low-level scheduler and timing data. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_10 | 0100D00F-A41A-2E00-0000-0000AF53D30E | /home/admin/.mozilla/firefox/pe11scpa.default/cookies.sqlite-shm | A non-installed Firefox binary executed from /home/admin/Downloads/firefox accessed and modified the Firefox profile cookie store file cookies.sqlite-shm, enabling theft or manipulation of existing web session cookies for active accounts and SSO sessions. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_10 | 0100D00F-E31A-2E00-0000-0000926A5538 | /root/Documents | A deleted process binary at "/home/admin/clean" opened the root-owned directory "/root/Documents", likely to enumerate or stage sensitive files for collection. | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_10 | ED131B1F-0000-0000-0000-000000000020 | /home/admin/Downloads/firefox/crashreporter | See graph-specific section | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_10 | 340EE419-0000-0000-0000-000000000020 | /usr/bin/fluxbox | See graph-specific section | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_10 | 0758775E-0000-0000-0000-000000000020 | /usr/bin/sudo | /usr/bin/sudo, cloned from /bin/bash, executed /sbin/sysctl to modify /proc/sys/vm/dirty_ratio, abusing elevated privileges to alter kernel write‑back behavior and weaken system reliability/logging. | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_10 | 0658775E-0000-0000-0000-000000000020 | /bin/bash | See graph-specific section | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_13 | A4523BDB-0300-0000-0000-000000000020 | /usr/sbin/sshd | /usr/sbin/sshd accepted an inbound SSH connection (LOCAL:0->NA:0) that successfully authenticated as the admin user and delivered an interactive shell, spawning numerous /bin/bash processes on a pseudo-terminal and writing command history to /home/admin/.bash_history. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_13 | 0A00063C-FD72-0A00-063C-000000000040 | NETLINK:29437->NETLINK:0 | A /bin/bash process established a NETLINK command channel (NETLINK:29437->NETLINK:0) with the kernel via recvmsg/sendto, behaving like a covert backdoor control interface rather than normal interactive shell activity. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_13 | 0A00063C-660B-0A00-063C-000000000040 | NETLINK:2918->NETLINK:0 | A /bin/bash process (pid 2918) communicated directly with the kernel via a NETLINK socket (endpoint 0), suggesting the shell was being used as a low‑level control channel rather than for normal interactive use. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_13 | 7C7EA9FE-0300-0000-0000-000000000020 | /usr/bin/sudo | /usr/bin/sudo, spawned from /bin/bash, used sysctl to modify /proc/sys/vm/dirty_ratio at runtime, changing kernel VM behavior via a privileged context likely to support stealthy or performance-altering data operations. | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_13 | 463C70BC-0300-0000-0000-000000000020 | /bin/dash | See graph-specific section | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_13 | 524808DA-0300-0000-0000-000000000020 | /bin/bash | See graph-specific section | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_13 | 6243EFD7-0300-0000-0000-000000000020 | /usr/sbin/sshd | See graph-specific section | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_13 | AB3C9CBD-0300-0000-0000-000000000020 | /bin/dash | /bin/dash, invoked by /bin/run-parts, executed /usr/sbin/logrotate and updated /var/lib/logrotate/status.clean as part of scheduled log rotation with no direct signs of payload installation; risk, if any, would stem from prior tampering of logrotate configuration files rather than this execution itself. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_13 | 0100D00F-AB00-1800-0000-00004824C11D | /etc/logrotate.conf | See graph-specific section | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_13 | 0100D00F-4900-1800-0000-000048090A1D | /etc/logrotate.d | See graph-specific section | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_13 | 0100D00F-B106-1800-0000-000048494C2C | /etc/logrotate.d/upstart | See graph-specific section | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_13 | 0100D00F-713E-2000-0000-000048FE9E01 | /var/lib/logrotate | See graph-specific section | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |

## Per-Graph Reports

### Graph graph_10
## Executive Summary – Graph graph_10

- An admin user executed a **trojanized Firefox build** from `/home/admin/Downloads/firefox/firefox`, launched via both **Fluxbox** and **Thunderbird**, instead of the system browser.
- This non-standard Firefox and its **crashreporter** helper accessed and modified the victim’s **Firefox profile** (cert8.db, key3.db, cookies.sqlite*, places.sqlite*), generated minidumps, and conducted local reconnaissance (e.g., `/etc/passwd`, `/proc/*`, `/sys/devices/system/cpu/online`).
- The trojanized browser then **dropped and executed secondary implants** `/home/admin/clean` and `/home/admin/profile`, both located under the `admin` home directory.
- These implants cloned themselves, **self-deleted** on disk, and established persistent **HTTP C2 channels** to:
  - `146.153.68.151:80` (from the trojanized Firefox), and
  - `161.116.88.72:80` (from `/home/admin/clean` and `/home/admin/profile`).
- While maintaining C2, the implants accessed **/root**, **/root/Documents**, **/usr**, **/etc/passwd**, and **/var/log**, and wrote to a covert log **`/var/log/xdev`**, indicating **privileged data theft and log staging**.
- A **sudo** session was abused to run `/sbin/sysctl` and modify `/proc/sys/vm/dirty_ratio`, changing kernel write-back behavior, likely to **degrade forensic visibility** while the implants performed rapid write/delete operations.

---

## Graph graph_10 – Detailed Narrative

### 1. Initial Execution & Delivery

- **Non-standard Firefox execution**  
  - **IOC**: `F71F9730-...` – `/home/admin/Downloads/firefox/firefox`  
  - Launched by **Fluxbox** (`/usr/bin/fluxbox`) and by **Thunderbird** (`/usr/lib/thunderbird/thunderbird`) via `EVENT_CLONE`.
  - Runs from **Downloads**, not `/usr/bin`, indicating a **user-downloaded / sideloaded build**.

- **Firefox drops local implants**  
  - **Clean payload**:  
    - IOC: `0100D00F-44C5-0600-0000-00006E15B00E` – `/home/admin/clean` (file)  
    - Event: trojanized Firefox **writes** `/home/admin/clean`, then it is **EXECUTED** ⇒ installation of **implant 1**.
  - **Profile payload**:  
    - IOC: `0100D00F-5EC5-0600-0000-0000697C471C` – `/home/admin/profile` (file)  
    - Event: same Firefox **writes** `/home/admin/profile`, then it is **EXECUTED** ⇒ installation of **implant 2**.

### 2. Exploitation & Browser-based Implant

- **Trojanized Firefox behavior**  
  - IOCs: `C21F0F30-...`, `4E18B22A-...`, `64189C2B-...`, `F71F9730-...`, etc., all `/home/admin/Downloads/firefox/firefox`.
  - **Recon / credential access**:
    - Repeatedly opens and reads **`/etc/passwd`** (e.g., `0100D00F-E379-...`), indicative of **local account enumeration**.
    - Reads multiple `/proc/<pid>/stat` and `/proc/<pid>/task/<tid>/stat` entries (`03000000-6984-...`, `03000000-6A84-...`), consistent with **self-introspection / anti-analysis**.
  - **Profile credential/session theft**:
    - `cert8.db` (cert store) – IOC `0100D00F-941A-...`: **OPEN/READ/WRITE** by Downloads Firefox and crashreporter.
    - `key3.db` (key store) – IOC `0100D00F-951A-...`: read/written by Downloads crashreporter & Thunderbird ⇒ **key/credential harvesting**.
    - `cookies.sqlite-shm` – IOC `0100D00F-A41A-...`: **modified** by Downloads Firefox/crashreporter ⇒ **session cookie access**.
    - `places.sqlite-shm` – IOC `0100D00F-C600-...`: **modified**, enabling **history/profile reconnaissance**.
  - **Crash & minidump exploitation**:
    - IOC `A013041F-...` – Downloads Firefox writes minidump `.../minidumps/61f6...dmp` (IOC `0100D00F-A900-...`).  
    - Minidump likely contains **in-memory credentials, cookies, and process state**, aiding exploit refinement and data theft.

- **Crashreporter as browser implant**  
  - IOC (benign-labeled but clearly abused): `34142F1F-...` – `/home/admin/Downloads/firefox/crashreporter`.
  - FROM Downloads, **not system path**; repeatedly **writes**:
    - `cert8.db`, `key3.db`, `cookies.sqlite-shm`, `places.sqlite-shm`, `prefs-1.js` ⇒ **persistent man-in-the-browser foothold**.
  - **Clones** the Downloads Firefox binary ~60 times, orchestrating many child browser processes.

### 3. C2 Channels

#### 3.1 Browser-to-C2 (Cluster 1)

- **Flows to 146.153.68.151:80**  
  - Netflow IOC: `80370C6E-42AD-9299-4497-500000000040` – `128.55.12.110:44354->146.153.68.151:80`.  
  - Netflow IOC: `80370C6E-7BAD-9299-4497-500000000040` – `128.55.12.110:44411->146.153.68.151:80`.
  - All tied to `/home/admin/Downloads/firefox/firefox` (e.g., `C21F0F30-...`, `EB1F2430-...`, `FA1F9E30-...`).
  - Behavior: repeated **CONNECT/SENDTO/RECVFROM** with multiple `SENDTO` events ⇒ **beaconing / C2 traffic** masquerading as HTTP.

#### 3.2 Clean/Profile Implants to C2 (Cluster 2)

- **Implant `/home/admin/clean`**  
  - Primary subject: `6818A92B-...` – `/home/admin/clean`.
  - Quickly **clones** many children, which mark as **`(deleted)`** (e.g., `7B18A02C-...`, `78188B2C-...`, `79188C2C-...`, `6D18C82B-...`, etc.).
  - C2 netflow: `80370C6E-AAB0-A174-5848-500000000040` – `128.55.12.110:45226->161.116.88.72:80`:
    - Multiple `SENDTO`/`RECVFROM` from **`/home/admin/clean (deleted)`**, showing **sustained HTTP C2**.

- **Implant `/home/admin/profile`**  
  - Primary subject: `FB1F9E30-...` – `/home/admin/profile`.
  - Clones multiple deleted children: `1A20AE30-...`, `1B20AF30-...`, `26200C31-...`, `29202531-...`, `32220A33-...`.
  - Reads **`/sys/devices/system/cpu/online`** (IOC `0E000000-2900-...`) ⇒ **hardware recon**.
  - C2 netflow: `80370C6E-64B2-A174-5848-500000000040` – `128.55.12.110:45668->161.116.88.72:80`:
    - Repeated `SENDTO`/`RECVFROM`; deleted instances continue sending, indicative of ephemeral, **fileless-style C2 beacons**.

### 4. Reconnaissance & Local Collection

- **System reconnaissance**
  - `/etc/passwd` high-frequency reads by trojanized Firefox (`380EE519-...`, `5318F12A-...`, `EB1F2430-...`) ⇒ **local account enumeration**.
  - `/sys/devices/system/cpu/online` read by `/home/admin/profile` (`FC1F9E30-...`) ⇒ **CPU topology recon**.
  - `/proc/*` reads (stats, task stats, fd, status) by Firefox (`03000000-6984-...`, `03000000-F4B6-...`) ⇒ **process discovery / anti-analysis**.

- **Sensitive file collection**
  - `/root` and `/root/Documents`:
    - IOCs `0100D00F-0100-0A00-...` & `0100D00F-E31A-...`: `/home/admin/clean (deleted)` opens `/root` and `/root/Documents` ⇒ **root data collection**.
  - `/usr` and `/etc`:
    - IOCs `0100D00F-0200-1C00-...` & `0100D00F-0100-1800-...`: `/home/admin/clean (deleted)` opens `/usr` and `/etc` ⇒ broader **system reconnaissance**.
  - `/var/log` and custom log:
    - IOC `0100D00F-1425-1E00-...` – `/var/log` opened by `/home/admin/profile (deleted)` ⇒ **log recon**.
    - IOC `0100D00F-1D12-1E00-...` – `/var/log/xdev` written by `/home/admin/profile (deleted)` ⇒ **covert log / data staging**.

### 5. Privilege Abuse & Defense Evasion

- **sudo misuse & kernel tuning**
  - IOC `0758775E-...` / `D241214E-...` – `/usr/bin/sudo` cloned from `/bin/bash` (`0658775E-...`) and used to **EXECUTE `/sbin/sysctl`**.
  - File IOC: `03000000-4820-...` – `/proc/sys/vm/dirty_ratio`  
    - Sudo **writes** to this sysctl via sysctl utility ⇒ **vm.dirty_ratio** changed.
  - Impact: reduces or alters frequency of disk flushes, potentially **masking rapid write/delete patterns** from the implants and **affecting log persistence**.

---

## Timeline by Kill-Chain Phase (Graph graph_10)

**Reconnaissance**
- Non-standard Firefox reads `/etc/passwd` and `/proc/*` for account and process info (`EB1F2430-...`, `5318F12A-...`, `03000000-6984-...`).
- `/home/admin/profile` recon on CPU (`FC1F9E30-...` – `/sys/devices/system/cpu/online`).

**Delivery**
- User launches `/home/admin/Downloads/firefox/firefox` via Fluxbox and Thunderbird (`7F1FD92F-...`, `AF14541F-...`).

**Exploitation**
- Downloads Firefox crashes and produces minidump (`A013041F-...` → `0100D00F-A900-...`).
- Crashreporter (`A7130B1F-...`, `34142F1F-...`) invoked and used as an implant to manipulate profile stores.

**Installation**
- Trojanized Firefox **drops** and **executes** `/home/admin/clean` and `/home/admin/profile` (`0100D00F-44C5-...`, `0100D00F-5EC5-...`).
- /home/admin/clean and /home/admin/profile clone themselves and remove on-disk images (various `... (deleted)` subjects), establishing **memory-resident implants** (`6818A92B-...`, `FB1F9E30-...`).

**Command & Control**
- Browser C2: `128.55.12.110:44354/44411->146.153.68.151:80` (`80370C6E-42AD-...`, `80370C6E-7BAD-...`).
- Implant C2: `128.55.12.110:45226->161.116.88.72:80` (`80370C6E-AAB0-...`) from `/home/admin/clean (deleted)`.
- Implant C2: `128.55.12.110:45668->161.116.88.72:80` (`80370C6E-64B2-...`) from `/home/admin/profile` and deleted clones.

**Actions on Objectives**
- `/home/admin/clean (deleted)` collects from `/root`, `/root/Documents`, `/usr`, `/etc/passwd` and then sends data over HTTP to 161.116.88.72 (`6D18C82B-...`, `7D18A12C-...`, `79188C2C-...`, `7E18A32C-...`).
- `/home/admin/profile (deleted)` reads `/etc/passwd`, `/var/log`, writes to `/var/log/xdev`, and exfiltrates over HTTP (`29202531-...`, `26200C31-...`).
- Crashreporter and Firefox manipulations of **cert/key/cookie/history** DBs (`34142F1F-...`, `0100D00F-941A-...`, `0100D00F-951A-...`, `0100D00F-A41A-...`, `0100D00F-C600-...`) enable **credential and session theft**.

**Defense Evasion**
- sudo `/usr/bin/sudo` executes `/sbin/sysctl` and **writes vm.dirty_ratio** (`0758775E-...`, `D241214E-...`, `03000000-4820-...`), likely to impede logging/forensics.
- Implants **self-delete** their binaries (`... (deleted)` subjects) while maintaining C2, reducing on-disk evidence.

---

## IOC Analysis Table (Key Subset)

> Note: This table summarizes the most important IOCs; many additional nodes in the catalog support the same narrative.

| Node UUID (trunc) | Label | Event / Behavior | Phase / Reason | Related IOC | Key Evidence |
| --- | --- | --- | --- | --- | --- |
| F71F9730 | `/home/admin/Downloads/firefox/firefox` | Non-standard Firefox executed from Downloads, writes `/home/admin/profile`, initiates HTTP to 146.153.68.151:80 | Delivery / Exploitation | `80370C6E-7BAD-...` (128.55.12.110:44411->146.153.68.151:80) | Browser from Downloads, not system path; writes profile script then maintains HTTP C2. |
| 64189C2B | `/home/admin/Downloads/firefox/firefox` | Writes and executes `/home/admin/clean`, connects to 146.153.68.151:80 | Delivery / Installation | `0100D00F-44C5-...` (/home/admin/clean) | Acts as dropper for clean implant while using external HTTP. |
| 0100D00F-44C5 | `/home/admin/clean` (file) | Written by Downloads Firefox and then EXECUTED | Execution / Installation | `6818A92B-...` (/home/admin/clean subject) | Classic “drop and run” payload behavior. |
| 6818A92B | `/home/admin/clean` (subject) | Rapidly spawns many `/home/admin/clean (deleted)` clones, uses /dev/urandom, connects to 161.116.88.72:80 | Installation / C2 | `80370C6E-AAB0-...` (45226->161.116.88.72:80) | Memory-resident HTTP implant; self-deleting clones and external C2. |
| 7D18A12C | `/home/admin/clean (deleted)` | Opens `/root/Documents` then sends data to 161.116.88.72:80 | Actions on Objectives / Exfiltration | `80370C6E-AAB0-...` | Root document access followed by HTTP exfil to external server. |
| 6D18C82B | `/home/admin/clean (deleted)` | Clones, reads `/etc/passwd`, sends data over HTTP | Actions on Objectives / Data Exfiltration | `80370C6E-AAB0-...` | Credential file read immediately prior to C2 traffic. |
| FB1F9E30 | `/home/admin/profile` (subject) | Executed, clones multiple deleted children, reads /dev/urandom, connects to 161.116.88.72:80 | Installation / C2 | `80370C6E-64B2-...` (45668->161.116.88.72:80) | User-home “profile” binary masquerades as config; acts as HTTP beacon. |
| 29202531 | `/home/admin/profile (deleted)` | Reads `/etc/passwd` then sends data to 161.116.88.72:80 | Collection / C2 | `80370C6E-64B2-...` | Account enumeration followed by external HTTP send. |
| 26200C31 | `/home/admin/profile (deleted)` | Writes to `/var/log/xdev` and exfiltrates to 161.116.88.72:80 | Actions on Objectives | `0100D00F-1D12-...` (/var/log/xdev) | Custom log file likely used as covert staging for exfiltrated data. |
| 80370C6E-42AD | `128.55.12.110:44354->146.153.68.151:80` | Repeated HTTP traffic from Downloads Firefox; multiple SENDTO/RECVFROM | C2 | `4E18B22A-...` (/home/admin/Downloads/firefox/firefox) | Single external IP, repeated sends from trojanized browser ⇒ HTTP C2. |
| 80370C6E-7BAD | `128.55.12.110:44411->146.153.68.151:80` | Outbound HTTP from Downloads Firefox, likely browser-based C2 | C2 | `C21F0F30-...` (Downloads Firefox) | Focused communication to one IP over port 80 from non-standard Firefox. |
| 80370C6E-AAB0 | `128.55.12.110:45226->161.116.88.72:80` | HTTP channel with many SENDTOs from `/home/admin/clean (deleted)` | C2 | `6818A92B-...`, `6D18C82B-...` | Deleted implant maintains long-lived HTTP C2 and exfil channel. |
| 80370C6E-64B2 | `128.55.12.110:45668->161.116.88.72:80` | HTTP C2 from `/home/admin/profile` and deleted clones | C2 | `FB1F9E30-...`, `1A20AE30-...` | Ephemeral, self-deleting profile implants using HTTP port 80. |
| 34142F1F | `/home/admin/Downloads/firefox/crashreporter` | Writes cert8.db, key3.db, cookies.sqlite-shm, places.sqlite-shm, prefs-1.js; clones Firefox | Installation | `0100D00F-941A-...`, `0100D00F-951A-...` | Acts as a profile-level implant modifying certs, keys, cookies, prefs. |
| 0100D00F-951A | `.../key3.db` | Open/read by Downloads crashreporter and Thunderbird | Credential Access / Actions | `A7130B1F-...` | Key store repeatedly accessed by non-system binaries ⇒ credential harvesting. |
| 0100D00F-A41A | `.../cookies.sqlite-shm` | Modified by Downloads Firefox and crashreporter | Actions on Objectives | `A013041F-...` | Web session cookies manipulated by trojanized browser bundle. |
| 0758775E | `/usr/bin/sudo` | Executes `/sbin/sysctl`, writes `/proc/sys/vm/dirty_ratio` | Exploitation / Defense Evasion | `0100D00F-AA00-...`, `03000000-4820-...` | Privileged tampering with kernel dirty_ratio to affect disk write behavior. |
| 0100D00F-1D12 | `/var/log/xdev` | Opened and written by `/home/admin/profile (deleted)` | Actions on Objectives | `26200C31-...` | Non-standard log file used as covert storage for staged data. |
| 0100D00F-E31A | `/root/Documents` | Opened by `/home/admin/clean (deleted)` | Actions on Objectives / Collection | `7D18A12C-...` | Root-owned documents accessed by implant prior to HTTP exfil. |

---

## Mermaid Attack Graph

```mermaid
graph TD
  classDef host fill:#f5f5f5,stroke:#555,stroke-width:1px;
  classDef proc fill:#ffe0b2,stroke:#d98000,stroke-width:1px;
  classDef file fill:#e1f5fe,stroke:#0277bd,stroke-width:1px;
  classDef net fill:#f3e5f5,stroke:#6a1b9a,stroke-width:1px;
  classDef root fill:#ffebee,stroke:#b71c1c,stroke-width:1px;

  Host[Host<br>128.55.12.110]:::host

  TrojanFF[Firefox (trojanized)<br>/home/admin/Downloads/firefox]:::proc
  CleanFile[Clean payload<br>/home/admin/clean]:::file
  CleanProc[Clean implant<br>/home/admin/clean]:::proc
  ProfileFile[Profile payload<br>/home/admin/profile]:::file
  ProfileProc[Profile implant<br>/home/admin/profile]:::proc
  SudoProc[Sudo<br>/usr/bin/sudo]:::proc
  RootDocs[Root docs<br>/root/Documents]:::root
  LogXdev[Covert log<br>/var/log/xdev]:::file

  C2_FF[Browser C2<br>146.153.68.151:80]:::net
  C2_Clean[Implant C2<br>161.116.88.72:80]:::net
  C2_Profile[Implant C2<br>161.116.88.72:80]:::net

  Host -->|User executes| TrojanFF
  TrojanFF -->|Drop & write| CleanFile
  TrojanFF -->|Drop & write| ProfileFile
  CleanFile -->|EXECUTE| CleanProc
  ProfileFile -->|EXECUTE| ProfileProc

  TrojanFF -->|HTTP C2| C2_FF
  CleanProc -->|HTTP C2 / exfil| C2_Clean
  ProfileProc -->|HTTP C2 / exfil| C2_Profile

  CleanProc -->|Read| RootDocs
  CleanProc -->|Read /etc,<br>/usr,/etc/passwd| Host
  ProfileProc -->|Read /etc/passwd,<br>/sys cpu online| Host
  ProfileProc -->|Write staged data| LogXdev

  Host -->|sudo sysctl<br>vm.dirty_ratio| SudoProc
  SudoProc -->|Alter kernel<br>dirty_ratio| Host

  class Host host
  class TrojanFF CleanProc ProfileProc SudoProc proc
  class CleanFile ProfileFile RootDocs LogXdev file
  class C2_FF C2_Clean C2_Profile net
```

**Attack flow explanation:** A trojanized Firefox from the admin’s Downloads directory drops and executes the `/home/admin/clean` and `/home/admin/profile` implants, which then collect sensitive root and log data and exfiltrate it over HTTP C2 channels while a sudo-driven sysctl change reduces forensic visibility.

---

## Recommended Next Steps & Containment

1. **Immediate containment**
   - Isolate host **128.55.12.110** from the network, especially outbound HTTP to:
     - `146.153.68.151:80`
     - `161.116.88.72:80`
   - Block these IPs and any related domains at **firewall / proxy** level across the environment.

2. **Host triage & eradication**
   - Acquire **full disk and memory images** of 128.55.12.110 for forensic analysis.
   - Locate and preserve (if present in backups or unallocated space) the binaries:
     - `/home/admin/Downloads/firefox/firefox`
     - `/home/admin/Downloads/firefox/crashreporter`
     - `/home/admin/clean` and `/home/admin/profile`
   - Remove any remaining copies of these binaries and ensure they are blocked by EDR / application control.

3. **Profile and browser data review**
   - Backup and then inspect the Firefox profile: `/home/admin/.mozilla/firefox/pe11scpa.default/`:
     - `cert8.db`, `key3.db` – **diff** against known-good or rebuild; revoke any suspicious certs/keys.
     - `cookies.sqlite`, `cookies.sqlite-shm` – identify high-value web apps and **invalidate sessions** (log out, revoke tokens) on those services.
     - `places.sqlite` / `places.sqlite-shm` – identify visited admin portals or sensitive sites that may correlate with attacker objectives.
     - `prefs*.js` – look for malicious changes (proxy settings, startup URLs, extension configs).
   - Consider **migrating the user to a fresh profile**, carrying over only vetted data.

4. **Root & log data impact assessment**
   - Inventory files in `/root` and `/root/Documents` around the time `/home/admin/clean (deleted)` accessed them; treat them as **potentially exfiltrated**.
   - Inspect `/var/log/xdev` and any rotated variants; assume content may be staged for exfiltration or used to hide activity; preserve then remove.
   - Review other logs (`/var/log/auth.log`, sudo logs, shell histories) for correlated activity and possible lateral movement.

5. **Privilege & configuration review**
   - Review **sudoers** (including `/etc/sudoers.d/*`, especially the custom `iswitcher` include mentioned in narratives) for any unauthorized rules.
   - Verify current and prior values of `vm.dirty_ratio` and related `vm.dirty_*` sysctl settings; reset to policy-compliant defaults.
   - Check for additional persistence:
     - User shell profiles: `~/.profile`, `~/.bash_profile`, `~/.bashrc`, etc. for references to `/home/admin/profile` or `/home/admin/clean`.
     - Systemd services, cron jobs, or desktop autostart entries executing binaries under `/home/admin` or `Downloads`.

6. **Account & credential response**
   - Treat **all credentials and web sessions** used in this Firefox profile as **compromised**:
     - Force password resets and token revocation for the admin account and any accounts that may have been used in the browser.
     - Review SSO / IdP and VPN logs for logins from unusual IPs using this account or cookies.

7. **Network-wide hunting**
   - Search across logs and EDR for:
     - Executions of binaries under `*/Downloads/firefox/firefox` or similar non-standard Firefox paths.
     - Files named `clean`, `profile`, or similar under `/home/*` being executed, especially followed by `C2`-like HTTP.
     - Flows to `146.153.68.151:80` and `161.116.88.72:80` from other hosts.
   - If found, treat those hosts as **compromised** and repeat containment/eradication.

8. **Forensic deep-dive (for follow-up)**
   - Reverse engineer the recovered Downloads Firefox and crashreporter binaries to:
     - Confirm exploit technique(s) and C2 protocol details.
     - Extract IOC signatures (URLs, URIs, user agents, hard-coded keys) for further threat-hunting.
   - Analyze the minidump `.../61f6f5c4-...dmp` for:
     - Exploit chain information.
     - Evidence of in-memory credentials or sensitive data exposed at crash time.

9. **Hardening & user guidance**
   - Enforce policies preventing execution of **browsers and binaries from Downloads** and other user-writable locations.
   - Enable or tighten **application whitelisting** / EDR controls to flag:
     - Self-deleting processes (`(deleted)` executables).
     - User-home binaries initiating external HTTP flows.
   - Train users (especially admins) **not to run unpacked binaries from Downloads** and to favor package-managed or centrally vetted software builds.


### Graph graph_12
## Attack Report – graph_12

### 1. Executive Summary

- An admin desktop running **fluxbox** is used to launch a **non-standard Firefox binary** from `/home/admin/Downloads/firefox/firefox` instead of a system path. This trojanized Firefox is the *initial execution vehicle*.
- The downloaded Firefox abuses **Firefox native messaging** by installing two malicious helpers under `/etc/firefox/native-messaging-hosts/`:
  - **`pass_mgr`** – a password-stealing helper that reads/writes `passwordfile.dat`.
  - **`gtcache`** – a more capable backdoor/implant that executes shells, injects code, performs recon, and runs C2.
- `pass_mgr` and Firefox use **`passwordfile.dat`** to collect browser credentials, which Firefox then exfiltrates over HTTP to **141.43.176.203:80**.
- `gtcache` is installed as a persistent native host entry; it:
  - Spawns **`/bin/dash`** shells as non-interactive backdoors.
  - Deploys a shared object **`/tmp/memtrace.so`** and uses `/proc/*/maps` and `/proc/*/task` to inspect and likely instrument other processes (probable credential theft via memory scraping, especially around SSH).
  - Creates and uses a **pseudo-device** `/dev/glx_alsa_675` and custom log files `/var/log/wdev` and `/var/log/xdev` as covert IPC and staging channels.
  - Establishes primary C2 over HTTP: **128.55.12.110:49721→146.153.68.151:80** and secondary SSH-based C2 via multiple localhost connections **127.0.0.1:4xxxx→127.0.0.1:22**.
- A second-stage implant, **`/home/admin/profile`**, is dropped under the admin home directory; many instances run as **`/home/admin/profile (deleted)`** (file unlinked while process runs). These processes:
  - Perform extensive `/proc` scanning and `/etc/passwd` reads (host & account recon).
  - Read `/var/log` and custom logs `/var/log/wdev`, `/var/log/xdev`; write to `/var/log/mail` (which is later executed as a payload).
  - Communicate over HTTP **128.55.12.110:45668→161.116.88.72:80** (second C2 channel), apparently exfiltrating logs and host intel.
- A covert persistence/backchannel is maintained via **fluxbox** and the pseudo-device `/dev/glx_alsa_675`, tying together the GUI session, `gtcache`, and `profile` implants.
- Overall, the campaign spans **Delivery → Installation → Execution → Reconnaissance → Command & Control → Actions on Objectives (credential theft & log exfiltration)** using browser-native infrastructure, pseudo-devices, and deleted binaries for stealth.

---

## 2. Timeline & Kill-Chain Phases (graph_12)

### Delivery

- **Non-standard Firefox delivered & executed**
  - **`/home/admin/Downloads/firefox/firefox`** (B33501B6, CC3499B3, etc.)
    - Spawned by **`/usr/bin/fluxbox`** (BE6E0465, F534ECB3).
    - Network:
      - **128.55.12.110:38467→141.43.176.203:80** (80370C6E-4396-...) – likely initial malware/config delivery.
      - **128.55.12.110:38445→141.43.176.203:80** (80370C6E-2D96-...) – subsequent HTTP C2 / exfil.
    - Evidence: executed from `~/Downloads`, heavy cloning, interacts with native-messaging hosts – strongly non-standard.

### Installation

- **Malicious native hosts installed**
  - **`pass_mgr` manifest/binary** – `/etc/firefox/native-messaging-hosts/pass_mgr`
    - Node: 0100D00F-0A01-2800-0000-00006A2F0F27 (Installation)
    - Firefox from Downloads repeatedly executes and installs this host.
  - **`gtcache` manifest/binary** – `/etc/firefox/native-messaging-hosts/gtcache`
    - Node: 0100D00F-B700-2800-0000-00002BDE0334 (Installation)
    - Firefox creates/modifies this file and it is then executed via `/bin/dash`.

- **In-memory implant components**
  - **`/tmp/memtrace.so`** (0100D00F-A60F-2400-..., clue & 5336F2B8)
    - Repeatedly written and opened by `gtcache` – on-disk implant shared object for in‑memory tracing/injection.
  - **Pseudo-device** **`/dev/glx_alsa_675`** (05000000-1F32-...)
    - Created/used as a covert IPC channel by fluxbox, `gtcache`, and `profile`.

### Execution

- **Abuse of native-messaging hosts**
  - **`pass_mgr` execution chain**
    - `/home/admin/Downloads/firefox/firefox` → executes **`/etc/firefox/native-messaging-hosts/pass_mgr`** (B43501B6, CC3499B3, CD34A2B3, EF34BCB3, 3D3530B4, 68355DB4, 673559B4, 6D3588B4, 6C3584B4, 7235B0B4).
    - `pass_mgr` clones **`/bin/dash`** (B63501B6) as stealth shell with I/O to `/dev/null`.
  - **`gtcache` execution/injection**
    - `/bin/dash` executes/CLONEs **`gtcache`** dozens of times (B53501B6, C437B3BA, 7837F1B9, 903745BA, etc.).
    - `gtcache` opens `/tmp/memtrace.so`, `/proc/<pid>/maps`, `/proc/<pid>/task` and interacts with local SSH and HTTP C2.

- **Log-file execution**
  - `/var/log/mail` (0100D00F-A84B-1E00-0000-00008C1CB31C) is written by `/home/admin/profile (deleted)` and later executed as a subject – log-file as payload.

### Reconnaissance / Discovery

- **Host & account reconnaissance**
  - `gtcache`:
    - Nodes: B73501B6, BC353DB6, BD353EB6, C2357BB6
    - Reads `/sys/devices/system/cpu/online`, `/etc/passwd`, `/etc/group`, `/var/log`, `/proc/<pid>/cmdline`, `/proc/<pid>/maps`, `/proc/<pid>/task`.
  - `profile` (deleted):
    - Nodes: 980A5F85, 03000000-0100-..., 03000000-6615-..., 03000000-7E15-...
    - Extensive `/proc` scanning and `/etc/passwd` reads across many PIDs.

### Command & Control

- **Primary HTTP C2 – gtcache / dash**
  - Flow: **128.55.12.110:49721→146.153.68.151:80** (80370C6E-39C2-...) 
    - Tied to `/bin/dash` (B53501B6) and multiple `gtcache` subjects (C1357AB6, C6359FB6, C735BAB6, C835BAB6, C935BBB6, F135CDB7, F235D6B7, F335D6B7, 3536B9B8, 3F36C5B8, 8F3745BA, 9F376ABA, C337B3BA, CA35BBB6, CB37BFBA, CD37C5BA, CA37B9BA, A1377EBA, CA37B9BA, 01368CB8, 043694B8, 56361CB9, 5336F2B8, etc.).

- **Secondary HTTP C2 – profile**
  - Flow: **128.55.12.110:45668→161.116.88.72:80** (80370C6E-64B2-...) 
    - Used by `/home/admin/profile` and many `/home/admin/profile (deleted)` instances (7135AAB4, 0836A1B8, C43590B6, EB3597B7, EC3598B7, EE35ABB7, 07369EB8, 0A36B3B8, 23383FBC, 273847BC, 223838BC, 54387BBE, 55387DBE, D137D4BA, D237D6BA).

- **Local SSH-based C2 / tunneling – gtcache**
  - Flows:
    - **127.0.0.1:43165→127.0.0.1:22** (7F000001-9DA8-...),
    - **127.0.0.1:43653→127.0.0.1:22** (7F000001-85AA-...),
    - **127.0.0.1:43780→127.0.0.1:22** (7F000001-04AB-...),
    - **127.0.0.1:43471→127.0.0.1:22** (7F000001-CFA9-...).
  - Initiators: `gtcache` (CA35BBB6, 903745BA, 7837F1B9, C437B3BA).

### Actions on Objectives

- **Credential theft (browser passwords)**
  - File: **`/etc/firefox/native-messaging-hosts/passwordfile.dat`** (0100D00F-0D01-2800-...)
    - Repeatedly opened/read by non-standard Firefox and `pass_mgr` (B33501B6, CC3499B3, CD34A2B3, 3D3530B4, 68355DB4, 673559B4, 6D3588B4, 6C3584B4, 7235B0B4).
  - Exfil over:
    - **128.55.12.110:38445→141.43.176.203:80** and 128.55.12.110:38467→141.43.176.203:80.

- **Host & log data theft**
  - `gtcache` exfiltrates `/etc/passwd`, `/etc/group`, process info to 146.153.68.151:80 (C2357BB6, BC353DB6, BD353EB6).
  - `profile` exfiltrates `/etc/passwd` and `/var/log` contents to 161.116.88.72:80 (D037D3BA, ED35A9B7, 1D38E3BB, EC3598B7, EE35ABB7, D237D6BA, 273847BC, 223838BC, 980A5F85).

- **Covert log/IPC channels**
  - `/var/log/wdev` (0100D00F-A84B-1E00-0000-000049134A16): written by `profile (deleted)`, read by `gtcache` – file-based C2/staging.
  - `/var/log/xdev` (0100D00F-1D12-1E00-0000-00009F8F0C12): accessed by `gtcache` and `profile (deleted)` – log-focused exfil/tampering.
  - `/dev/glx_alsa_675` (05000000-1F32-...): shared pseudo-device for fluxbox, `gtcache`, and `profile` – covert IPC & persistence.

---

## 3. IOC Analysis Table (key IOCs)

> **Note:** This table highlights core IOCs; many have multiple nodes/instances. Phases map to dominant behavior for that IOC.

| Node UUID | Label | Event (summary) | Phase / Reason | Related IOC (UUID/Label) | Key Evidence |
| --- | --- | --- | --- | --- | --- |
| B33501B6 | `/home/admin/Downloads/firefox/firefox` | Non-standard Firefox executes `pass_mgr`, reads/writes `passwordfile.dat`, talks to 141.43.176.203:80 | Credential Access / Delivery | 0100D00F-0A01 / `pass_mgr`; 0100D00F-0D01 / `passwordfile.dat`; 80370C6E-4396 / netflow to 141.43.176.203 | Browser from Downloads, not /usr; abuses native-messaging to spawn pass_mgr and access passwordfile; external HTTP to suspicious IP. |
| 0100D00F-0A01 | `/etc/firefox/native-messaging-hosts/pass_mgr` | Firefox repeatedly executes pass_mgr as native host | Installation / Execution | B33501B6 / Firefox (Downloads) | Helper under /etc/native-messaging-hosts, launched by untrusted Firefox; name implies password manager; not seen in benign baselines. |
| 0100D00F-0D01 | `/etc/firefox/native-messaging-hosts/passwordfile.dat` | Repeated OPEN/READ/WRITE by Firefox from Downloads | Credential Access / Actions on Objectives | pass_mgr; Firefox (Downloads) | Password-themed file in native-messaging dir; accessed only by non-standard Firefox chain; likely credential store. |
| 80370C6E-4396 | `128.55.12.110:38467->141.43.176.203:80` | HTTP session initiated by Firefox (Downloads) | Delivery / C2 | B33501B6 / Firefox (Downloads) | Non-standard Firefox binary calling external IP:80; likely pulls config/payloads or exfiltrates credentials. |
| 80370C6E-2D96 | `128.55.12.110:38445->141.43.176.203:80` | Firefox (Downloads) HTTP flow after passwordfile access | C2 / Exfil | 7235B0B4 / Firefox (Downloads) | Tightly correlated with reading `passwordfile.dat` via pass_mgr; plausible credential exfil channel. |
| 0100D00F-B700 | `/etc/firefox/native-messaging-hosts/gtcache` | Firefox writes `gtcache` file; later executed via `/bin/dash` | Installation | B33501B6 / Firefox; B53501B6 / `/bin/dash` | Non-standard native host installed under /etc by untrusted Firefox, then used as executable backdoor. |
| B53501B6 | `/bin/dash` (C2 shell) | Shell spawned by native hosts; connects to 146.153.68.151:80, clones gtcache, uses /dev/null | Command & Control | gtcache; 80370C6E-39C2 / netflow | Shell used as backdoor, not login shell; directly owns HTTP C2, forks many gtcache children; strongly matches reverse-shell pattern. |
| 80370C6E-39C2 | `128.55.12.110:49721->146.153.68.151:80` | Primary HTTP C2 between dash/gtcache and external C2 | Command & Control | B53501B6 / `/bin/dash`; multiple gtcache nodes | Repeated SEND/RECV from dash and gtcache; no browser context; used across dozens of gtcache instances. |
| C437B3BA | `/etc/firefox/native-messaging-hosts/gtcache` | Loads `/tmp/memtrace.so`, inspects `/proc/14228/maps/task`, uses ssh localhost, HTTP C2 | Execution / Exploitation | 0100D00F-A60F `/tmp/memtrace.so`; 03000000-5AD4 `/proc/14228/maps`; 7F000001-04AB SSH loopback; 80370C6E-39C2 netflow | Acts as injected backdoor: memory map reads, temp .so, custom /dev, SSH & HTTP channels; clearly malicious. |
| 7837F1B9 | `/etc/firefox/native-messaging-hosts/gtcache` | Uses `/tmp/memtrace.so`, `/proc/13776/maps/task`, SSH 127.0.0.1:22, HTTP C2 | Exploitation / Credential Access | 0100D00F-A60F; 03000000-98CA; 7F000001-CFA9; 80370C6E-39C2 | Process-level instrumentation of another PID plus local SSH and external C2 indicates memory-based credential theft. |
| 0100D00F-A60F | `/tmp/memtrace.so` | Suspicious .so in /tmp opened/written by gtcache | Installation / Exploitation | gtcache | Name suggests memory tracing; location /tmp; repeatedly loaded by malicious native host; no benign analog. |
| 05000000-1F32 | `/dev/glx_alsa_675` | Pseudo-device opened/read/written by fluxbox, gtcache, profile | Installation / Persistence | fluxbox; gtcache; profile | Non-standard /dev path, heavily used by compromised components as covert IPC and storage. |
| 0100D00F-A84B-1E00 | `/var/log/wdev` | Written by `profile (deleted)`, read by gtcache | Actions on Objectives / IPC | ED35A9B7 `/home/admin/profile (deleted)`; F335D6B7 `gtcache` | Custom log used as data handoff between local implant and browser-host backdoor. |
| 0100D00F-1D12-1E00 | `/var/log/xdev` | Read by `gtcache` and `profile (deleted)` | Actions on Objectives | EC3598B7, ED35A9B7 | Non-standard log path; used to store/relay sensitive log or system data for exfil/log tampering. |
| FC1F9E30 | `/home/admin/profile` | Parent of many `/home/admin/profile (deleted)` clones; owns HTTP C2 | Command & Control | 80370C6E-64B2 netflow | Non-system binary in home directory, spawns deleted children that own external HTTP C2 flows. |
| 980A5F85 | `/home/admin/profile (deleted)` | Deleted binary still running; heavy /proc & `/etc/passwd` reads; HTTP C2 | Recon / C2 / Exfil | 80370C6E-64B2 `→161.116.88.72:80` | Systematic process & account enumeration plus HTTP comms from deleted executable; classic agent behavior. |
| 80370C6E-64B2 | `128.55.12.110:45668->161.116.88.72:80` | Second-stage HTTP C2 used by `profile` implants | Command & Control | FC1F9E30, multiple profile(deleted) nodes | Repeated short-lived HTTP beacons from deleted profile processes; distinct C2 from gtcache chain. |
| ED35A9B7 | `/home/admin/profile (deleted)` | Writes `/var/log/wdev`, reads `/var/log/xdev`, exfil to 161.116.88.72:80 | Exfiltration / Actions on Objectives | 0100D00F-A84B; 0100D00F-1D12; 80370C6E-64B2 | Uses custom log-like files as staging, then sends data over HTTP; matches log/host data exfil. |
| 0100D00F-A84B-1E00-0000-00008C1CB31C | `/var/log/mail` | Log path executed as binary | Execution | 223838BC `/home/admin/profile (deleted)` | Profile process writes to this log, then it is executed – log-file-based payload/persistence. |

*(Dozens more anomalies exist; above are the primary anchors for response.)*

---

## 4. Attack Narrative for graph_12

### 4.1 Initial Access & Delivery

1. The admin’s **fluxbox desktop** (`/usr/bin/fluxbox`) is used as the launchpad to execute an untrusted **Firefox binary from `/home/admin/Downloads/firefox/firefox`**.
2. That Firefox instance initiates HTTP sessions to **141.43.176.203:80**, likely retrieving configuration or updated malicious components.

### 4.2 Installation & Persistence

3. The downloaded Firefox **installs two native messaging hosts** under `/etc/firefox/native-messaging-hosts/`:
   - **`pass_mgr`** – a password-manager-like helper.
   - **`gtcache`** – the main backdoor/implant.
4. Firefox writes `gtcache` and pass_mgr entries and then **executes them via `/bin/dash`**, effectively turning configuration artifacts into active implants.
5. `gtcache` installs **`/tmp/memtrace.so`** and establishes a covert IPC channel using **`/dev/glx_alsa_675`**.
6. Fluxbox repeatedly interacts with `/dev/glx_alsa_675`, enabling persistence and cross-session communication between user GUI, browser, and implants.

### 4.3 Execution & Expansion

7. `pass_mgr` and Firefox cooperate to **read and maintain `passwordfile.dat`**, harvesting stored browser passwords.
8. `gtcache` runs as a native host but behaves like a **general-purpose agent**:
   - Spawns `/bin/dash` shells with I/O redirected to `/dev/null`.
   - Loads `/tmp/memtrace.so` and reads `/proc/<pid>/maps` & `/proc/<pid>/task` for targeted processes.
   - Connects to local SSH (127.0.0.1:22) to build encrypted tunnels.

### 4.4 Reconnaissance & Credential Access

9. `gtcache` and `profile` implants read `/etc/passwd`, `/etc/group`, `/sys/devices/system/cpu/online`, and many `/proc/<pid>/...` entries for **user, process, and CPU profiling**.
10. `memtrace.so` plus `/proc` access around PIDs associated with SSH indicate **in-memory credential scraping** from SSH or other sensitive processes.
11. `pass_mgr` + `passwordfile.dat` are used to **harvest browser credentials** via the trojanized Firefox.

### 4.5 Command & Control

12. **Primary C2**: `/bin/dash` and `gtcache` establish HTTP C2 to **146.153.68.151:80** via `128.55.12.110:49721`.
13. **Secondary C2**: `/home/admin/profile` and its deleted children use **HTTP to 161.116.88.72:80** via `128.55.12.110:45668`, providing a parallel control & exfil path.
14. Multiple **localhost SSH connections (127.0.0.1:4xxxx→127.0.0.1:22)** are made by `gtcache`, likely for **tunneling and covert remote shells**.

### 4.6 Actions on Objectives

15. **Credentials** from `passwordfile.dat` and possibly from in‑memory scraping are likely exfiltrated to **141.43.176.203:80** and/or **146.153.68.151:80**.
16. `profile` implants read `/var/log`, `/var/log/wdev`, `/var/log/xdev` and exfiltrate this log and host data to **161.116.88.72:80**.
17. `/var/log/mail` is modified and then executed, indicating **log tampering and potential log-file-based persistence or payload execution**.
18. Deleted binaries (`/home/admin/profile (deleted)`) and the pseudo-device `/dev/glx_alsa_675` indicate **defense evasion and stealth persistence**.

---

## 5. Mermaid Attack Flow Diagram

```mermaid
graph TD
  classDef proc fill=#ffe0e0,stroke=#b33,stroke-width=1px;
  classDef file fill=#e0f0ff,stroke=#336,stroke-width=1px;
  classDef net fill=#e0ffe0,stroke=#393,stroke-width=1px;
  classDef infra fill=#f7e0ff,stroke=#636,stroke-width=1px;

  Attacker[Attacker<br>(remote)]:::infra
  AdminHost[Admin Host<br>128.55.12.110]:::infra

  Fluxbox[/usr_bin_fluxbox<br>/usr/bin/fluxbox]:::proc
  DloadFF[Firefox_DL<br>/home/admin/Downloads/firefox]:::proc
  PassMgr[pass_mgr<br>/etc/firefox/native-messaging-hosts]:::proc
  Gtcache[gtcache<br>/etc/firefox/native-messaging-hosts]:::proc
  Memtrace[/tmp/memtrace_so<br>/tmp/memtrace.so]:::file
  PseudoDev[/dev_glx_alsa_675<br>/dev/glx_alsa_675]:::file
  ProfileProc[profile_Deleted<br>/home/admin/profile (deleted)]:::proc

  CredFile[/passwordfile_dat<br>passwordfile.dat]:::file
  LogWdev[/var_log_wdev<br>/var/log/wdev]:::file

  C2_HTTP1[HTTP C2<br>128.55.12.110:49721->146.153.68.151:80]:::net
  C2_HTTP2[HTTP C2<br>128.55.12.110:45668->161.116.88.72:80]:::net
  C2_HTTP3[HTTP exfil<br>128.55.12.110:38445->141.43.176.203:80]:::net
  SSH_Local[SSH loopback<br>127.0.0.1:4xxx->127.0.0.1:22]:::net

  Attacker -->|Delivers trojanized<br>Firefox bundle| AdminHost
  AdminHost -->|Starts WM| Fluxbox
  Fluxbox -->|Exec non-standard<br>Firefox| DloadFF

  DloadFF -->|Install native hosts| PassMgr
  DloadFF -->|Install native hosts| Gtcache

  DloadFF -->|Harvest creds via<br>pass_mgr| CredFile
  DloadFF -->|Exfil creds| C2_HTTP3
  C2_HTTP3 --> Attacker

  PassMgr -->|Spawn shell| Gtcache

  Gtcache -->|Load SO| Memtrace
  Gtcache -->|Use covert device| PseudoDev
  Gtcache -->|Local SSH tunnel| SSH_Local
  Gtcache -->|HTTP C2| C2_HTTP1
  C2_HTTP1 --> Attacker

  ProfileProc -->|Recon + log scrape| LogWdev
  ProfileProc -->|HTTP C2 / exfil| C2_HTTP2
  C2_HTTP2 --> Attacker

  Fluxbox -->|Read/write covert<br>device| PseudoDev
  Gtcache -->|Read staged data| LogWdev

  class Fluxbox,DloadFF,PassMgr,Gtcache,ProfileProc proc;
  class Memtrace,CredFile,LogWdev,PseudoDev file;
  class C2_HTTP1,C2_HTTP2,C2_HTTP3,SSH_Local net;
  class Attacker,AdminHost infra;
```

*Attack flow: A trojanized Firefox from Downloads installs malicious native hosts (`pass_mgr`, `gtcache`), which harvest credentials and inject into processes using `/tmp/memtrace.so` and `/dev/glx_alsa_675`, then maintain HTTP and SSH-based C2 channels and exfiltrate data to multiple remote IPs.*

---

## 6. Recommended Next Steps / Containment Guidance

### 6.1 Immediate Containment

1. **Isolate the affected host (128.55.12.110)**
   - Remove from network or restrict to a controlled VLAN.
   - Block outbound HTTP to:
     - **141.43.176.203:80**
     - **146.153.68.151:80**
     - **161.116.88.72:80**
   - Block suspicious localhost SSH tunneling patterns 127.0.0.1:4xxxx→127.0.0.1:22 where possible via host-based firewall rules.

2. **Terminate malicious processes**
   - Kill all running instances of:
     - `/home/admin/Downloads/firefox/firefox`
     - `/etc/firefox/native-messaging-hosts/pass_mgr`
     - `/etc/firefox/native-messaging-hosts/gtcache`
     - `/home/admin/profile` and `/home/admin/profile (deleted)` (by PID).
     - Any `/bin/dash` processes not associated with known cron/sshd shells (esp. those tied to 146.153.68.151:80).

3. **Preserve forensic evidence before full cleanup**
   - Acquire full disk image or at least copies of:
     - `/home/admin/Downloads/firefox/` tree.
     - `/etc/firefox/native-messaging-hosts/` (including JSON manifests).
     - `/tmp/memtrace.so` (if present).
     - `/var/log/wdev`, `/var/log/xdev`, `/var/log/mail`.
     - `/dev/glx_alsa_675` (if accessible via dd/cat).
   - Capture volatile data:
     - Process list, open files, netstat output.
     - Memory image if tooling available.

### 6.2 Eradication

4. **Remove malicious binaries and artifacts**
   - Delete or quarantine:
     - `/home/admin/Downloads/firefox/` directory (after evidence capture).
     - `/etc/firefox/native-messaging-hosts/pass_mgr` and any associated manifest JSON.
     - `/etc/firefox/native-messaging-hosts/gtcache` and manifest JSON.
     - `/tmp/memtrace.so`.
     - `/home/admin/profile` if still present.
     - Pseudo-device `/dev/glx_alsa_675` (and confirm it is not a legitimate device on this platform).
     - Custom logs `/var/log/wdev`, `/var/log/xdev` and any unexpected `/var/log/mail` binary content (after backup for analysis).

5. **Inspect & restore browser configuration**
   - Review all Firefox profiles under `/home/admin/.mozilla/firefox/` for:
     - Malicious or unknown extensions.
     - Native messaging manifests referencing `pass_mgr` or `gtcache`.
   - Remove malicious extensions and manifests; rebuild profiles from known-good state if possible.

6. **Rebuild SSH & system trust**
   - Inspect `/etc/ssh/sshd_config`, `/home/*/.ssh/authorized_keys`, and any `~/.ssh/config` for attacker-added keys or port-forwarding directives.
   - Rotate SSH host keys if compromise is suspected.
   - Disable password authentication or enforce strong policies (if not already).

### 6.3 Detection & Hunting Across Environment

7. **Network hunting**
   - Search historical logs/PCAP for connections to:
     - **141.43.176.203:80**
     - **146.153.68.151:80**
     - **161.116.88.72:80**
   - Look for repeated short-lived HTTP sessions from internal hosts to these IPs, especially using high ephemeral source ports.

8. **Host hunting**
   - On other Linux hosts, search for:
     - Any **Firefox binaries under user home directories** (`*/Downloads/firefox/firefox`, `~/firefox` etc.).
     - **Native-messaging-hosts binaries or manifests** under `/etc/firefox/native-messaging-hosts/` not matching your standard inventory (e.g., `pass_mgr`, `gtcache`).
     - Presence of `/tmp/memtrace.so` or similarly named `.so` files in `/tmp`.
     - Pseudo-device files named like `/dev/glx_alsa_*`.
     - `/home/*/profile` binaries and “(deleted)” processes referencing `/home/*/profile`.

9. **Behavior-based detections**
   - Add EDR rules for:
     - Any process under `/etc/firefox/native-messaging-hosts/` performing network connections, reading `/proc/*/maps`, or spawning `/bin/dash`.
     - Processes in user homes that:
       - read `/etc/passwd` + extensive `/proc/*` + connect externally over HTTP
       - unlink their own executable while still running (`(deleted)` string in `/proc/<pid>/exe`).
     - Localhost SSH connections to port 22 initiated by non-ssh client binaries (e.g., not `ssh`, not `scp`).

### 6.4 Recovery & Hardening

10. **Rebuild or re-image the host**
    - Given the depth of compromise (browser, native hosts, pseudo-devices, deleted implants), a **full rebuild from known-good images** is strongly recommended over ad-hoc cleanup.

11. **User & credential response**
    - Assume **admin’s browser and SSH credentials are compromised**.
    - Reset passwords and rotate any keys used on this host, including for remote services reached from it.
    - Review authentication logs for anomalous logins from accounts used on this host.

12. **Policy and hygiene improvements**
    - Restrict execution of binaries from `~/Downloads` and home directories where possible (AppArmor/SELinux or application allowlisting).
    - Enforce **extension and native messaging host allowlists** for Firefox/Chrome, prohibiting arbitrary hosts under `/etc/firefox/native-messaging-hosts/`.
    - Monitor for **binaries in log directories** (`/var/log/*` not matching expected formats or permissions).

13. **Follow-up analysis (deep dive)**
    - Reverse engineer `/tmp/memtrace.so`, `pass_mgr`, and `gtcache` to confirm:
      - Exact credential types stolen (browser DBs, SSH, other apps).
      - Command set and C2 protocol with 146.153.68.151 and 161.116.88.72.
    - Correlate timestamps of these binaries and pseudo-device creation with other events (e.g., email, web logs) to pinpoint initial infection vector.

---

This report should be sufficient to guide immediate containment, host eradication, and broader environment hunting for similar native-messaging and pseudo-device based tradecraft.

### Graph graph_13
## Graph graph_13 – SSH-Driven Post-Exploitation with Sudo Tuning and Logrotate/Init Abuse

---

### 1. Executive Summary

- An external actor obtained interactive SSH access as `admin` via `/usr/sbin/sshd`, establishing a long‑lived TTY session on `/dev/pts/2` and spawning many `/bin/bash` shells.
- From these shells, the attacker repeatedly invoked `/usr/bin/sudo` to gain/abuse root and used `/sbin/sysctl` and direct `/proc` writes to modify `vm.dirty_ratio`, live‑tuning kernel VM writeback behavior.
- The same session showed intensive use of shells (`/bin/bash`, `/bin/dash`) and sudo over the SSH TTY, plus `/usr/bin/scp` usage to transfer files, consistent with hands‑on keyboard C2.
- Separately, the attacker appears to have abused the logrotate execution chain: `/usr/sbin/logrotate` spawned `/bin/dash` shells, which inspected logrotate configs, manipulated logrotate state files, and in some cases repeatedly invoked `/sbin/initctl` and `/lib/init/upstart-job`, suggesting covert service/init manipulation and potential persistence.
- Several `/bin/dash` shells engaged in abnormal NETLINK or LOCAL socket communication and job/service control, behaving more like scripted attack infrastructure than benign cron/logrotate helpers.
- No explicit data theft is visible in this graph beyond one `scp` session, but the combination of SSH C2, kernel parameter tuning, service/init abuse, and logrotate configuration reconnaissance strongly indicates post‑compromise operations with a focus on stealth and environment control.

---

### 2. Timeline by Kill-Chain Phase and Key IOCs

> Ordering is approximate, derived from process relationships and roles rather than precise timestamps.

#### Initial Access & Delivery

- **`/usr/sbin/sshd` – A4523BDB-0300-0000-0000-000000000020**  
  - **Phase:** Delivery / Initial Access  
  - Accepts inbound SSH connection (`LOCAL:0->NA:0`), authenticates `admin`, spawns interactive `/bin/bash` shells and writes to `/home/admin/.bash_history`.  
  - Establishes PTY `/dev/pts/2` for the session.

- **PTY ` /dev/pts/2` – 0B000000-0500-0000-0000-000000000000**  
  - **Phase:** Command & Control  
  - Central TTY for SSH session; heavily used by sshd, multiple bash/dash shells, `sudo`, and `scp`.

#### Command & Control (Interactive Session)

- **`/usr/sbin/sshd` – A4523BDB, 6243EFD7, D943F2D7, E345E0D9, FB4EFDDA**  
  - **Phase:** Command & Control  
  - Clone dozens of `/bin/bash` shells; manage I/O on `/dev/pts/2`; write `.bash_history` for `admin`.

- **`/bin/bash` login shells – FD72D1F6, 660B4F0D, 6921ED22, 2C492FDA, 7B7EA9FE, DE45E0D9, 524808DA, 4E4DBADA, 9D5004DB, B75462DB, 12533BDB, A5523BDB, AD523BDB, 524808DA**  
  - **Phase:** C2 / Execution  
  - Spawned from sshd, attached to `/dev/pts/2`; some behave normally (running `top`), others immediately pivot to `sudo` or to `/bin/dash` with minimal history interaction.

- **NETLINK channels – 0A00063C-FD72-0A00-063C-000000000040 & 0A00063C-660B-0A00-063C-000000000040**  
  - **Phase:** Command & Control  
  - `NETLINK:29437->NETLINK:0` and `NETLINK:2918->NETLINK:0` show `/bin/bash` directly doing bidirectional NETLINK send/recv with kernel endpoint 0, atypical for a shell and suggestive of a covert or low‑level control channel.

- **`/usr/bin/scp` – 8A164618-0400-0000-0000-000000000020**  
  - **Phase:** Command & Control / Potential Exfiltration  
  - SSH file transfer from 128.55.12.110 → 128.55.12.118:22; interacts with `/dev/tty` and `/dev/pts/2` and `~/.ssh/known_hosts`.

#### Privilege Escalation & Kernel Tuning

- **`/bin/bash` → `sudo` parents – FD72D1F6, 660B4F0D, 6921ED22, 2C492FDA, 7B7EA9FE**  
  - **Phase:** Privilege Escalation (setup)  
  - Immediately execute `/usr/bin/sudo` on login; heavy reads of `/etc/sudoers`, `/etc/sudoers.d/iswitcher`, and PAM stacks.

- **Sudo + VM tuning IOCs (all modifying `vm.dirty_ratio`):**  
  - **FE72D1F6-0300-0000-0000-000000000020 – `/usr/bin/sudo`**  
  - **2D492FDA-0300-0000-0000-000000000020 – `/usr/bin/sudo`**  
  - **670B4F0D-0400-0000-0000-000000000020 – `/usr/bin/sudo`**  
  - **6A21ED22-0400-0000-0000-000000000020 – `/usr/bin/sudo`**  
  - **7C7EA9FE-0300-0000-0000-000000000020 – `/usr/bin/sudo`**  
  - **BD125E13-0400-0000-0000-000000000020 – `/usr/bin/sudo`**  
  - **012CAB42-0400-0000-0000-000000000020 – `/usr/bin/sudo` (root shell)**  
  - **Phase:** Privilege Escalation / Execution / Defense Evasion  
  - Common pattern: cloned from `/bin/bash`, execute `/sbin/sysctl`, **write to `/proc/sys/vm/dirty_ratio`**, read `/proc/version`, `/sys/devices/system/cpu/online`, `/etc/passwd`, and write to `/dev/pts/2`.

- **Kernel tunable – `/proc/sys/vm/dirty_ratio` – 03000000-4820-0000-0000-000000000000**  
  - **Phase:** Privilege Escalation / Defense Evasion (target)  
  - Directly written by multiple sudo processes; changes live VM writeback behavior.

- **`/sbin/sysctl` – 0100D00F-AA00-1C00-0000-0000488A1C0C**  
  - **Phase:** Execution helper  
  - Executed repeatedly under sudo/bash to mediate kernel parameter changes.

- **Root shell via sudo – `/usr/bin/sudo` 012CAB42 + `/bin/bash` 002CAB42**  
  - **Phase:** Privilege Escalation  
  - Sudo spawns an interactive root bash attached to `/dev/pts/2`, then performs vm.dirty_ratio tuning.

#### Logrotate / Logging Configuration Recon & Possible Exploitation

- **Logrotate-driven shell chain (benign vs. abused):**

  - **Benign logrotate use (baseline in this graph)**  
    - **AC3C9CBD / CA3CA6BD / CB3CA6BD / CC3CA6BD / CF3CA6BD – `/usr/sbin/logrotate`**  
      - Rotate apport, cups, syslog, salt-minion logs with expected `gzip` helpers.  
      - **Phase:** Benign maintenance.

  - **Abused logrotate instances (ANOMALY / Exploitation):**  
    - **AD3C9CBD-0300-0000-0000-000000000020 – `/usr/sbin/logrotate` (subject)**  
    - **CD3CA6BD-0300-0000-0000-000000000020 – `/usr/sbin/logrotate` (subject)**  
      - **Phase:** Exploitation  
      - Core anomaly: perform **EVENT_EXECUTE/CLONE to `/bin/dash`** but **do not** open `/etc/logrotate.conf`, `/etc/logrotate.d/*`, or log files; act primarily as a shell launcher.

- **Logrotate helper shell – AB3C9CBD-0300-0000-0000-000000000020 – `/bin/dash`**  
  - Appears twice in narratives:
    - As potential IOC: shell reading many logrotate configs, `status.clean`, and connecting to LOCAL;  
    - But **analyst determination marks it BENIGN** routine log rotation; treat it as **false IOC / baseline**.

#### Logrotate Config Recon (Defense Evasion Prep)

- **/etc/logrotate.conf – 0100D00F-AB00-1800-0000-00004824C11D**  
- **/etc/logrotate.d – 0100D00F-4900-1800-0000-000048090A1D**  
- **/etc/logrotate.d/apport – 0100D00F-A506-1800-0000-000048494C2C**  
- **/etc/logrotate.d/rsyslog – 0100D00F-AD06-1800-0000-000048494C2C**  
- **/etc/logrotate.d/upstart – 0100D00F-B106-1800-0000-000048494C2C**  
  - **Phase:** Reconnaissance / Defense Evasion prep  
  - All are **read directly by `/bin/dash`** (not by logrotate), deviating from benign baseline where only `/usr/sbin/logrotate` reads these.  
  - Indicates shell‑level inspection of log rotation rules for apport, rsyslog, upstart etc., likely to understand logging retention and possible hook points.

- **Logrotate state dir – `/var/lib/logrotate` – 0100D00F-713E-2000-0000-000048FE9E01**  
  - **Phase:** Recon / Evasion  
  - Opened by `/bin/bash` and `/bin/dash` instead of only logrotate; suggests manual inspection of rotation state used to hide or time log tampering.

#### Init/Service Abuse & Job Control

- **Init control binary – `/sbin/initctl` – 0100D00F-3F00-1C00-0000-000048F10E08**  
  - **Phase:** Actions on Objectives  
  - Repeatedly executed from multiple `/bin/dash` subjects: 463C70BC, C13C9CBD, C53C9CBD, C73C9CBD, CE3CA6BD.

- **Upstart job helper – `/lib/init/upstart-job` – 0100D00F-7903-1400-0000-000048577333**  
  - **Phase:** Actions on Objectives (potential persistence/stealth)  
  - Executed by **BE3C9CBD `/bin/dash`**, with output suppressed to `/dev/null`, and within a clone swarm of dash shells.

- **Dash shells driving init/system services:**  
  - **463C70BC-0300-0000-0000-000000000020 – `/bin/dash`** (cron → dash → initctl + DBus libs + LOCAL netflow)  
  - **C13C9CBD-0300-0000-0000-000000000020 – `/bin/dash`** (dash → initctl + LOCAL netflow + DBus libs)  
  - **C53C9CBD-0300-0000-0000-000000000020 – `/bin/dash`** (dash → initctl + LOCAL netflow + CLONE)  
  - **C73C9CBD-0300-0000-0000-000000000020 – `/bin/dash`** (dash → initctl + DBus libs + LOCAL netflow)  
  - **CE3CA6BD-0300-0000-0000-000000000020 – `/bin/dash`** (from logrotate, uses DBus libs + initctl + LOCAL netflow)  
  - **BE3C9CBD-0300-0000-0000-000000000020 – `/bin/dash`** (clone swarm, runs `/lib/init/upstart-job`, writes to `/dev/null`)  
  - **Phase:** Execution / Actions on Objectives  
  - Pattern: shells spawned from cron/logrotate/other shells, load DBus/nih libs, execute `initctl`/`upstart-job`, clone additional dash children, and in several cases communicate over LOCAL sockets. Suggests scripted service manipulation and possibly job‑based persistence.

---

### 3. IOC Analysis Table

> Focused on high-value, clearly malicious or campaign‑critical IOCs. Benign or clearly baseline nodes omitted for brevity.

| Node UUID | Label | Event / Behavior Summary | Phase / Reason | Related IOC (UUID:Label) | Key Evidence |
| --- | --- | --- | --- | --- | --- |
| A4523BDB-0300-0000-0000-000000000020 | `/usr/sbin/sshd` | Accepts inbound SSH, spawns many `/bin/bash` on PTY, writes to `/home/admin/.bash_history` | Delivery / C2 | FEFFFFFF-0000-FFFF-FFFF-000000000040:`LOCAL:0->NA:0` ; 0B000000-0500...:`/dev/pts/2` | Multiple EVENT_CLONE to bash, TTY I/O, history writes establish interactive remote shell for `admin`. |
| 0B000000-0500-0000-0000-000000000000 | `/dev/pts/2` | Shared TTY for sshd, bash, dash, sudo, scp | Command & Control | A4523BDB:`sshd`, FD72D1F6+other bash, 2D492FDA+sudo, 8A164618:`scp` | High‑volume read/write from sshd and multiple shells plus sudo and scp indicates active remote operator session. |
| FD72D1F6-0300-0000-0000-000000000020 | `/bin/bash` | SSH‑spawned bash that immediately runs sudo; heavy PAM/sudoers access; drives NETLINK C2 | Privilege Escalation / C2 | FE72D1F6:`sudo`; 0A00063C-FD72...:`NETLINK:29437->0` | sshd parent, PAM/sudo config reads, plus direct NETLINK send/recv from shell. |
| 0A00063C-FD72-0A00-063C-000000000040 | `NETLINK:29437->NETLINK:0` | Bash directly recvmsg/sendto to kernel via NETLINK | Command & Control | FD72D1F6:`/bin/bash` | Interactive shell handling NETLINK I/O is atypical, suggesting concealed kernel‑level C2/backdoor channel. |
| 660B4F0D-0400-0000-0000-000000000020 | `/bin/bash` | SSH bash that runs sudo, probes PAM & `/etc/sudoers.d/iswitcher`, uses NETLINK | Privilege Escalation / C2 | 670B4F0D:`sudo`; 0A00063C-660B...:`NETLINK:2918->0` | Immediate sudo, heavy PAM/sudoers reads incl. custom drop‑in, plus direct NETLINK traffic. |
| 0A00063C-660B-0A00-063C-000000000040 | `NETLINK:2918->NETLINK:0` | Bash (pid 2918) bidirectionally talks to kernel via NETLINK | Command & Control | 660B4F0D:`/bin/bash` | No benign baseline for bash driving NETLINK; pattern fits low‑level C2 or kernel manipulation. |
| FE72D1F6-0300-0000-0000-000000000020 | `/usr/bin/sudo` | From bash, executes `/sbin/sysctl`, writes `/proc/sys/vm/dirty_ratio`, uses TTY | Execution / Priv Esc | FD72D1F6:`/bin/bash`; 0100D00F-AA00...:`/sbin/sysctl`; 03000000-4820...:`/proc/sys/vm/dirty_ratio` | Sudo writing vm.dirty_ratio and calling sysctl is absent from benign sudo baselines. |
| 2D492FDA-0300-0000-0000-000000000020 | `/usr/bin/sudo` | Interactive sudo modifies vm.dirty_ratio via sysctl and direct /proc write | Priv Esc / Defense Evasion | 2C492FDA:`bash`; 03000000-4820...; 0100D00F-AA00... | Interactive TTY sudo session changing a sensitive kernel VM parameter. |
| 670B4F0D-0400-0000-0000-000000000020 | `/usr/bin/sudo` | Similar pattern: sysctl + write `/proc/sys/vm/dirty_ratio` | Execution / Priv Esc | 660B4F0D:`bash`; 03000000-4820... | Diverges from benign sudo by performing live kernel tuning. |
| 6A21ED22-0400-0000-0000-000000000020 | `/usr/bin/sudo` | Writes vm.dirty_ratio, executes sysctl, interactive on `/dev/pts/2` | Priv Esc / Defense Evasion | 6921ED22:`bash`; 0B000000-0500... | Kernel writeback tuning from an SSH‑driven sudo session. |
| 7C7EA9FE-0300-0000-0000-000000000020 | `/usr/bin/sudo` | Same vm.dirty_ratio pattern with sysctl and TTY I/O | Privilege Escalation | 7B7EA9FE:`bash`; 03000000-4820... | Cluster of identical sudo behaviors indicates deliberate kernel tuning, not incidental. |
| BD125E13-0400-0000-0000-000000000020 | `/usr/bin/sudo` | Sudo executes sysctl and writes vm.dirty_ratio as root | Privilege Escalation | BC125E13:`bash`; 03000000-4820... | Uses sudo as vehicle to change VM kernel parameter. |
| 012CAB42-0400-0000-0000-000000000020 | `/usr/bin/sudo` | Root-privileged sudo spawns interactive root bash, then sysctl+dirty_ratio | Priv Esc | 002CAB42:`root bash`; 03000000-4820... | Converts sudo into persistent root shell plus kernel tuning. |
| 03000000-4820-0000-0000-000000000000 | `/proc/sys/vm/dirty_ratio` | Kernel tunable repeatedly written via sudo | Priv Esc / Defense Evasion (target) | Multiple sudo nodes above | Live VM writeback tuning used by attacker’s sudo sessions. |
| AD3C9CBD-0300-0000-0000-000000000020 | `/usr/sbin/logrotate` | Spawns `/bin/dash` via EXEC/CLONE instead of rotating logs | Exploitation | AE3C9CBD, C83C9CBD:`/bin/dash`; 0100D00F-1C00...:`/bin/dash` file | Deviation from benign logrotate (no config/log reads, just shell launching). |
| CD3CA6BD-0300-0000-0000-000000000020 | `/usr/sbin/logrotate` | Clones `/bin/dash`, does not touch typical configs/logs | Exploitation | CE3CA6BD:`/bin/dash`; 0100D00F-1C00... | Used as LOTL launcher for shells instead of log rotation. |
| 0100D00F-AB00-1800-0000-00004824C11D | `/etc/logrotate.conf` | Read by `/bin/dash` instead of just logrotate | Recon / Evasion prep | AB3C9CBD:`dash`; logrotate subjects | Shell-level inspection of global logrotate config – potential staging for log tampering. |
| 0100D00F-4900-1800-0000-000048090A1D | `/etc/logrotate.d` | Opened by `/bin/dash` | Recon / Evasion prep | AB3C9CBD:`dash` | Shell interacting with entire logrotate.d dir, deviating from baseline. |
| 0100D00F-A506-1800-0000-000048494C2C | `/etc/logrotate.d/apport` | Read by `/bin/dash` (not logrotate) | Recon (logs) | AB3C9CBD:`dash` | Indicates manual recon of apport log rotation policy by attacker shell. |
| 0100D00F-AD06-1800-0000-000048494C2C | `/etc/logrotate.d/rsyslog` | Read by `/bin/dash` | Recon (logs) | AB3C9CBD:`dash` | Attacker shell inspecting rsyslog rotation – key for hiding syslog traces. |
| 0100D00F-713E-2000-0000-000048FE9E01 | `/var/lib/logrotate` | Opened by `/bin/bash`/`/bin/dash` | Recon / Evasion | AB3C9CBD, other shells | Shell-level access to logrotate state rather than logrotate itself. |
| 463C70BC-0300-0000-0000-000000000020 | `/bin/dash` | Cron‑spawned shell using DBus libs, connects LOCAL:0, executes `initctl` | Execution / Actions on Obj | 0100D00F-3F00...:`/sbin/initctl`; 0100D00F-6B10...:libnih-dbus | Cron→dash→initctl chain for service manipulation. |
| C13C9CBD-0300-0000-0000-000000000020 | `/bin/dash` | CLONEs child dash, executes `initctl`, uses LOCAL netflow + DBus libs | Execution / Actions on Obj | 0100D00F-3F00...; C03C9CBD:`dash` | Shell orchestrator for initctl calls. |
| C53C9CBD-0300-0000-0000-000000000020 | `/bin/dash` | Executes `initctl`, uses DBus libs and LOCAL:0 netflow | Execution / Anomalous | 0100D00F-3F00...; BE3C9CBD:`dash` | Service/jobs control via shell plus IPC. |
| C73C9CBD-0300-0000-0000-000000000020 | `/bin/dash` | Uses DBus libs + `initctl`, LOCAL sockets | Execution / Anomalous | 0100D00F-3F00... | Another dash in same service‑manipulation cluster. |
| CE3CA6BD-0300-0000-0000-000000000020 | `/bin/dash` | Spawned from logrotate; loads DBus libs, executes `initctl`, uses LOCAL netflow | Execution | CD3CA6BD:`logrotate`; 0100D00F-3F00... | Logrotate-abused shell controlling init/services. |
| BE3C9CBD-0300-0000-0000-000000000020 | `/bin/dash` | Clones 6 dash children, executes `/lib/init/upstart-job`, writes to `/dev/null` | Actions on Objectives | 0100D00F-7903...:`upstart-job`; C03C9CBD/BF3C9CBD/C43C9CBD… | Covert upstart job execution chain with suppressed output. |
| 0100D00F-7903-1400-0000-000048577333 | `/lib/init/upstart-job` | Repeatedly executed by dash clones | Actions on Objectives | BE3C9CBD and child dash nodes | Abused job helper, invoked from shells instead of init. |
| 8A164618-0400-0000-0000-000000000020 | `/usr/bin/scp` | SSH file transfer to remote 128.55.12.118:22 | C2 / Potential Exfiltration | 0B000000-0500...:`/dev/pts/2`; EE42EFD7:`sshd` | Normal scp behavior but tied to attacker TTY; content unknown. |

---

### 4. Graph graph_13 – Narrative Summary

All activity in scope belongs to **graph_13**, representing a single compromised host.

1. **Initial foothold via SSH**: An attacker authenticates to `/usr/sbin/sshd` as `admin`, obtains an interactive shell on `/dev/pts/2`, and begins issuing commands via multiple `/bin/bash` instances.
2. **Interactive C2 and tooling**: The operator uses the session to run standard tools (`top`, `bsd-write`, `scp`) but also drives `sudo` frequently from bash, reads a custom sudoers drop‑in (`/etc/sudoers.d/iswitcher`), and spawns `/bin/dash` subshells.
3. **Privileged kernel tuning**: Several distinct `sudo` processes execute `/sbin/sysctl` and write to `/proc/sys/vm/dirty_ratio`, changing kernel VM writeback behavior repeatedly from an interactive TTY, which has no benign analog in the reference data.
4. **Low‑level NETLINK control**: At least two bash processes communicate directly with the kernel via NETLINK sockets (`NETLINK:29437->0`, `NETLINK:2918->0`), which is highly atypical for shells and consistent with rootkit‑style or custom local C2 channels.
5. **Logrotate chain reconnaissance and partial abuse**: The attacker’s dash shells read `/etc/logrotate.conf`, multiple `/etc/logrotate.d/*` entries (including `rsyslog`, `apport`, `upstart`), and `/var/lib/logrotate`, suggesting study of log rotation behavior. A subset of logrotate instances (`AD3C9CBD`, `CD3CA6BD`) are misused primarily to spawn `/bin/dash` rather than rotate logs.
6. **Service/init manipulation via shells**: A cluster of dash shells, some spawned from cron and some from logrotate, load DBus/nih libs and repeatedly execute `/sbin/initctl` and `/lib/init/upstart-job` while cloning further dash children and discarding output to `/dev/null`. This indicates job/service control that bypasses standard tooling, likely used to start/stop services, modify jobs, or embed persistence.
7. **No explicit malware binary**: The campaign appears to rely heavily on **living-off-the-land** techniques—abusing sshd, sudo, logrotate, initctl, upstart-job, and shell scripts—rather than dropping new binaries, making forensic reconstruction heavily dependent on command histories and config diffs.

---

### 5. Mermaid Attack Flow Diagram

```mermaid
graph TD
  classDef benign fill:#e0f7fa,stroke:#0277bd,stroke-width:1px,color:#000;
  classDef malicious fill:#ffebee,stroke:#c62828,stroke-width:1px,color:#000;
  classDef infra fill:#f3e5f5,stroke:#6a1b9a,stroke-width:1px,color:#000;

  Attacker[Attacker<br>remote client]:::infra
  SSHD[/usr_sbin_sshd<br>A4523BDB...]:::malicious
  TTY[/dev_pts_2<br>interactive TTY]:::malicious
  BashC2[/bin_bash<br>FD72D1F6...]:::malicious
  SudoVM[/usr_bin_sudo<br>vm.dirty_ratio IOCs]:::malicious
  Sysctl[/sbin_sysctl]:::malicious
  DirtyRatio[/proc_sys_vm_dirty_ratio]:::malicious
  Netlink1[NETLINK_29437_0<br>0A00063C-FD72...]:::malicious
  LogrotateE[/usr_sbin_logrotate<br>AD3C9CBD/CD3CA6BD]:::malicious
  DashInit[/bin_dash<br>initctl/upstart-job cluster]:::malicious
  Initctl[/sbin_initctl]:::malicious
  UpstartJob[/lib_init_upstart-job]:::malicious
  LogCfg[/etc_logrotate_d_*<br>apport/rsyslog/upstart]:::malicious
  Scp[/usr_bin_scp<br>128.55.12.110:51669->128.55.12.118:22]:::infra

  Attacker -->|SSH login| SSHD
  SSHD -->|spawn shells| TTY
  SSHD -->|clone bash| BashC2
  BashC2 -->|interactive I/O| TTY
  BashC2 -->|invoke sudo| SudoVM
  SudoVM -->|exec sysctl| Sysctl
  SudoVM -->|write| DirtyRatio
  BashC2 -->|NETLINK C2| Netlink1

  SSHD -->|scp session| Scp

  BashC2 -->|spawn /bin_dash| DashInit
  LogrotateE -->|exec /bin_dash| DashInit
  DashInit -->|read configs| LogCfg
  DashInit -->|exec| Initctl
  DashInit -->|exec| UpstartJob

  class Attacker,Scp,SSHD,TTY,BashC2,SudoVM,Sysctl,DirtyRatio,Netlink1,LogrotateE,DashInit,Initctl,UpstartJob,LogCfg malicious
```

*This flow shows a remote attacker using sshd to obtain an interactive bash shell, abusing sudo to tune kernel VM behavior and leverage NETLINK C2, then pivoting into logrotate- and dash‑based init/job abuse to control services and logging.*

---

### 6. Recommended Next Steps / Containment Guidance

#### A. Immediate Containment

1. **Isolate the host**  
   - Remove from network or segment tightly; block SSH from untrusted sources.  
   - If business‑critical, enforce just-in-time access via bastion with strong MFA.

2. **Terminate malicious sessions**  
   - Identify all active `sshd` children tied to `/dev/pts/2` (and other suspicious PTYs).  
   - Kill associated `bash`, `dash`, `sudo`, and suspicious `logrotate` processes.

3. **Revoke and rotate credentials**  
   - Disable or lock the `admin` account pending review.  
   - Force rotation of all SSH keys and passwords used on this host; search for reuse across environment.

4. **Capture volatile evidence before full cleanup**  
   - Memory image, full process list, open files, network sockets.  
   - Copy `/home/admin/.bash_history`, `/root/.bash_history`, and any TTY recording (auditd, ttyrec).  
   - Export `/var/log/auth.log`, `/var/log/secure`, `/var/log/syslog`, `/var/log/upstart/*` for the relevant window.

#### B. Forensic Deep-Dive

1. **Reconstruct the SSH attack path**  
   - From sshd logs, determine: source IP, authentication method (password vs key), and when the first suspicious session began.  
   - Correlate with SIEM/IDS to see if that IP appears elsewhere (bruteforce, scanning, prior alerts).

2. **Audit sudo misuse and root activity**  
   - Extract all `sudo` logs (`/var/log/auth.log`) for `admin` and any other users.  
   - Pay special attention to commands involving `sysctl`, `/proc/sys/vm/*`, editing of `/etc/sudoers*`, and shell escapes (`sudo su`, `sudo -s`).  
   - Review `root` shell histories for commands beyond vm.dirty_ratio tuning.

3. **Investigate kernel tuning changes**  
   - Determine current and prior values of `vm.dirty_ratio` and other VM tunables (`vm.dirty_background_ratio`, etc.).  
   - Correlate the timestamps of vm.dirty_ratio modifications with any large file operations (tar/rsync/scp, backups, database dumps, etc.) or unusual spikes in disk I/O.

4. **Assess NETLINK-based C2 / rootkit risk**  
   - List loaded kernel modules and compare against a known-good baseline; look for unsigned or unusual modules.  
   - Search memory and binaries for references to the specific NETLINK IDs (2918, 29437) and any custom netlink families.  
   - Examine any userland agents that might be wrapping bash to use NETLINK (LD_PRELOAD, custom shared libraries).

5. **Examine logrotate and logging configs for tampering**  
   - Diff `*/etc/logrotate.conf` and `*/etc/logrotate.d/*` against clean packages or backups.  
   - Look for unexpected `postrotate`/`prerotate`/`sharedscripts` sections that execute shells or nonstandard binaries.  
   - Review `rsyslog` config (`/etc/rsyslog.conf`, `/etc/rsyslog.d/*`) for dropped facilities, filters, or offloading to attacker-controlled destinations.

6. **Review init / job definitions**  
   - Audit Upstart or other init job definitions under `/etc/init/`, `/etc/init.d/`, `/lib/init`, `/etc/systemd/system/` (if present).  
   - Look for newly created or recently modified jobs/services that call shells, remote scripts, or obscure executables.  
   - Correlate job start/stop events with the times when dash shells executed `initctl` and `upstart-job`.

#### C. Environment-Wide Hunting

1. **Search for repeated patterns**  
   - Across other hosts, search telemetry for:  
     - `sudo` processes writing to `/proc/sys/vm/dirty_ratio` or invoking `sysctl` unusually.  
     - `logrotate` spawning `/bin/dash` or any shell instead of just `gzip`.  
     - `/bin/dash` executing `initctl` or `upstart-job`.  
     - Shells (`bash`, `dash`) with NETLINK endpoints similar to `NETLINK:*->NETLINK:0`.

2. **SSH & account abuse**  
   - Hunt for `admin` logins (or similar privileged accounts) from the same external IPs.  
   - Check for new users, group changes, or sudoers modifications across fleet.

3. **File integrity checks**  
   - Verify integrity of key binaries: `/usr/sbin/sshd`, `/bin/bash`, `/bin/dash`, `/usr/sbin/logrotate`, `/sbin/initctl`, `/lib/init/upstart-job`, libc, libdbus, libnih*.  
   - Use package manager verification or central golden images; re-install if any mismatches.

#### D. Remediation & Hardening

1. **Reset kernel tunables**  
   - Restore `vm.dirty_ratio` (and related VM settings) to vendor defaults or approved hardened values via `/etc/sysctl.conf` and reboot/reload.  
   - Ensure no malicious or unapproved sysctl entries exist in configuration files.

2. **Harden SSH**  
   - Enforce key‑based auth with MFA where possible; disable password login for privileged users.  
   - Restrict `sshd` exposure via firewall/VPN; enable rate‑limiting and anomaly detection on SSH.

3. **Harden sudo**  
   - Review and clean up `/etc/sudoers` and `/etc/sudoers.d/*` (specifically remove or validate `/etc/sudoers.d/iswitcher`).  
   - Enforce least privilege: avoid `NOPASSWD` for high‑risk commands; require TTY and logging for all sudo.

4. **Constrain logrotate & init abuse**  
   - Ensure logrotate configs do not contain arbitrary shell commands unless strictly necessary; separate operational scripts from core rotation.  
   - Protect `/etc/logrotate*` and init job directories with strict ownership and change‑control; monitor for edits.  
   - Consider disabling legacy initctl/upstart on systems where not needed, or at least alert on shells executing them.

5. **Enhance monitoring**  
   - Add detections for:
     - `sudo` → `sysctl` → `/proc/sys/*` writes (especially `vm.*`) from interactive TTYs.  
     - sshd spawning many shells from one session or long‑lived shells on one PTY.  
     - `logrotate` or cron‑spawned shells executing service-management tools (`initctl`, `systemctl`, `upstart-job`).  
     - Shells with direct NETLINK communications.

6. **Consider system rebuild**  
   - If rootkit or deep persistence cannot be ruled out (especially given NETLINK behavior), plan for a clean OS reinstallation from trusted media and restoration of only verified data/configs.

---

This graph shows a sophisticated post‑compromise campaign that stays heavily within native OS tooling. Effective response will depend on combining process‑graph insights above with log and config diffs, plus fleet‑wide hunting for similar patterns.
