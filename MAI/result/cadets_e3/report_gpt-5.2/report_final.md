# Final Attack Summary

## IOC Catalog

| Graph | Node UUID | Label | Attack Story | Suggested Defense |
| --- | --- | --- | --- | --- |
| graph_13 | 800D270A-3F3A-11E8-A5CB-3FA3753A265A | None ipop3d | Executed /usr/local/libexec/ipop3d and serviced an external POP3 session (128.55.12.73:110 -> 128.55.12.118:45299) while performing DNS lookup activity to 128.55.12.10:53, consistent with mailbox access and potential data retrieval/exfiltration via POP3. | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_12 | 219DE547-3E7E-11E8-A5CB-3FA3753A265A | None XIM | Executed /tmp/XIM, generated entropy via /dev/random, and initiated outbound HTTP traffic to 53.158.101.118:80. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 0001A528-3E80-11E8-A5CB-3FA3753A265A | None test | Process 'None test' executed /tmp/test after multiple file open/read/close operations on unnamed file objects. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_12 | 7B30E76D-3E7D-11E8-A5CB-3FA3753A265A | None minions | Subject "None minions" executed the file /tmp/minions, consistent with launching a dropped/temporary-directory payload. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_12 | 5CD609A7-3E7F-11E8-A5CB-3FA3753A265A | None main | Process (subject) executed /tmp/main and performed multiple open/read/close operations on unnamed files, consistent with staging and running a dropped payload. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_6 | DED1A465-39AD-11E8-BF66-D9AA8AFF4A69 | None links | The process executed /usr/local/bin/links and established repeated outbound HTTP sessions from 128.55.12.73 to 209.88.90.8:80, exchanging data over multiple connections while updating the local state file /home/user/.links/links.h0. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_6 | 45D0AB76-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Spawned /usr/local/bin/links to exchange HTTP traffic with 207.138.235.231:80 (from 128.55.12.73:38169) while creating/using the local control socket /home/user/.links/socket, indicating remote-driven browser activity consistent with C2 over HTTP. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_6 | 58959643-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Process executed /usr/local/bin/links and performed repeated open/read/write/close operations on multiple unnamed file objects, consistent with retrieving and handling external content via a text-mode web client. | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_13 | 8B13F2F0-3F47-11E8-A5CB-3FA3753A265A | None ipop3d | Executed /usr/local/libexec/ipop3d and used it to resolve an external host via DNS (128.55.12.10:53) and transmit data over a POP3 session (128.55.12.73:110 -> 128.55.12.118:55490), consistent with abuse of POP3 for data movement/exfiltration rather than normal local mail servicing. | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_6 | 5D2E78BD-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Subject executed /usr/local/bin/links and performed HTTP communication from 128.55.12.73:53984 to 207.25.80.123:80 while repeatedly opening/reading/writing and closing multiple files. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 47E61FFC-3E80-11E8-A5CB-3FA3753A265A | None test | Executed /tmp/test on 128.55.12.73 and rapidly probed multiple internal 128.55.12.x hosts for common lateral-movement services (SSH/RDP/SMB/RPC/Kerberos/LDAP/DNS), while also initiating an outbound HTTP connection to 192.113.144.28:80 (possible C2 check-in). | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_6 | 51544E3C-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Executed /usr/local/bin/links and performed repeated open/read/close activity across many unnamed file objects, consistent with local discovery/collection of content for situational awareness. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_6 | 6663A225-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Process executed /usr/local/bin/links and read/wrote data over netflow 128.55.12.73:50530 -> 167.127.109.21:80 while opening/closing numerous unnamed file objects. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_6 | 516267F2-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Subject performed outbound UDP traffic consistent with DNS queries to 128.55.12.10:53 and also initiated suspicious connections to 13.37.4.3:1 after reading/closing unnamed files. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_6 | DEE00AB7-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Subject performed outbound network communications to external resolvers/hosts (UDP/53 and port 1) consistent with C2 beaconing or connectivity checks, while touching unnamed files. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_6 | 4C2CB21A-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Executed /usr/local/bin/links and exchanged HTTP data with 64.236.91.22:80 (128.55.12.73:50247), with associated read/write activity. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 42E4A848-3E7C-11E8-A5CB-3FA3753A265A | None tmux-1002 | Subject "tmux-1002" executed the file "/tmp/tmux-1002" and performed additional file opens/reads consistent with staging or runtime configuration access. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_6 | 6146F4D0-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Process executed /usr/local/bin/links and exchanged HTTP traffic (read/write) from 128.55.12.73:20892 to 216.66.26.25:80 while opening/closing multiple files. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 48289024-3E7E-11E8-A5CB-3FA3753A265A | None XIM | Executed /tmp/XIM and established outbound HTTP communication from 128.55.12.73:39242 to 53.158.101.118:80 while writing to local log/temp files. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_6 | C4055AF1-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Process executed /usr/local/bin/links and initiated outbound HTTP sessions from 128.55.12.73 to 167.127.109.21:80 while reading/writing data via those netflows. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_6 | 5D3EED61-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Process issued DNS send/recv to 128.55.12.10:53 and initiated repeated outbound connections to 207.25.80.123:1 while performing local file open/read activity. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | C4F4FF22-3E7B-11E8-A5CB-3FA3753A265A | None tmux-1002 | Executed /tmp/tmux-1002 from a transient /tmp location, followed by bursts of anonymous file opens/reads consistent with post-exec staging or configuration access. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_6 | 4C3D2E47-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Process performed outbound UDP communications to 128.55.12.10:53 (send/receive) and opened/read/closed unidentified files, with additional outbound traffic to 64.236.91.22:1. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_6 | 66720642-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Process issued DNS-like UDP traffic to 128.55.12.10:53 and connected outbound to 167.127.109.21:1, consistent with C2 discovery/beaconing activity. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 17C4C0C3-3E7D-11E8-A5CB-3FA3753A265A | None minions | Subject 'None minions' executed /tmp/minions and then performed multiple open/close and read operations on unnamed files, consistent with running a dropped payload from /tmp. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_6 | C413D852-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Process made outbound UDP DNS traffic to 128.55.12.10:53 and initiated multiple outbound connections to 167.127.109.21:1 while also accessing unnamed file objects. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_6 | 58A3BD0B-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Subject 58A3BD0B-39AD-11E8-BF66-D9AA8AFF4A69 repeatedly exchanged UDP/53 traffic with 128.55.12.10 (six send/receive cycles), consistent with DNS-based C2/beaconing, while also opening/reading/closing several unnamed files. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_6 | 6158B2CA-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Process issued outbound DNS-like traffic to 128.55.12.10:53 and attempted outbound connections to 216.66.26.25:1 while performing brief file open/read/close activity. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_6 | 45FBA95D-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Process 45FBA95D-39AD-11E8-BF66-D9AA8AFF4A69 performs DNS exchanges to 128.55.12.10:53 and initiates connections to external IP 207.138.235.231 on port 1 while also opening/reading unnamed files. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 4DA445A7-56DB-D353-9B56-AD9CD3D373D6 | /tmp/main | A file written in /tmp as "/tmp/main" was subsequently executed as a process ("main"), consistent with a staged payload drop-and-run. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_12 | 5026C48F-56BA-3E5B-BA56-DD382B3EC82B | /tmp/XIM | nginx wrote /tmp/XIM in /tmp and the dropped file was executed twice as process "XIM". | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_6 | 5D41369F-39AD-11E8-BF66-D9AA8AFF4A69 | localhost:-1->207.25.80.123:1 | Outbound netflow from localhost to 207.25.80.123 targeting destination port 1, consistent with low-port probing/scan behavior rather than normal service use. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_6 | 323ED9A0-39B1-11E8-BF66-D9AA8AFF4A69 | 128.55.12.73:17330->61.167.39.128:80 | Process "vUgefal" opened an outbound HTTP (TCP/80) connection from 128.55.12.73:17330 to 61.167.39.128:80, transmitted data, and promptly closed the session (likely a C2 beacon/check-in). | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_6 | 46000973-39AD-11E8-BF66-D9AA8AFF4A69 | 128.55.12.73:38169->207.138.235.231:80 | 128.55.12.73 initiated an outbound HTTP session to 207.138.235.231:80 and a local READ preceded a WRITE to the connection, indicating potential data exfiltration or C2 tasking with payload upload. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_6 | 5D41C713-39AD-11E8-BF66-D9AA8AFF4A69 | 128.55.12.73:53984->207.25.80.123:80 | Host 128.55.12.73 initiated an outbound HTTP session from ephemeral port 53984 to 207.25.80.123:80, exchanged data, then closed the connection (READ→WRITE→CLOSE). | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_6 | 4C40C094-39AD-11E8-BF66-D9AA8AFF4A69 | 128.55.12.73:50247->64.236.91.22:80 | 128.55.12.73 initiated an outbound HTTP connection to 64.236.91.22:80 and exchanged data (read/write) before closing the session. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 74D78344-4A18-265B-984A-8D22BB26DDCF | /tmp/minions | nginx wrote /tmp/minions and the resulting file was executed twice as process "minions". | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_6 | 615B6469-39AD-11E8-BF66-D9AA8AFF4A69 | localhost:-1->216.66.26.25:1 | Host initiated an outbound connection from an ephemeral/unknown local port to 216.66.26.25 on TCP/UDP port 1, then the session closed. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_6 | 6676453B-39AD-11E8-BF66-D9AA8AFF4A69 | localhost:-1->167.127.109.21:1 | Host initiated an outbound connection attempt from an ephemeral/unknown local port to 167.127.109.21 on destination port 1, an unusual low-numbered port often associated with scanning or covert C2. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_13 | 4FB30E44-3F1C-11E8-A5CB-3FA3753A265A | 128.55.12.73:63341->53.158.101.118:80 | 128.55.12.73 initiated an outbound HTTP connection from ephemeral port 63341 to external 53.158.101.118:80, consistent with C2 callback/beacon traffic associated with process 'pEja72mA'. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 482AD2B6-3E7E-11E8-A5CB-3FA3753A265A | 128.55.12.73:39242->53.158.101.118:80 | Process/subject "None XIM" on 128.55.12.73 opened an outbound HTTP connection (TCP/80) from ephemeral port 39242 to external host 53.158.101.118, consistent with C2 web beacons or remote tasking over HTTP. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_13 | E5A15412-68E0-FD54-A068-DD6114FD9040 | /tmp/pEja72mA | nginx wrote /tmp/pEja72mA and the dropped file was executed as process pEja72mA. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_6 | 615C1E31-39AD-11E8-BF66-D9AA8AFF4A69 | 128.55.12.73:20892->216.66.26.25:80 | 128.55.12.73 initiated an HTTP connection from ephemeral port 20892 to external 216.66.26.25:80, associated with process activity performing read->write and then close, consistent with outbound C2/beaconing or data exfiltration over HTTP. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_6 | C417F977-39AD-11E8-BF66-D9AA8AFF4A69 | 128.55.12.73:57436->167.127.109.21:80 | Host 128.55.12.73 initiated an outbound HTTP session to 167.127.109.21:80, exchanged data (read/write), and closed the connection—consistent with a beacon/check-in or payload retrieval over HTTP. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_6 | D384652A-39AF-11E8-BF66-D9AA8AFF4A69 | 128.55.12.73:19857->139.123.0.113:80 | Process "None vUgefal" on 128.55.12.73 established an outbound HTTP session to external host 139.123.0.113:80 and exchanged bidirectional data consistent with C2 beaconing/callback traffic. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_6 | 4C4049F3-39AD-11E8-BF66-D9AA8AFF4A69 | localhost:-1->64.236.91.22:1 | Local host initiated an outbound network connection attempt to 64.236.91.22 on TCP/UDP port 1, a low-numbered/typically-unused service port often probed during scanning/enumeration. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_6 | 615BB251-39AD-11E8-BF66-D9AA8AFF4A69 | localhost:-1->216.66.26.25:1 | Host initiated an outbound connection to 216.66.26.25 over destination port 1 (non-standard), consistent with suspicious probe/C2 handshake behavior. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_13 | 44CE72F2-30C7-E55C-8730-450E5CE558AE | /tmp/injectLog.txt | Process 'None pEja72mA' wrote /tmp/injectLog.txt to record outcomes/artifacts of a suspected process-injection attempt. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_12 | E5F1BC5B-052D-3F5F-AD05-928A8F3FF746 | /var/log/netlog | Process "None XIM" opened and wrote to /var/log/netlog, modifying a network-activity log artifact to impair auditing/visibility of attacker actions. | Inspect egress logs, quarantine sensitive hosts, and enforce DLP controls. |
| graph_6 | 674D8313-390A-11E8-BF66-D9AA8AFF4A69 | None nginx | Masqueraded "nginx" accepted inbound HTTP traffic on 128.55.12.73:80 and relayed it to a local service on 127.0.0.1:9000 while also issuing outbound HTTP requests to external IPs and writing a suspicious temp file (/tmp/vUgefal). | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_6 | F77E454D-CA07-6B5D-87CA-9EFDCD6BA3ED | /tmp/vUgefal | nginx (web-facing service) wrote /tmp/vUgefal and immediately enabled/triggered its execution as process vUgefal, consistent with attacker-driven write-to-disk and code execution via an exploited web request path. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_6 | C939CE42-5CBC-D053-BC5C-0E6373D04654 | /usr/local/bin/links | Executed /usr/local/bin/links multiple times (9) to interactively access web content, consistent with host-based recon and/or retrieval of attacker-controlled instructions/payload locations. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_12 | 84D440C2-4E50-4A5C-904E-C4772C4ACD5A | /tmp/test | A process created/wrote /tmp/test and executed it repeatedly (4 executions), consistent with staging and running a temporary payload. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_12 | DCBB8D5C-3E7F-11E8-A5CB-3FA3753A265A | None test | Process 'None test' executed /tmp/test and performed multiple open/read/close operations on unnamed file handles. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_6 | DEE34F1D-39AD-11E8-BF66-D9AA8AFF4A69 | localhost:-1->209.88.90.8:1 | Host initiated an outbound netflow from localhost (ephemeral/unknown source port) to 209.88.90.8 on destination port 1, then the session closed. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_6 | DEE38033-39AD-11E8-BF66-D9AA8AFF4A69 | localhost:-1->209.88.90.8:1 | Host initiated an outbound connection attempt from an ephemeral/unknown local port to external IP 209.88.90.8 on destination port 1. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_6 | 4C3FB75B-39AD-11E8-BF66-D9AA8AFF4A69 | localhost:-1->64.236.91.22:1 | Host initiated an outbound connection attempt from an unknown local port to 64.236.91.22 on TCP/UDP port 1, consistent with port-probing or beaconing to an unusual low-numbered service port. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_6 | 4C3FFFF4-39AD-11E8-BF66-D9AA8AFF4A69 | localhost:-1->64.236.91.22:1 | Local host initiated an outbound connection to external IP 64.236.91.22 on destination port 1, indicating suspicious low-port communication consistent with probe/C2 behavior. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_6 | 5D410EAF-39AD-11E8-BF66-D9AA8AFF4A69 | localhost:-1->207.25.80.123:1 | Local host initiated an outbound connection attempt to 207.25.80.123 on TCP/UDP port 1 (non-standard), consistent with probing or covert C2 signaling. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_6 | 5D415DC7-39AD-11E8-BF66-D9AA8AFF4A69 | localhost:-1->207.25.80.123:1 | Host initiated an outbound network connection from localhost to 207.25.80.123 on destination port 1, consistent with suspicious probing or non-standard C2 traffic. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_6 | 45FF453E-39AD-11E8-BF66-D9AA8AFF4A69 | localhost:-1->207.138.235.231:1 | Host initiated an outbound network connection from localhost (ephemeral/unknown source port) to 207.138.235.231 on TCP/UDP port 1, consistent with suspicious C2 reachability testing or beaconing to an external server. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_6 | 5165A0CE-39AD-11E8-BF66-D9AA8AFF4A69 | localhost:-1->13.37.4.3:1 | Local host initiated an outbound network flow to 13.37.4.3 on destination port 1, suggesting anomalous probing or C2 beacons over a non-standard service port. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_6 | 45FEFE6F-39AD-11E8-BF66-D9AA8AFF4A69 | localhost:-1->207.138.235.231:1 | Host initiated an outbound netflow connection to external IP 207.138.235.231 on TCP/1, indicating suspicious C2-style egress or probing activity. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_6 | 667691DF-39AD-11E8-BF66-D9AA8AFF4A69 | localhost:-1->167.127.109.21:1 | Host initiated outbound netflow from localhost to 167.127.109.21 on destination port 1, indicating suspicious external connectivity consistent with C2 check-in/probing. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_6 | 6675FF52-39AD-11E8-BF66-D9AA8AFF4A69 | localhost:-1->167.127.109.21:1 | Host initiated an outbound connection attempt to 167.127.109.21 on destination port 1 (uncommon), consistent with suspected C2 beaconing just before session termination. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_6 | 45FF8800-39AD-11E8-BF66-D9AA8AFF4A69 | localhost:-1->207.138.235.231:1 | Host initiated an outbound network connection from localhost to external IP 207.138.235.231 on destination port 1, consistent with suspicious C2/probing traffic. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_6 | 615B8BAD-39AD-11E8-BF66-D9AA8AFF4A69 | localhost:-1->216.66.26.25:1 | Local host initiated an outbound network connection to external IP 216.66.26.25 on destination port 1 (non-standard), indicative of suspicious beaconing or probing activity. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_6 | 51657708-39AD-11E8-BF66-D9AA8AFF4A69 | localhost:-1->13.37.4.3:1 | Host initiated an outbound network flow from localhost to external IP 13.37.4.3 on destination port 1 (non-standard), indicating suspicious external communication consistent with C2 or probing. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_6 | 516548D2-39AD-11E8-BF66-D9AA8AFF4A69 | localhost:-1->13.37.4.3:1 | Local host initiated an outbound connection attempt to external IP 13.37.4.3 on destination port 1 (localhost:-1->13.37.4.3:1), consistent with anomalous port scanning or a beacon/connectivity test. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_6 | C4177FB6-39AD-11E8-BF66-D9AA8AFF4A69 | localhost:-1->167.127.109.21:1 | Host initiated an outbound network connection to external IP 167.127.109.21 on TCP/1 (unusual port), consistent with suspicious C2 beaconing or probing. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_6 | C4174532-39AD-11E8-BF66-D9AA8AFF4A69 | localhost:-1->167.127.109.21:1 | Host initiated an outbound connection attempt from localhost to 167.127.109.21 on destination port 1 (abnormal low-port traffic), consistent with probing or C2 beaconing behavior. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |
| graph_13 | 11C65665-3DC3-11E8-A5CA-3FA3753A265A | None nginx | nginx-handling inbound HTTP on 128.55.12.73:80 wrote a suspicious transient payload to /tmp/pEja72mA and then initiated outbound HTTP connections to 76.56.184.25:80 and 155.162.39.48:80. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_13 | 4FB0BFEA-3F1C-11E8-A5CB-3FA3753A265A | None pEja72mA | Executed /tmp/pEja72mA, read from /dev/random for entropy, wrote /tmp/injectLog.txt, and initiated outbound HTTP traffic to 53.158.101.118:80 (C2 bootstrap during install/init). | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 11C64B2C-3DC3-11E8-A5CA-3FA3753A265A | None nginx | Masqueraded “nginx” accepted inbound HTTP on 128.55.12.73:80, proxied requests to 127.0.0.1:9000, and dropped suspicious artifacts to /tmp (tmux-1002, minions, font, XIM) while also initiating outbound HTTP connections to external IPs. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 21A20E29-3E7E-11E8-A5CB-3FA3753A265A | 128.55.12.73:60746->53.158.101.118:80 | Subject "None XIM" initiated an outbound HTTP connection from 128.55.12.73:60746 to 53.158.101.118:80 via EVENT_SENDTO, indicative of C2 beacon/callback over port 80. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | 8D6C33F4-3E75-11E8-A5CB-3FA3753A265A | None ipop3d | ipop3d (/usr/local/libexec/ipop3d) executed and established external communications by issuing DNS traffic to 128.55.12.10:53 and writing data over a POP3 session from 128.55.12.73:110 to remote 128.55.12.110:57284. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_12 | C0673518-10D2-B653-9210-73DC43B67299 | /usr/local/libexec/ipop3d | See graph-specific section | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_12 | 5453C813-1A0E-4359-8E1A-41B40943CDC5 | /tmp/tmux-1002 | nginx wrote a file to /tmp/tmux-1002 and the dropped artifact was executed twice as process 'tmux-1002', consistent with installing and launching a staged attacker tool/payload from a temporary directory. | Quarantine the host, delete the payload, and tighten execution controls (AppLocker/ASR). |
| graph_6 | D3822AFC-39AF-11E8-BF66-D9AA8AFF4A69 | None vUgefal | Executed /tmp/vUgefal, read /dev/random for entropy, wrote additional local file content, and initiated outbound HTTP connections to 139.123.0.113:80 and 61.167.39.128:80 for likely C2/payload retrieval. | Block outbound C2 destinations, rotate impacted credentials, and add detections for the protocol. |
| graph_6 | 58A6A6DC-39AD-11E8-BF66-D9AA8AFF4A69 | localhost:-1->128.55.12.10:53 | See graph-specific section | Validate the IOC on the affected host, contain if necessary, and enhance detections for similar activity. |
| graph_6 | C41709A1-39AD-11E8-BF66-D9AA8AFF4A69 | localhost:-1->167.127.109.21:1 | Local host initiated an outbound connection attempt to 167.127.109.21 on destination port 1 and immediately closed the flow, consistent with a probe/scan rather than a legitimate session. | Increase network monitoring, block the scanning source IPs, and review lateral movement attempts. |

## Per-Graph Reports

### Graph graph_12
## Graph graph_12 — Web-server compromise with multi-stage /tmp payloads, C2, and internal recon

### 1) Executive summary (attack flow)
- A process labeled **`nginx`** on **128.55.12.73:80** behaved as a **delivery/staging conduit**: it accepted inbound HTTP and proxied to a localhost backend (**127.0.0.1:9000**), then **wrote multiple executable-like artifacts into `/tmp`**.
- The dropped artifacts **`/tmp/XIM`**, **`/tmp/minions`**, and **`/tmp/tmux-1002`** were **executed shortly after being written**, establishing on-host code execution from a world-writable directory (high-confidence staging pattern).
- **`/tmp/XIM` executed and initiated outbound HTTP C2** to **53.158.101.118:80** (two distinct flows/ports observed) and **wrote to `/var/log/netlog`**, indicating likely **beaconing plus log/audit interference**.
- A separate staged payload **`/tmp/test`** was written by **XIM**, executed repeatedly, and one execution instance performed **broad internal service probing** across multiple **128.55.12.x** hosts and common lateral-movement ports (SSH/RDP/SMB/RPC/Kerberos/LDAP/DNS), indicating **internal discovery/lateral movement preparation**.
- **ipop3d** activity (DNS + POP3 session writes) appears **anomalous** but **is not proven** to be in the nginx→/tmp payload chain given missing direct linkage.

---

### 2) Timeline (kill-chain phases → related IOCs)

> Note: times are not provided in the dataset; ordering is derived from causal edges (write→execute→network) and analyst phase assignments.

**Delivery / Initial Access (Web-tier entrypoint)**
- **None nginx (11C64B2C-...)** — inbound HTTP on **128.55.12.73:80**, proxying to **127.0.0.1:9000**, and dropping `/tmp` artifacts.
  - Rationale: web-facing service acting as a dropper/proxy; atypical nginx behavior includes writing executables to `/tmp`.

**Installation / Staging (Drop-and-execute from /tmp)**
- **/tmp/XIM (5026C48F-...)** written by nginx and executed twice (spawns XIM subjects).
- **/tmp/minions (74D78344-...)** written by nginx and executed twice.
- **/tmp/tmux-1002 (5453C813-...)** written by nginx and executed twice.
- **/tmp/main (4DA445A7-...)** written by XIM and executed.
- **/tmp/test (84D440C2-...)** written by XIM and executed repeatedly (4 executions).

**Command & Control (External HTTP beacons/callbacks)**
- **None XIM (219DE547-...)** executes `/tmp/XIM`, reads `/dev/random`, sends HTTP to **53.158.101.118:80**.
- **None XIM (48289024-...)** executes `/tmp/XIM`, writes `/var/log/netlog`, and communicates with **53.158.101.118:80**.
- Netflows:
  - **128.55.12.73:60746→53.158.101.118:80 (21A20E29-...)**
  - **128.55.12.73:39242→53.158.101.118:80 (482AD2B6-...)**

**Reconnaissance / Discovery (Internal scanning)**
- **None test (47E61FFC-...)** executes `/tmp/test` and performs multi-host, multi-port probing in **128.55.12.0/24**, plus outbound HTTP to **192.113.144.28:80**.

**Actions on Objectives (Audit impairment / stealth support)**
- **/var/log/netlog (E5F1BC5B-...)** written by XIM — suspicious log modification consistent with defense evasion/audit impairment.

**Concurrent / Unlinked anomaly (needs correlation)**
- **None ipop3d (8D6C33F4-...)** executes `/usr/local/libexec/ipop3d`, does DNS to **128.55.12.10:53** and writes to POP3 netflow **128.55.12.73:110→128.55.12.110:57284**.
  - Status: anomalous, but chain linkage to nginx/XIM not proven by related_ioc references.

---

### 3) IOC analysis table

| Node UUID | Label | Event | Phase / Reason | Related IOC | Key Evidence (why malicious / suspicious) |
|---|---|---|---|---|---|
| 11C64B2C-3DC3-11E8-A5CA-3FA3753A265A | None nginx | Accepted inbound HTTP on 128.55.12.73:80, proxied to 127.0.0.1:9000, dropped `/tmp` artifacts | **Delivery** — web entrypoint/dropper proxy behavior | DD0A7BAF-... (127.0.0.1→127.0.0.1:9000) | Web-facing service writing executables to `/tmp` + subsequent exec chain is strongly consistent with web exploitation → staging. |
| 5026C48F-56BA-3E5B-BA56-DD382B3EC82B | /tmp/XIM | nginx wrote /tmp/XIM; executed twice | **Installation** — drop-and-execute | 11C64B2C-... (None nginx) | Concrete write-by-nginx then EXECUTE edges; `/tmp` execution is high-signal malicious staging. |
| 219DE547-3E7E-11E8-A5CB-3FA3753A265A | None XIM | Executed `/tmp/XIM`, read `/dev/random`, initiated outbound HTTP to 53.158.101.118:80 | **C2 / Execution** | 5026C48F-... (/tmp/XIM) | Execution from `/tmp` followed by direct socket send to external IP:80; entropy reads plausibly support crypto/sessioning for C2. |
| 21A20E29-3E7E-11E8-A5CB-3FA3753A265A | 128.55.12.73:60746->53.158.101.118:80 | Outbound HTTP sendto from XIM | **Command & Control** | 219DE547-... (None XIM) | Process-attributed flow to raw external IP; lacks benign browser/wget context and occurs immediately post-execution. |
| 48289024-3E7E-11E8-A5CB-3FA3753A265A | None XIM | Executed `/tmp/XIM`, wrote temp/log files, outbound HTTP to 53.158.101.118:80 | **C2 / Execution** | 5026C48F-... (/tmp/XIM) | Combines `/tmp` execution + external HTTP + writes into `/var/log` and `/tmp` (staging and likely evasion). |
| 482AD2B6-3E7E-11E8-A5CB-3FA3753A265A | 128.55.12.73:39242->53.158.101.118:80 | Outbound HTTP flow tied to XIM | **Command & Control** | 48289024-... (None XIM) | Bidirectional send/recv context without benign download tooling signature; external IP is stable C2 candidate. |
| E5F1BC5B-052D-3F5F-AD05-928A8F3FF746 | /var/log/netlog | XIM opened and wrote the file | **Actions on Objectives / Defense Evasion** — log tampering/audit impairment | 48289024-... (None XIM) | Unexpected process (“XIM”) is sole writer; log-like location under `/var/log` suggests concealment/poisoning rather than normal operation. |
| 84D440C2-4E50-4A5C-904E-C4772C4ACD5A | /tmp/test | Written and executed repeatedly (4x) | **Installation / Execution** — staged tool | 48289024-... (None XIM) | Write-then-execute pattern in `/tmp`, repeated invocation consistent with tool/loop/launcher behavior. |
| 47E61FFC-3E80-11E8-A5CB-3FA3753A265A | None test | Executed `/tmp/test`, scanned internal 128.55.12.x services, outbound HTTP to 192.113.144.28:80 | **Reconnaissance** — internal discovery/service scanning | 47EA0B5C-... (128.55.12.73→192.113.144.28:80) | Multi-host/multi-port probing including SMB/RPC/RDP/Kerberos/LDAP; very high file-handle churn suggests automation. |
| 4DA445A7-56DB-D353-9B56-AD9CD3D373D6 | /tmp/main | Written then executed as “main” | **Installation / Execution** | 48289024-... (None XIM) | Generic “main” in `/tmp` is typical of ad-hoc compiled payloads; write→execute sequence confirms code staging. |
| 74D78344-4A18-265B-984A-8D22BB26DDCF | /tmp/minions | nginx wrote and it was executed twice | **Installation / Execution** | 11C64B2C-... (None nginx) | nginx writing executable in `/tmp` followed by execution is a classic web exploitation staging chain. |
| 5453C813-1A0E-4359-8E1A-41B40943CDC5 | /tmp/tmux-1002 | nginx wrote and it was executed twice | **Installation** — masquerading tool | 11C64B2C-... (None nginx) | `/tmp` + “tmux-*” naming suggests masquerade; drop-and-execute by nginx suggests attacker tooling for interactive control. |
| 8D6C33F4-3E75-11E8-A5CB-3FA3753A265A | None ipop3d | Executed ipop3d, DNS to 128.55.12.10:53 and POP3 writes | **C2 (Anomalous / Unlinked)** | C0673518-... (/usr/local/libexec/ipop3d) | Unusual DNS+POP3 activity and high unlabeled file churn; however, may also reflect legitimate mail operations—requires integrity/time correlation with nginx/XIM chain. |

---

### 4) Mermaid diagram (key IOC relationship)

```mermaid
graph TD
  Attacker[Attacker<br>External Operator]:::attacker
  NginxProc[NginxProc<br>11C64B2C...]:::proc
  Backend[LocalBackend<br>127_0_0_1_9000]:::net

  FileXIM[MaliciousFile<br>tmp_XIM]:::file
  ProcXIM[MalProcess<br>XIM]:::proc
  C2Flow1[C2Flow<br>53_158_101_118_80]:::net
  LogNetlog[LogArtifact<br>var_log_netlog]:::file

  FileTest[StagedTool<br>tmp_test]:::file
  ProcTest[TestProcess<br>tmp_test_exec]:::proc
  Recon[InternalRecon<br>128_55_12_x]:::net

  Attacker -->|Exploit/HTTP delivery| NginxProc
  NginxProc -->|Proxy/Forward| Backend
  NginxProc -->|Drop payload| FileXIM
  FileXIM -->|Execute| ProcXIM
  ProcXIM -->|HTTP beacon| C2Flow1
  ProcXIM -->|Write/Tamper logs| LogNetlog
  ProcXIM -->|Write tool| FileTest
  FileTest -->|Execute repeatedly| ProcTest
  ProcTest -->|Scan services| Recon

  classDef attacker fill:#111827,stroke:#111827,color:#ffffff;
  classDef proc fill:#fde68a,stroke:#92400e,color:#111827;
  classDef file fill:#bfdbfe,stroke:#1d4ed8,color:#111827;
  classDef net fill:#fecaca,stroke:#991b1b,color:#111827;
```

Attack flow explanation: attacker-controlled HTTP traffic hits a compromised nginx-like process that proxies locally, drops `/tmp` payloads (XIM/test), XIM beacons to external C2 and tampers with logs, and `/tmp/test` performs internal reconnaissance.

---

### 5) Recommended next steps / containment guidance

**Immediate containment (high priority)**
- **Isolate host 128.55.12.73** from outbound internet access (at least block **53.158.101.118:80**) and restrict east-west traffic while preserving evidence.
- **Quarantine or collect** the dropped artifacts before cleanup (disk + memory):
  - `/tmp/XIM`, `/tmp/minions`, `/tmp/tmux-1002`, `/tmp/test`, `/tmp/main` (hash, file type, timestamps, permissions, extended attributes).
- **Stop/contain the suspicious nginx instance** only after evidence capture (process image path, cmdline, parent PID, open files, listening sockets); consider snapshotting VM if available.

**Investigation / scoping**
- Reconstruct **initial access**:
  - Identify inbound HTTP clients and requests that preceded `/tmp` writes (web access logs, reverse proxy logs, WAF logs). Focus on **128.55.12.122** and **128.55.12.110** as seen inbound peers.
  - Confirm whether the “nginx” process is legitimate: validate binary path, package integrity, loaded modules, and unexpected child processes.
- Validate **C2**:
  - Extract HTTP metadata (URI/Host/User-Agent) and timing for connections to **53.158.101.118:80**; check for beacon periodicity.
  - Hunt for other internal hosts contacting **53.158.101.118**.
- Investigate **lateral movement**:
  - Pivot to targeted internal systems (e.g., **128.55.12.10, .55, .67, .141, .110, .1**) for corroborating auth logs, SMB/RPC session logs, RDP/SSH session creation, and new process/service creation.

**Eradication / recovery**
- After triage, remove malicious artifacts and consider **rebuild** of the web server if integrity is uncertain.
- Rotate credentials potentially exposed via the web server (service accounts, SSH keys, application secrets). Review AD logs if Kerberos/LDAP were touched.
- Add detections:
  - Alert on **nginx (or any web service) writing executable files into `/tmp`** and subsequent execution.
  - Alert on **execution from `/tmp`** combined with outbound HTTP to raw IPs.
  - Alert on unexpected writers to **`/var/log/*`** (especially uncommon process names like XIM).

**ipop3d thread (parallel validation)**
- Verify whether **ipop3d** execution is expected on 128.55.12.73 (service manager context, baseline). If not expected, treat as potential second foothold.
- Validate `/usr/local/libexec/ipop3d` integrity (hash vs package), and review POP3/DNS logs for anomalous patterns.


### Graph graph_13
## Graph graph_13 — Web-server–centric intrusion with temp-drop execution and HTTP C2

### 1) Executive summary (attack flow)
- **Initial access via web service:** A process labeled **nginx** on **128.55.12.73:80** handled inbound HTTP traffic and then **wrote a randomly named executable into `/tmp`** (`/tmp/pEja72mA`). This dropper-like behavior is atypical for standard nginx operations.
- **Drop-and-execute:** The dropped file **`/tmp/pEja72mA` was executed** as a process labeled **`pEja72mA`**, strongly indicating successful code execution in the web-server context (classic post-exploitation staging).
- **Command & Control:** The `pEja72mA` process established **outbound HTTP** to **53.158.101.118:80** (bidirectional send/receive), consistent with **beaconing/tasking or payload retrieval**.
- **Post-exploitation tooling indicators:** `pEja72mA` accessed **`/dev/random`** (entropy generation) and wrote **`/tmp/injectLog.txt`**, a high-signal artifact name suggesting **process injection workflow logging** (defense evasion / credential access / execution in another process).
- **Additional suspicious service channel:** Two separate **ipop3d** executions serviced external POP3 sessions to **128.55.12.118** while also performing DNS requests to **128.55.12.10:53**. This may be legitimate POP3 usage, but in this intrusion context it can also represent **service abuse for data movement/exfiltration** or attacker-enabled remote access.

---

### 2) Timeline (kill-chain phases → IOCs)
> Note: Exact timestamps are not provided; ordering is inferred from causal/graph relationships.

1. **Delivery (Web entry)**
   - **IOC:** `11C65665-...` (None nginx)
   - **Observed:** Inbound HTTP on **128.55.12.73:80** and near-immediate write of `/tmp/pEja72mA`.

2. **Exploitation (Dropper staged + executed)**
   - **IOC:** `E5A15412-...` (`/tmp/pEja72mA`)
   - **Observed:** File written by nginx and then executed (spawned/associated with `pEja72mA`).

3. **Command & Control (HTTP egress)**
   - **IOC:** `4FB0BFEA-...` (None pEja72mA)
   - **IOC:** `4FB30E44-...` (128.55.12.73:63341→53.158.101.118:80)
   - **Observed:** Outbound HTTP session with bidirectional traffic tied directly to `pEja72mA`.

4. **Actions on Objectives (Injection-oriented logging / likely stealth execution)**
   - **IOC:** `44CE72F2-...` (`/tmp/injectLog.txt`)
   - **Observed:** `pEja72mA` wrote a dedicated injection-themed log in `/tmp`.

5. **Potential secondary channel / data movement (POP3 service)**
   - **IOC:** `800D270A-...` (None ipop3d) + POP3 flow `128.55.12.73:110→128.55.12.118:45299`
   - **IOC:** `8B13F2F0-...` (None ipop3d) + POP3 flow `128.55.12.73:110→128.55.12.118:55490`
   - **Observed:** External POP3 sessions plus DNS activity; suspicious in isolation and noteworthy given confirmed web compromise.

**Missing/unclear phases (from leader report):** Reconnaissance, Weaponization, Installation/persistence (no explicit persistence artifacts captured).

---

### 3) IOC analysis table

| Node UUID | Label | Event | Phase/Reason | Related IOC | Key Evidence (why malicious / suspicious) |
|---|---|---|---|---|---|
| 11C65665-3DC3-11E8-A5CA-3FA3753A265A | None nginx | Web-facing nginx handled inbound :80, wrote `/tmp/pEja72mA`, and showed outbound HTTP to external IPs | **Delivery** (web service used to deliver/drop payload) | `E5A15412-...` `/tmp/pEja72mA` | **High-signal dropper pattern:** web server writing a random executable into `/tmp` followed by execution chain; outbound external HTTP from nginx context increases compromise likelihood. |
| E5A15412-68E0-FD54-A068-DD6114FD9040 | /tmp/pEja72mA | nginx wrote the file and it was executed as `pEja72mA` | **Exploitation** (drop-and-execute from `/tmp`) | `11C65665-...` None nginx | `/tmp` + random name + direct execute edge → classic post-exploitation staging; bridges web process to attacker code execution. |
| 4FB0BFEA-3F1C-11E8-A5CB-3FA3753A265A | None pEja72mA | Executed `/tmp/pEja72mA`, read `/dev/random`, wrote `/tmp/injectLog.txt`, and initiated outbound HTTP | **C2 / Installation-like init** (implant startup + egress) | `E5A15412-...` `/tmp/pEja72mA` | **Combined indicators:** execution from `/tmp` + entropy reads + injection log write + outbound HTTP to external IP; aligns with active implant behavior. |
| 4FB30E44-3F1C-11E8-A5CB-3FA3753A265A | 128.55.12.73:63341->53.158.101.118:80 | Outbound HTTP session to external IP (bidirectional traffic) tied to `pEja72mA` | **Command & Control** | `4FB0BFEA-...` None pEja72mA | Raw-IP HTTP egress + explicit process linkage (send/recv) → typical C2 channel. |
| 44CE72F2-30C7-E55C-8730-450E5CE558AE | /tmp/injectLog.txt | `pEja72mA` wrote an injection-themed log to `/tmp` | **Actions on Objectives** (injection workflow evidence) | `4FB0BFEA-...` None pEja72mA | Filename strongly suggests process injection activity; single-purpose temp artifact written by suspicious process. |
| 800D270A-3F3A-11E8-A5CB-3FA3753A265A | None ipop3d | Executed ipop3d, DNS to 128.55.12.10:53, POP3 session 128.55.12.73:110→128.55.12.118:45299 | **Actions on Objectives** (possible data movement via POP3) | `800D0FE9-...` POP3 netflow | External POP3 session plus service execution is not inherently malicious, but in context of confirmed compromise can indicate mailbox access/exfil or attacker-enabled access channel. |
| 8B13F2F0-3F47-11E8-A5CB-3FA3753A265A | None ipop3d | Executed ipop3d, DNS to 128.55.12.10:53, POP3 session 128.55.12.73:110→128.55.12.118:55490 | **Actions on Objectives** (possible exfil/interactive access) | `C0673518-...` `/usr/local/libexec/ipop3d` | Similar to prior ipop3d instance; repeated external POP3 sessions can be legitimate but merit validation for anomalous client/source and mailbox access patterns. |

---

### 4) Key IOCs (prioritized)
**High confidence malicious/suspicious (core intrusion chain)**
- **Host/Service:** 128.55.12.73 (nginx on :80)
- **Dropped executable:** `/tmp/pEja72mA` (UUID `E5A15412-...`)
- **Executed payload/process:** `pEja72mA` (UUID `4FB0BFEA-...`)
- **C2 netflow:** `128.55.12.73:63341 -> 53.158.101.118:80` (UUID `4FB30E44-...`)
- **Injection artifact:** `/tmp/injectLog.txt` (UUID `44CE72F2-...`)

**Secondary/needs validation (possible service abuse channel)**
- **External client:** 128.55.12.118 (POP3 client connecting to 128.55.12.73:110)
- **Service binary path:** `/usr/local/libexec/ipop3d` (presented as benign in file-node neighborhood but still important to integrity-check in this incident context)

---

### 5) Mermaid diagram (key IOC relationships)
```mermaid
graph TD
  classDef attacker fill:#ffd7d7,stroke:#b30000,stroke-width:1px;
  classDef proc fill:#e8f0ff,stroke:#1f4acc,stroke-width:1px;
  classDef file fill:#fff7db,stroke:#8a6d00,stroke-width:1px;
  classDef net fill:#e7fff1,stroke:#0b6b2a,stroke-width:1px;
  classDef host fill:#f2f2f2,stroke:#555,stroke-width:1px;

  Attacker[Attacker]:::attacker
  VictimHost[VictimHost<br>128_55_12_73]:::host
  NginxProc[NginxProc<br>nginx_11C6566]:::proc
  DropFile[MaliciousFile<br>tmp_pEja72mA]:::file
  PayloadProc[PayloadProc<br>pEja72mA_4FB0BFE]:::proc
  InjectLog[Artifact<br>tmp_injectLog]:::file
  C2Server[C2Server<br>53_158_101_118_80]:::net
  Pop3Svc[Pop3Service<br>ipop3d_800D270]:::proc
  Pop3Client[Pop3Client<br>128_55_12_118]:::net

  Attacker -->|Exploit via HTTP_80| VictimHost
  VictimHost -->|Web service context| NginxProc
  NginxProc -->|Write dropper| DropFile
  DropFile -->|Execute| PayloadProc
  PayloadProc -->|HTTP beacon_tasking| C2Server
  PayloadProc -->|Write injection log| InjectLog
  Pop3Client -->|POP3 session to 110| Pop3Svc
  Pop3Svc -->|Possible data movement| Pop3Client
```
**Flow explanation:** Attacker traffic reaches the nginx service on 128.55.12.73, which drops and executes `/tmp/pEja72mA` (pEja72mA), leading to HTTP C2 with 53.158.101.118 and injection-related logging, with separate ipop3d POP3 sessions potentially used for data access/exfiltration.

---

### 6) Recommended next steps / containment guidance

**Immediate containment (priority)**
1. **Isolate host 128.55.12.73** from the internet (or at least block egress) to prevent continued C2/exfil.
2. **Block network indicators** at perimeter and EDR:
   - `53.158.101.118:80` (C2)
   - Consider temporary monitoring/controls on POP3 traffic between `128.55.12.73:110` and `128.55.12.118` until legitimacy is confirmed.
3. **Quarantine artifacts** (preserve for forensics before deletion):
   - `/tmp/pEja72mA`
   - `/tmp/injectLog.txt`

**Investigation / verification (high value pivots)**
1. **Collect and analyze `/tmp/pEja72mA`:** hash, file type (ELF/script), strings, packer indicators; detonate in sandbox if allowed.
2. **Retrieve `/tmp/injectLog.txt` contents:** identify target PIDs/process names, success/failure codes, and any harvested material markers.
3. **Pull nginx access/error logs** around the drop time to identify the **delivering request** (URI, method, source IP, user-agent) and confirm the initial vector.
4. **Obtain HTTP telemetry** for the C2 flow (Host header, URIs, user-agent, response sizes, periodicity) to classify beacon vs download vs exfil.
5. **Validate ipop3d legitimacy vs abuse:**
   - Confirm whether POP3 is expected on this host.
   - Review authentication logs / mailbox access patterns for sessions from `128.55.12.118`.
   - Integrity-check `/usr/local/libexec/ipop3d` (hash/mtime/package provenance).

**Eradication / recovery**
- If compromise is confirmed: rotate credentials potentially exposed via injection or mailbox access; rebuild the web server from known-good images; patch/mitigate the vulnerable web entry point (nginx module/app backend on localhost:9000 if applicable).
- Add detections for: **nginx writing executables to `/tmp`**, **execution from `/tmp`**, and **raw-IP HTTP egress from non-browser processes**.


### Graph graph_6
## Graph graph_6

### 1) Executive Summary (Attack Flow)

Host **128.55.12.73** shows a multi-step intrusion consistent with **web-entry → drop-and-execute → HTTP C2 → LOLBIN-driven follow-on comms and probing**.

- **Initial access / delivery:** A process labeled **nginx** accepted inbound HTTP on **:80** and relayed traffic to a local service **127.0.0.1:9000**, while also writing a suspicious executable-looking file **/tmp/vUgefal**.
- **Exploitation & execution:** **/tmp/vUgefal** was subsequently **executed** as process **vUgefal**, strongly indicating an attacker-controlled write-to-disk followed by execution.
- **C2 establishment:** **vUgefal** immediately performed **short-lived outbound HTTP check-ins** to **139.123.0.113:80** and **61.167.39.128:80**, and accessed **/dev/random** (likely for entropy/session IDs/crypto).
- **Sustained outbound activity via LOLBIN:** The host repeatedly executed **/usr/local/bin/links** (text-mode web client) and generated outbound HTTP to multiple external IPs, while creating/using `.links` artifacts (e.g., **/home/user/.links/links.h0**, **/home/user/.links/socket**).
- **Anomalous low-port probing/covert channel:** Multiple external destinations were contacted on **destination port 1** (e.g., **207.25.80.123:1**, **167.127.109.21:1**, **216.66.26.25:1**, **207.138.235.231:1**, **64.236.91.22:1**, **13.37.4.3:1**), consistent with probing, port-knocking, or a nonstandard beacon channel.
- **Potential data movement:** At least one outbound HTTP flow (**128.55.12.73:38169 → 207.138.235.231:80**) showed a **local READ → network WRITE** pattern, consistent with **C2 task output upload or exfiltration**, though file-level provenance is not fully resolved.

> Note on verdict confidence: Some individual netflows were labeled BENIGN in isolation by prior determinations, but **the combined chain** (web dropper → /tmp execution → immediate external HTTP + repeated links-driven external comms + port-1 probing) strongly supports **malicious campaign activity**.

---

### 2) Timeline (Kill-Chain Phases → Key IOCs)

> Ordered chronologically based on the observed campaign narrative.

1. **Delivery / Initial Access (web-facing service)**
   - **674D8313-390A-11E8-BF66-D9AA8AFF4A69 (None nginx)**: inbound HTTP on **128.55.12.73:80** relayed to **127.0.0.1:9000**, and writes **/tmp/vUgefal**.

2. **Exploitation (write-to-disk enabling exec)**
   - **F77E454D-CA07-6B5D-87CA-9EFDCD6BA3ED (/tmp/vUgefal)**: written by nginx and then executed (drop-and-execute).

3. **Installation / Execution (payload runtime setup)**
   - **D3822AFC-39AF-11E8-BF66-D9AA8AFF4A69 (None vUgefal)**: executes from **/tmp**, reads **/dev/random**, writes additional files (unresolved), then initiates external communications.

4. **Command & Control (HTTP over 80)**
   - **D384652A-39AF-11E8-BF66-D9AA8AFF4A69 (128.55.12.73:19857→139.123.0.113:80)**: bidirectional HTTP associated with vUgefal.
   - **323ED9A0-39B1-11E8-BF66-D9AA8AFF4A69 (128.55.12.73:17330→61.167.39.128:80)**: short-lived outbound HTTP consistent with beacon/check-in.

5. **Command & Control / Execution via LOLBIN (links)**
   - Repeated executions of **/usr/local/bin/links** with outbound HTTP to multiple external IPs:
     - **45D0AB76 / 46000973** → **207.138.235.231:80**
     - **5D2E78BD / 5D41C713** → **207.25.80.123:80**
     - **4C2CB21A / 4C40C094** → **64.236.91.22:80**
     - **6146F4D0 / 615C1E31** → **216.66.26.25:80**
     - **C4055AF1 / C417F977** → **167.127.109.21:80**
     - **DED1A465** → multiple sessions to **209.88.90.8:80** plus updates to **/home/user/.links/links.h0**

6. **Reconnaissance / Covert probing (destination port 1)**
   - Repeated outbound to external IPs on **port 1**, often preceded by UDP/53 activity:
     - **207.25.80.123:1** (e.g., **5D410EAF**, **5D415DC7**, **5D41369F**)
     - **167.127.109.21:1** (e.g., **6675FF52**, **C41709A1**)
     - **216.66.26.25:1** (e.g., **615B6469**, **615BB251**)
     - **207.138.235.231:1** (e.g., **45FEFE6F**, **45FF8800**)
     - **64.236.91.22:1** (e.g., **4C4049F3**, **4C3FFFF4**)
     - **13.37.4.3:1** (e.g., **5165A0CE**, **516548D2**)

7. **Actions on Objectives (suspected exfil / task output upload)**
   - **46000973 (128.55.12.73:38169→207.138.235.231:80)**: READ→WRITE→CLOSE pattern suggests possible data movement; requires content/volume correlation.

---

### 3) IOC Analysis Table

| Node UUID | Label | Event | Phase/Reason | Related IOC | Key Evidence / Malicious Rationale |
|---|---|---|---|---|---|
| 674D8313-390A-11E8-BF66-D9AA8AFF4A69 | None nginx | Accepted inbound HTTP on :80, relayed to 127.0.0.1:9000; wrote /tmp/vUgefal; outbound HTTP seen | **Delivery / C2 proxying** | DE7C9B73-39A6-11E8-BF66-D9AA8AFF4A69 (127.0.0.1→127.0.0.1:9000) | Web-facing process performing **relay to localhost service** + **drops /tmp payload** is consistent with exploitation/delivery chain. Outbound HTTP by nginx is atypical unless explicitly configured as proxy and should be validated. |
| F77E454D-CA07-6B5D-87CA-9EFDCD6BA3ED | /tmp/vUgefal | nginx wrote it; then executed as vUgefal | **Exploitation / Execution** | 674D8313-390A-11E8-BF66-D9AA8AFF4A69 (None nginx) | Strong **drop-and-execute** pattern from **/tmp** with random name; web server writing executable content is high-confidence malicious. |
| D3822AFC-39AF-11E8-BF66-D9AA8AFF4A69 | None vUgefal | Executed /tmp/vUgefal; read /dev/random; outbound HTTP to external IPs | **Installation / Execution** | F77E454D-CA07-6B5D-87CA-9EFDCD6BA3ED (/tmp/vUgefal) | Execution from /tmp + immediate network beacons + entropy reads is characteristic of malware initialization (IDs/crypto) and C2 bootstrap. |
| D384652A-39AF-11E8-BF66-D9AA8AFF4A69 | 128.55.12.73:19857→139.123.0.113:80 | vUgefal bidirectional HTTP session | **Command & Control** | D3822AFC-39AF-11E8-BF66-D9AA8AFF4A69 (None vUgefal) | Outbound HTTP from suspicious process context with send/recv semantics supports C2 callback/tasking over web ports. |
| 323ED9A0-39B1-11E8-BF66-D9AA8AFF4A69 | 128.55.12.73:17330→61.167.39.128:80 | vUgefal short-lived send/close | **Command & Control** | D3822AFC-39AF-11E8-BF66-D9AA8AFF4A69 (None vUgefal) | Short-lived outbound HTTP is consistent with beacon/check-in or lightweight staging; suspicious due to /tmp payload origin. |
| C939CE42-5CBC-D053-BC5C-0E6373D04654 | /usr/local/bin/links | Executed repeatedly (9) | **LOLBIN usage (Recon/C2 enabler)** | (various links subjects) | Legit binary can be dual-use; repeated executions in compromise context + paired outbound HTTP to many external IPs suggests abuse for retrieval/tasking. |
| 45D0AB76-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Spawned links; used /home/user/.links/socket; HTTP to 207.138.235.231:80 | **Command & Control** | 46000973-39AD-11E8-BF66-D9AA8AFF4A69 (128.55.12.73→207.138.235.231:80) | `links` used as network client to fixed external IP; `.links/socket` indicates possible automation/control channel. |
| 46000973-39AD-11E8-BF66-D9AA8AFF4A69 | 128.55.12.73:38169→207.138.235.231:80 | Outbound HTTP with READ→WRITE→CLOSE | **C2 / Suspected Exfil** | 45D0AB76-39AD-11E8-BF66-D9AA8AFF4A69 (None links) | READ then WRITE to external HTTP suggests sending collected output/task results; validate bytes out and preceding file reads for exfil confirmation. |
| 5D2E78BD-39AD-11E8-BF66-D9AA8AFF4A69 | None links | links execution + HTTP to 207.25.80.123:80 | **Command & Control** | 5D41C713-39AD-11E8-BF66-D9AA8AFF4A69 (128.55.12.73→207.25.80.123:80) | Scriptable browser generating direct-to-IP HTTP is consistent with C2/payload retrieval rather than ordinary user browsing. |
| 5D41C713-39AD-11E8-BF66-D9AA8AFF4A69 | 128.55.12.73:53984→207.25.80.123:80 | Outbound HTTP read/write/close | **Command & Control** | 5D2E78BD-39AD-11E8-BF66-D9AA8AFF4A69 (None links) | Completed HTTP exchange with data transfer semantics; suspicious endpoint and tooling context (links + other anomalies). |
| 4C2CB21A-39AD-11E8-BF66-D9AA8AFF4A69 | None links | links execution + HTTP to 64.236.91.22:80 | **Command & Control** | 4C40C094-39AD-11E8-BF66-D9AA8AFF4A69 (128.55.12.73→64.236.91.22:80) | Multiple external HTTP endpoints used by same tool suggests distributed infrastructure; verify host headers/URIs. |
| 4C40C094-39AD-11E8-BF66-D9AA8AFF4A69 | 128.55.12.73:50247→64.236.91.22:80 | Outbound HTTP with read/write | **Command & Control** | 4C2CB21A-39AD-11E8-BF66-D9AA8AFF4A69 (None links) | Bidirectional flow indicates actual app-layer exchange; suspicious in combination with port-1 probing elsewhere. |
| 6146F4D0-39AD-11E8-BF66-D9AA8AFF4A69 | None links | links execution + HTTP to 216.66.26.25:80 | **Command & Control** | 615C1E31-39AD-11E8-BF66-D9AA8AFF4A69 (128.55.12.73→216.66.26.25:80) | Another external HTTP endpoint used by links; suggests C2 rotation or staging.
| 615C1E31-39AD-11E8-BF66-D9AA8AFF4A69 | 128.55.12.73:20892→216.66.26.25:80 | Outbound HTTP read/write/close | **Command & Control / possible data transfer** | 6146F4D0-39AD-11E8-BF66-D9AA8AFF4A69 (None links) | Completed session with data exchange; investigate for periodicity and payload sizes. |
| C4055AF1-39AD-11E8-BF66-D9AA8AFF4A69 | None links | links execution + HTTP to 167.127.109.21:80 | **Command & Control** | C417F977-39AD-11E8-BF66-D9AA8AFF4A69 (128.55.12.73→167.127.109.21:80) | Multiple sessions to same external IP suggest recurring retrieval/beaconing.
| C417F977-39AD-11E8-BF66-D9AA8AFF4A69 | 128.55.12.73:57436→167.127.109.21:80 | Outbound HTTP read/write/close | **Command & Control / Delivery (staging)** | C4055AF1-39AD-11E8-BF66-D9AA8AFF4A69 (None links) | Request/response-like behavior with close; could be payload retrieval or task polling.
| 58A3BD0B-39AD-11E8-BF66-D9AA8AFF4A69 | None links | Repeated UDP/53 exchanges to 128.55.12.10 | **C2 support (DNS)** | 58A5B29F-39AD-11E8-BF66-D9AA8AFF4A69 (localhost→128.55.12.10:53) | Multiple send/recv cycles to a specific resolver can support beaconing/tunneling; confirm via DNS logs (domains, record types, entropy). |
| DEE34F1D-39AD-11E8-BF66-D9AA8AFF4A69 | localhost:-1→209.88.90.8:1 | Outbound to port 1 then closed | **C2 / probing** | DEE00AB7-39AD-11E8-BF66-D9AA8AFF4A69 (None links) | Destination **port 1** is anomalous; short-lived/close-only telemetry fits reachability test or covert channel attempt. |
| 5D410EAF-39AD-11E8-BF66-D9AA8AFF4A69 | localhost:-1→207.25.80.123:1 | Outbound to port 1 | **C2 / probing** | 5D3EED61-39AD-11E8-BF66-D9AA8AFF4A69 (None links) | Repeated port-1 attempts to a host also contacted on :80 suggests dual-channel probing or custom beacon handshake.
| C41709A1-39AD-11E8-BF66-D9AA8AFF4A69 | localhost:-1→167.127.109.21:1 | Outbound probe then close | **Reconnaissance** | C413D852-39AD-11E8-BF66-D9AA8AFF4A69 (None links) | Port-1 traffic is consistent with probe/scan-like activity; validate transport (TCP/UDP), packet counts, and whether it precedes :80 sessions.

---

### 4) Mermaid Diagram (Key IOC Relationships)

```mermaid
graph TD
  Attacker[Attacker<br>External]:::attacker
  NginxProc[NginxProc<br>nginx_masq]:::process
  LocalSvc[LocalService<br>127_0_0_1_9000]:::service
  DropFile[MaliciousFile<br>tmp_vUgefal]:::malware
  Payload[MalwareProcess<br>vUgefal]:::malware
  C2_1[C2_Server1<br>139_123_0_113_80]:::c2
  C2_2[C2_Server2<br>61_167_39_128_80]:::c2
  LinksProc[LOLBIN_Process<br>links]:::process
  C2_HTTPA[C2_HTTPA<br>207_138_235_231_80]:::c2
  C2_HTTPB[C2_HTTPB<br>167_127_109_21_80]:::c2
  Probe[Port1_Probing<br>dst_port_1]:::probe

  Attacker -->|HTTP requests to :80| NginxProc
  NginxProc -->|Relays traffic| LocalSvc
  NginxProc -->|Drops file| DropFile
  DropFile -->|Executes| Payload
  Payload -->|HTTP beacon| C2_1
  Payload -->|HTTP beacon| C2_2
  Payload -->|Spawns/Drives| LinksProc
  LinksProc -->|HTTP sessions| C2_HTTPA
  LinksProc -->|HTTP sessions| C2_HTTPB
  LinksProc -->|Connectivity tests| Probe

  classDef attacker fill:#111827,color:#fff,stroke:#111827;
  classDef process fill:#e5e7eb,color:#111827,stroke:#374151;
  classDef service fill:#dbeafe,color:#111827,stroke:#1d4ed8;
  classDef malware fill:#fee2e2,color:#111827,stroke:#b91c1c;
  classDef c2 fill:#ffedd5,color:#111827,stroke:#c2410c;
  classDef probe fill:#fef3c7,color:#111827,stroke:#b45309;
```

This diagram summarizes the observed campaign: external HTTP traffic enters via an nginx-like service, drops and executes **/tmp/vUgefal**, which beacons over HTTP and drives additional `links`-based outbound C2 and port-1 probing.

---

### 5) Recommended Next Steps / Containment Guidance

**Immediate containment (high priority):**
1. **Isolate host 128.55.12.73** from the internet (or at minimum block outbound to listed external IOCs) to stop C2/exfil.
2. **Block/monitor egress** to:
   - **139.123.0.113:80**, **61.167.39.128:80**
   - **207.138.235.231:80**, **207.25.80.123:80**, **64.236.91.22:80**, **216.66.26.25:80**, **167.127.109.21:80**, **209.88.90.8:80**
   - **Any outbound to destination port 1** (especially to **207.25.80.123**, **167.127.109.21**, **216.66.26.25**, **207.138.235.231**, **64.236.91.22**, **13.37.4.3**, **209.88.90.8**)

**Host triage / forensics (confirm compromise & scope):**
1. **Acquire and analyze `/tmp/vUgefal`**:
   - Hashes (SHA256), strings, file type, compile metadata, YARA scan.
   - Timestamps and ownership; verify which **nginx user/worker** created it.
2. **Validate nginx legitimacy vs masquerade:**
   - Process executable path, hash, command line, parent, loaded modules.
   - Confirm whether nginx is configured as a reverse proxy to **127.0.0.1:9000** and whether that upstream is expected.
3. **Identify the listener on `127.0.0.1:9000`:**
   - Map PID → binary path → parent chain; check if it is a backdoor or unexpected service.
4. **Inspect `.links` artifacts**:
   - Review contents and timeline of **/home/user/.links/links.h0**; extract visited URLs.
   - Investigate **/home/user/.links/socket** usage and whether another process was controlling links.
5. **Check for persistence and follow-on payloads:**
   - Cron/systemd units, `/etc/rc*`, user shell profiles, `~/.ssh/authorized_keys`, web roots.
   - Search for additional `/tmp/*` executables and recently modified binaries under `/usr/local/bin`.

**Network validation (C2 vs benign web):**
1. Pull HTTP metadata (Host header, URI, User-Agent, bytes in/out) for the key flows:
   - vUgefal → **139.123.0.113:80**, **61.167.39.128:80**
   - links → **207.138.235.231:80**, **167.127.109.21:80**, **207.25.80.123:80**, etc.
2. Confirm whether **port-1 traffic** is real (TCP vs UDP, flags, bytes/packets) vs telemetry artifact.
3. Validate DNS traffic to **128.55.12.10:53**:
   - Domains queried, record types, entropy/length distributions, response sizes.

**Detection engineering / hunting:**
- Alert on **web server processes writing executables in /tmp** and subsequent exec.
- Alert on **execution from /tmp** with immediate outbound HTTP.
- Alert on **`/usr/local/bin/links`** used non-interactively or spawning repeated external HTTP sessions.
- Block/alert on outbound connections to **destination port 1**.

---

### Analyst Notes (Gaps / What’s Missing)

- **Weaponization** is not visible in host telemetry (expected).
- **Actions on Objectives** are suggested (READ→WRITE HTTP), but **explicit exfil targets** are not identified due to unresolved `file::None` artifacts; resolving those file nodes and correlating to netflow bytes is required to confirm data theft.

