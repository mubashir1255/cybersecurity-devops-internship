# Week 2 – Malicious PCAP Analysis Report

**Analyst:** Mubashir Fayyaz  
**Mentor:** M Moin Ashfaq — Digital Portal Official  
**Sample:** `2026-11-10-traffic-analysis-exercise.pcap` (malware-traffic-analysis.net)  
**Tools:** Wireshark 4.6, tshark (Kali Linux VM)  
**Times:** all times are from the capture, 2026-11-10, EST (UTC−05:00)

---

## 1. Executive summary

A Windows workstation in the `theluckyturkey.com` domain was infected on 2026-11-10 at about 13:22 EST.
The user visited `vericheckusgo[.]com`, and the host then downloaded a ~6 MB file named `5555.mp4` directly from a bare IP address.
Within seconds, the host began sending an HTTP request to `http://93.152.209[.]36/fakeurl.htm` **every 60 seconds** for about two hours.
That regular, automated pattern is command-and-control (C2) beaconing, which means the host was under remote control.
The C2 traffic was **confirmed as NetSupport Manager RAT**: all 125 beacon requests are `POST` requests with the User-Agent `NetSupport Manager/1.3` (section 6).

**Severity:** High. Isolate the host and reset the user's credentials.

---

## 2. Victim details

| Field | Value | How it was found |
|---|---|---|
| IP address | 10.11.10.147 | Top talker in Statistics → Conversations |
| MAC address | 00:12:f0:e5:17:43 | DHCP request |
| Hostname | DESKTOP-5OMVI3L | DHCP option 12 (hostname) |
| User account | edward.winslow | Kerberos `CNameString` |
| AD domain | theluckyturkey.com | DNS / LDAP queries |
| Domain controller | 10.11.10.10 (LUCKYTURKEY-DC) | DNS and LDAP traffic |

---

## 3. Timeline (EST)

| Time | Event |
|---|---|
| 13:19:55 | Normal Windows connectivity check (`www.msftconnecttest.com`) |
| ~13:20–13:21 | Browsing; DNS lookups for unusual domains (`manageradsforsites[.]com`, `wuntred[.]com`, `crownherliving[.]com`) |
| 13:21:49 | HTTP GET `http://vericheckusgo[.]com/` (96.62.224[.]200) — suspicious "verification"-style domain |
| 13:21:59 | HTTP GET `http://96.62.224[.]200/5555.mp4` — ~6.3 MB downloaded from a bare IP. Likely a payload disguised as a video |
| 13:22:07 | **First C2 beacon:** `http://93.152.209[.]36/fakeurl.htm` |
| 13:22 → ~15:24 | Beacon repeats every ~60 seconds (128 packets each way over ~7,337 s) |
| 13:30 | Windows Update / Defender update traffic (normal, not malicious) |

---

## 4. Indicators of compromise (IOCs)

Defanged, so they cannot be clicked by accident.

| Type | Indicator | Role |
|---|---|---|
| Domain | vericheckusgo[.]com | Lure / delivery page |
| IP | 96.62.224[.]200 | Hosted the lure page and the payload |
| URL | hxxp://96.62.224[.]200/5555.mp4 | Payload download (~6.3 MB) |
| IP | 93.152.209[.]36 | **C2 server** |
| URL | hxxp://93.152.209[.]36/fakeurl.htm | C2 beacon URL (every 60 s) |
| User-Agent | NetSupport Manager/1.3 | C2 client (NetSupport RAT) |
| Domain (review) | crownherliving[.]com — 66.223.49[.]89 | HTTPS shortly before infection; possible compromised site in the chain |
| Domain (review) | manageradsforsites[.]com, wuntred[.]com | Unusual lookups around infection time; possible redirect chain |

---

## 5. Evidence

Screenshots in [`screenshots/`](screenshots/):

1. [`12a-tshark-ip-conversations.png`](screenshots/12a-tshark-ip-conversations.png) — `tshark -qz conv,ip`; 10.11.10.147 is the victim
2. [`12b-tshark-dhcp-nbns-hosts.png`](screenshots/12b-tshark-dhcp-nbns-hosts.png) — DHCP/NBNS: hostname DESKTOP-5OMVI3L, domain THELUCKYTURKEY
3. [`13a-beacon-93-152-209-36.png`](screenshots/13a-beacon-93-152-209-36.png) — filter `ip.addr == 93.152.209.36 && http.request`, showing the 60-second interval
4. [`13b-payload-96-62-224-200.png`](screenshots/13b-payload-96-62-224-200.png) — filter `ip.addr == 96.62.224.200 && http.request`, GET `/5555.mp4`
5. [`13c-netsupport-confirmed.png`](screenshots/13c-netsupport-confirmed.png) — beacon request with User-Agent `NetSupport Manager/1.3`

Commands used:

```bash
F=2026-11-10-traffic-analysis-exercise.pcap
tshark -r $F -qz conv,ip
tshark -r $F -Y dhcp -T fields -e eth.src -e ip.src -e dhcp.option.hostname | sort -u
tshark -r $F -Y kerberos.CNameString -T fields -e kerberos.CNameString | sort -u
tshark -r $F -Y "dns.flags.response == 0" -T fields -e dns.qry.name | sort | uniq -c | sort -rn
tshark -r $F -Y http.request -T fields -e frame.time -e ip.dst -e http.host -e http.request.uri
tshark -r $F -Y "tls.handshake.type == 1" -T fields -e ip.dst -e tls.handshake.extensions_server_name | sort | uniq -c | sort -rn
```

---

## 6. Why the 93.152.209.36 traffic is C2 and not normal browsing

- **Regular timing:** one request every ~60 seconds for ~2 hours. A human does not browse like that; malware does.
- **Bare IP, no domain:** legitimate services almost always use a hostname.
- **Absolute URL in the request line** (`GET/POST http://IP/fakeurl.htm`): the format proxy-aware RAT tools use.
- **Starts 8 seconds after the payload download:** the payload ran and called home.

Confirmation command and result:

```bash
tshark -r $F -Y 'ip.addr==93.152.209.36 && http.request' -T fields -e http.request.method -e http.user_agent | sort | uniq -c
```

```text
    125 POST	NetSupport Manager/1.3
```

All 125 requests to the C2 server are `POST /fakeurl.htm` with the User-Agent `NetSupport Manager/1.3`. NetSupport Manager is a legitimate remote-administration tool that attackers abuse as a Remote Access Trojan (RAT), giving them full remote control of the victim's desktop.

---

## 7. Normal traffic (filtered out as noise)

Microsoft telemetry (`*.events.data.microsoft.com`, `settings-win.data.microsoft.com`), Office (`ecs.office.com`), Edge, Bing, Google, Windows Update and Defender updates (`*.windowsupdate.com`), and Active Directory traffic to the DC (LDAP, Kerberos, `wpad.theluckyturkey.com`).

---

## 8. Recommendations

1. **Isolate** DESKTOP-5OMVI3L (10.11.10.147) from the network.
2. **Block** all IOCs in section 4 at the firewall, proxy and DNS.
3. **Reset** the password for `edward.winslow` and review its recent logins.
4. **Reimage** the host. A RAT gives full remote control, so cleaning is not trustworthy.
5. **Hunt:** search firewall/proxy logs for any other host contacting 93.152.209.36 or 96.62.224.200.
6. **Awareness:** train users not to follow "verify you are human" pages that ask them to run or download anything.

---

## 9. What I learned

- Find the victim first (Conversations → DHCP → Kerberos), then look for traffic that does not fit.
- Separate normal Windows/Microsoft noise from suspicious traffic before drawing conclusions.
- Beaconing at a fixed interval to a bare IP is one of the clearest network signs of an infection.
- Defang IOCs in every report.
