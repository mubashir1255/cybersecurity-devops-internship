# Week 2 – Networking Fundamentals & Traffic Analysis

**Intern:** Mubashir Fayyaz
**Lab setup:** Kali Linux VM (`192.168.96.128`) and Ubuntu 26.04 VM (`192.168.96.129`) on a VMware NAT network (`192.168.96.0/24`)

## Contents

| File | Description |
|---|---|
| [`network-cheatsheet.md`](network-cheatsheet.md) | OSI vs TCP/IP, common ports, TCP vs UDP, subnetting reference |
| [`day1-ipcalc.txt`](day1-ipcalc.txt) | `ipcalc` output for 20 subnetting practice addresses |
| [`week2-proxy.conf`](week2-proxy.conf) | nginx reverse proxy / round-robin load balancer config |
| [`pcap-analysis-report.md`](pcap-analysis-report.md) | Incident report on a malicious PCAP (NetSupport Manager RAT) |
| [`pcap-findings.txt`](pcap-findings.txt) | Raw `tshark` output behind the report |
| [`screenshots/`](screenshots/) | Evidence screenshots, numbered in lab order |

## Labs

### 1. Addressing & subnetting
- Checked interfaces and routes on both VMs with `ip a`, `ip -br a` and `ip route`.
- Worked through 20 subnets with `ipcalc` (network, broadcast, host range, usable hosts).

### 2. DNS, HTTP & TLS tools
- `dig` A/MX/NS lookups and `nslookup`.
- `curl -I` for response headers and status codes; `openssl s_client` to read a site's certificate subject, issuer and validity dates.

### 3. Packet capture with Wireshark
- Ran vsftpd, nginx and SSH on Ubuntu, then captured traffic from Kali with `tcpdump` and Wireshark.
- Identified the TCP three-way handshake (`tcp.flags.syn == 1`).
- Showed why cleartext protocols are dangerous: the FTP `USER`/`PASS` and an HTTP `POST` login form are fully readable in the capture (Follow TCP Stream, `http.request.method == "POST"`).

### 4. Host firewall (UFW)
- Default deny incoming; allowed SSH (22) and HTTP (80) from anywhere, and FTP (21) only from the Kali host.
- Verified with `nc -zv`: 22/80/21 open, 4444 timed out.

### 5. nginx load balancer
- Two Python backends on ports 5001/5002 behind an nginx `upstream` pool ([`week2-proxy.conf`](week2-proxy.conf)).
- `nginx -t` passes; repeated requests are spread across Backend 1 and Backend 2.

### 6. Malicious PCAP analysis
Sample: `2026-11-10-traffic-analysis-exercise.pcap` from malware-traffic-analysis.net.

- **Victim:** `10.11.10.147`, host `DESKTOP-5OMVI3L`, user `edward.winslow`, domain `theluckyturkey.com`
- **Payload:** `5555.mp4` (~6.3 MB) downloaded from `96.62.224[.]200`
- **C2:** HTTP `POST` to `93.152.209[.]36/fakeurl.htm` every ~60 s for ~2 hours
- **Verdict:** NetSupport Manager RAT (User-Agent `NetSupport Manager/1.3` on all 125 beacons)

Full write-up, timeline, IOCs and recommendations: [`pcap-analysis-report.md`](pcap-analysis-report.md).

## Screenshots

| # | File | Shows |
|---|---|---|
| 01a | [kali-ip-a-route](screenshots/01a-kali-ip-a-route.png) | Kali `ip a` and `ip route` |
| 01b | [kali-ip-br](screenshots/01b-kali-ip-br.png) | Kali `ip -br a` |
| 01c | [ubuntu-ip](screenshots/01c-ubuntu-ip.png) | Ubuntu `ip a` / `ip -br a` |
| 02 | [ipcalc-subnetting](screenshots/02-ipcalc-subnetting.png) | `ipcalc` subnet results |
| 03 | [dig-nslookup](screenshots/03-dig-nslookup.png) | DNS lookups |
| 04 | [curl-openssl-tls](screenshots/04-curl-openssl-tls.png) | HTTP headers, 404 check, TLS certificate |
| 05 | [ubuntu-services-active](screenshots/05-ubuntu-services-active.png) | vsftpd, nginx, ssh active; FTP test user |
| 06 | [tcpdump-ftp-capture](screenshots/06-tcpdump-ftp-capture.png) | `tcpdump` capturing FTP traffic |
| 07a | [wireshark-ftp-user-pass](screenshots/07a-wireshark-ftp-user-pass.png) | Handshake and FTP USER/PASS packets |
| 07b | [curl-ftp-login-http-post](screenshots/07b-curl-ftp-login-http-post.png) | Generating the FTP login and HTTP POST |
| 07c | [tcp-handshake-syn](screenshots/07c-tcp-handshake-syn.png) | SYN / SYN-ACK filter |
| 08 | [ftp-password-stream](screenshots/08-ftp-password-stream.png) | Follow TCP Stream: FTP password in cleartext |
| 09 | [http-post-form-data](screenshots/09-http-post-form-data.png) | HTTP POST form username/password |
| 10a | [ufw-status-verbose](screenshots/10a-ufw-status-verbose.png) | UFW rules |
| 10b | [nc-port-test](screenshots/10b-nc-port-test.png) | Port test through the firewall |
| 11a | [nginx-test-ok](screenshots/11a-nginx-test-ok.png) | Backends, proxy config, `nginx -t` |
| 11b | [load-balancer-test](screenshots/11b-load-balancer-test.png) | Requests split across backends |
| 12a | [tshark-ip-conversations](screenshots/12a-tshark-ip-conversations.png) | Top IP conversations |
| 12b | [tshark-dhcp-nbns-hosts](screenshots/12b-tshark-dhcp-nbns-hosts.png) | Victim hostname and domain |
| 13a | [beacon-93-152-209-36](screenshots/13a-beacon-93-152-209-36.png) | 60-second C2 beacon |
| 13b | [payload-96-62-224-200](screenshots/13b-payload-96-62-224-200.png) | Payload download |
| 13c | [netsupport-confirmed](screenshots/13c-netsupport-confirmed.png) | `NetSupport Manager/1.3` User-Agent |

> The FTP/HTTP credentials visible in screenshots 07–09 are throwaway lab accounts, captured on purpose to show the risk of cleartext protocols.
