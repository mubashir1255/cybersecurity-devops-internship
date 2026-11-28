# Network Cheat Sheet — Week 2

## OSI vs TCP/IP

| # | OSI layer | Job | Examples | TCP/IP | Attack example |
|---|---|---|---|---|---|
| 7 | Application | User-facing protocols | HTTP, DNS, SSH, FTP | Application | SQL injection |
| 6 | Presentation | Format, encryption | TLS, JPEG, UTF-8 | Application | SSL stripping |
| 5 | Session | Open/keep conversations | Sessions, RPC | Application | Session hijacking |
| 4 | Transport | Port-to-port delivery | TCP, UDP | Transport | SYN flood |
| 3 | Network | Routing between networks | IP, ICMP | Internet | IP spoofing |
| 2 | Data Link | Local delivery by MAC | Ethernet, ARP, switches | Link | ARP spoofing |
| 1 | Physical | Bits on wire/air | Cables, Wi-Fi | Link | Wiretapping |

## Common ports

| Port | Protocol | Notes |
|---|---|---|
| 20/21 | FTP | Cleartext credentials |
| 22 | SSH / SFTP | Encrypted |
| 23 | Telnet | Cleartext, avoid |
| 25 | SMTP | Mail sending |
| 53 | DNS | UDP (queries), TCP (large/zone transfer) |
| 67/68 | DHCP | UDP |
| 80 | HTTP | Cleartext |
| 110 / 143 | POP3 / IMAP | Mail retrieval |
| 123 | NTP | Time sync (UDP) |
| 443 | HTTPS | HTTP over TLS |
| 445 | SMB | Windows file sharing |
| 3306 | MySQL | |
| 3389 | RDP | Remote desktop |
| 5432 | PostgreSQL | |
| 27017 | MongoDB | |

## TCP vs UDP

| | TCP | UDP |
|---|---|---|
| Connection | 3-way handshake: SYN → SYN-ACK → ACK | None |
| Reliability | Retransmits, ordered | Best effort |
| Used by | HTTP, SSH, FTP | DNS, DHCP, NTP, streaming |

## Subnetting

Hosts = 2^(32 − CIDR) − 2 · Block size = 256 − mask octet

| CIDR | Mask | Block | Usable hosts |
|---|---|---|---|
| /24 | 255.255.255.0 | 256 | 254 |
| /25 | 255.255.255.128 | 128 | 126 |
| /26 | 255.255.255.192 | 64 | 62 |
| /27 | 255.255.255.224 | 32 | 30 |
| /28 | 255.255.255.240 | 16 | 14 |
| /29 | 255.255.255.248 | 8 | 6 |
| /30 | 255.255.255.252 | 4 | 2 |

Private ranges: `10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16` · Loopback `127.0.0.0/8` · APIPA `169.254.0.0/16`

Method: find the block size → count up in blocks → the block containing the IP gives network (first) and broadcast (last).

## HTTP

Methods: GET, POST, PUT, PATCH, DELETE  
Status codes: 200 OK · 301/302 redirect · 400 bad request · 401 unauthorised · 403 forbidden · 404 not found · 405 method not allowed · 500 server error · 502 bad gateway

## Commands

```bash
ip a / ip -br a          # interfaces and IPs
ip route                 # gateway
sudo ss -tulnp           # listening ports + process
dig example.com +short   # DNS A record
dig MX gmail.com +short  # mail servers
dig +trace example.com   # full DNS path
curl -I https://site     # HTTP headers
curl -v https://site     # full request + TLS handshake
openssl s_client -connect site:443 -servername site </dev/null | openssl x509 -noout -subject -issuer -dates
sudo tcpdump -i eth0 -nn -w out.pcap host 1.2.3.4
nc -zv -w 3 HOST 22 80   # test ports
```

## Wireshark display filters

| Filter | Shows |
|---|---|
| `ip.addr == 10.0.0.5` | One host |
| `tcp.port == 21` | One port |
| `tcp.flags.syn == 1` | Handshakes |
| `ftp` / `http` / `dns` | One protocol |
| `ftp.request.command == "PASS"` | FTP passwords |
| `http.request.method == "POST"` | Form submissions |
| `http.request` | All HTTP requests |
| `tls.handshake.type == 1` | TLS Client Hello (see SNI) |
| `dhcp` | Hostnames / MACs |
| `kerberos.CNameString` | Windows usernames |

Right-click → Follow → TCP Stream to read a whole conversation.

## Firewall (ufw)

```bash
sudo ufw default deny incoming
sudo ufw default allow outgoing
sudo ufw allow OpenSSH            # always before enable
sudo ufw allow 80/tcp
sudo ufw allow from 192.168.96.128 to any port 21 proto tcp
sudo ufw enable
sudo ufw status verbose / numbered
sudo ufw delete <num>
```

## Nginx reverse proxy / load balancer

```nginx
upstream backend_pool {
    server 127.0.0.1:5001;
    server 127.0.0.1:5002;
}
server {
    listen 80 default_server;
    location / {
        proxy_pass http://backend_pool;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

`sudo nginx -t && sudo systemctl reload nginx`
