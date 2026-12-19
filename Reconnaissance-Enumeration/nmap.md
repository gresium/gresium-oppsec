# Nmap

The core network scanner — host discovery, port scanning, service/version
detection, OS detection and the scripting engine (NSE).

**Scan only hosts you own or are authorised to test.**

---

## Target specification

```bash
nmap 192.168.1.10                    # single host
nmap 192.168.1.10 192.168.1.20       # multiple hosts
nmap 192.168.1.0/24                  # a subnet
nmap 192.168.1.1-50                  # a range
nmap -iL targets.txt                 # read targets from a file
nmap 192.168.1.0/24 --exclude 192.168.1.1   # skip a host
```

## Host discovery

```bash
nmap -sn 192.168.1.0/24              # ping sweep, no port scan
nmap -Pn 192.168.1.10                # skip discovery, assume up (host blocks ping)
nmap -PR 192.168.1.0/24              # ARP discovery (fast on a LAN)
nmap -PS22,80,443 192.168.1.10       # TCP SYN ping to specific ports
nmap -n 192.168.1.10                 # never do DNS resolution (faster)
```

## Ports

```bash
nmap -p 80,443 192.168.1.10          # specific ports
nmap -p 1-1000 192.168.1.10          # a range
nmap -p- 192.168.1.10                # all 65535 TCP ports
nmap -F 192.168.1.10                 # fast (top 100 ports)
nmap --top-ports 20 192.168.1.10     # the 20 most common
nmap -p U:53,T:80 192.168.1.10       # mix UDP and TCP ports
```

## Scan types

```bash
nmap -sS 192.168.1.10                # SYN / half-open (default as root, fast)
nmap -sT 192.168.1.10                # full TCP connect (no root needed)
nmap -sU 192.168.1.10                # UDP scan (slow — pair with -p)
nmap -sV 192.168.1.10                # service + version detection
nmap -sV --version-intensity 9 192.168.1.10   # most aggressive version probing
nmap -O 192.168.1.10                 # OS detection (needs root)
nmap -A 192.168.1.10                 # aggressive: -sV, -O, default scripts, traceroute
```

## Timing & performance

```bash
nmap -T4 192.168.1.10                # T0 (stealthy) … T5 (fastest)
nmap --min-rate 1000 192.168.1.10    # at least 1000 packets/sec
nmap --max-retries 1 192.168.1.10    # fewer retransmits = faster
nmap -p- --min-rate 2000 -T4 192.168.1.10   # common "all ports fast" combo
```

## NSE — the scripting engine

```bash
nmap -sC 192.168.1.10                         # default script set (= --script=default)
nmap --script vuln 192.168.1.10               # known-vuln checks
nmap --script vulners -sV 192.168.1.10        # CVE lookup by version
nmap --script "http-*" -p80 192.168.1.10      # all HTTP scripts
nmap --script "smb-vuln-*" -p445 192.168.1.10 # SMB vulns (incl. ms17-010)

# useful per-service scripts
nmap --script ftp-anon -p21 192.168.1.10
nmap --script http-enum,http-title -p80 192.168.1.10
nmap --script ssl-enum-ciphers -p443 192.168.1.10
nmap --script dns-zone-transfer -p53 192.168.1.10

nmap --script-help vulners                    # read what a script does
sudo nmap --script-updatedb                   # refresh the script DB
ls /usr/share/nmap/scripts | grep vuln        # what's installed
```

## Output

```bash
nmap -oN scan.txt 192.168.1.10       # normal (human-readable)
nmap -oX scan.xml 192.168.1.10       # XML
nmap -oG scan.grep 192.168.1.10      # greppable
nmap -oA scan 192.168.1.10           # all three (scan.nmap/.xml/.gnmap)
nmap --resume scan.txt               # resume an interrupted scan
```

## Verbosity & debugging

```bash
nmap -v 192.168.1.10                 # verbose (-vv for more)
nmap --reason 192.168.1.10           # why a port is in a given state
nmap --packet-trace 192.168.1.10     # show every packet sent/received
nmap --open 192.168.1.10             # only show open ports
```

## Firewall / IDS evasion (basics)

```bash
nmap -f 192.168.1.10                 # fragment packets
nmap -D RND:5 192.168.1.10           # 5 random decoy source IPs
nmap --source-port 53 192.168.1.10   # scan from port 53 (sometimes trusted)
nmap --data-length 50 192.168.1.10   # pad packets
nmap -sS -Pn -f -T2 192.168.1.10     # quieter combo
```

## Handy one-liners

```bash
# All ports fast, then deep scan what's open
nmap -p- --min-rate 2000 -T4 192.168.1.10 -oN all.txt
ports=$(grep -oP '^\d+(?=/tcp)' all.txt | paste -sd,)
nmap -sV -sC -p$ports 192.168.1.10 -oN deep.txt

# Version + vuln scripts, saved
nmap -sV --script vuln 192.168.1.10 -oN vuln.txt

# Lab targets
nmap -p- 192.168.1.103 -oN windows_ports.txt
nmap -sV --script vulners 192.168.1.130 -oN metasploitable_cve.txt
```

## Advanced scan techniques

```bash
nmap -sA 192.168.1.10                # ACK scan — map firewall rules (filtered vs not)
nmap -sW 192.168.1.10                # Window scan
nmap -sN 192.168.1.10                # Null scan (no flags)
nmap -sF 192.168.1.10                # FIN scan
nmap -sX 192.168.1.10                # Xmas scan (FIN+PSH+URG)
nmap -sI zombie:port 192.168.1.10    # Idle/zombie scan (very stealthy, spoofed source)
nmap -b user:pass@ftp.host 192.168.1.10   # FTP bounce scan
nmap -sY 192.168.1.10                # SCTP INIT scan
```

## Script arguments & tuning

```bash
nmap --script http-enum --script-args http-enum.basepath=/app/ 192.168.1.10
nmap -p445 --script smb-brute --script-args userdb=users.txt,passdb=pass.txt 192.168.1.10
nmap --scan-delay 1s 192.168.1.10    # slow down (evade rate limits/IDS)
nmap --host-timeout 5m 192.168.1.10  # give up on a host after 5 min
nmap --max-rtt-timeout 200ms --max-retries 1 192.168.1.10   # speed tuning
nmap -e eth0 -S 10.0.0.9 192.168.1.10   # spoof source IP (needs matching routing)
nmap --traceroute 192.168.1.10
```

## Scanning through a proxy / pivot

```bash
proxychains nmap -sT -Pn -n 192.168.1.10   # TCP connect scan via proxychains (SOCKS)
nmap --proxies socks4://127.0.0.1:1080 -sT 192.168.1.10
```

## Comparing scans

```bash
ndiff scan1.xml scan2.xml            # diff two XML scans (what changed)
```

---

# Advanced

## Idle (zombie) scan — fully blind source spoofing

```bash
# 1) find a host with predictable/incremental IP ID (a good "zombie")
nmap -O -v 192.168.1.50                       # look for "IP ID Sequence: Incremental"
nmap --script ipidseq 192.168.1.0/24
# 2) scan the target so it only ever sees packets from the zombie, never you
nmap -Pn -sI 192.168.1.50:80 192.168.1.10
```

## NSE scripting & categories

```bash
locate "*.nse" | wc -l                        # installed scripts
nmap --script-help "default or safe"          # what runs under a category
nmap --script "discovery and not intrusive" 192.168.1.10
nmap --script http-form-brute --script-args \
  'http-form-brute.path=/login,userdb=u.txt,passdb=p.txt' -p80 192.168.1.10
# write a trivial NSE check
cat > /tmp/hello.nse <<'EOF'
portrule = function(host,port) return port.number==80 end
action = function(host,port) return "80 is open on "..host.ip end
EOF
nmap --script /tmp/hello.nse -p80 192.168.1.10
```

## Evasion tuning (defeat rate limits / IDS)

```bash
nmap -sS -f --mtu 24 -D RND:10 --data-length 32 -g 53 --scan-delay 300ms -T2 192.168.1.10
#   -f/--mtu fragment  -D decoys  --data-length pad  -g source port 53  --scan-delay jitter
nmap --badsum 192.168.1.10                    # bad checksums: only a real stack replies -> spot IDS
nmap --spoof-mac Cisco 192.168.1.10           # spoof OUI on a LAN
```

## Scanning through a pivot

```bash
proxychains -q nmap -sT -Pn -n --top-ports 50 10.10.10.5    # via a SOCKS pivot
# (set a reasonable --max-retries 1 --host-timeout; connect scans only through proxychains)
```

## Parsing output at scale

```bash
nmap -p- -sV -oX scan.xml 192.168.1.0/24
# XML -> hosts with a given open port
xmlstarlet sel -t -m "//port[state/@state='open']" -v "../../address/@addr" -o ":" -v "@portid" -n scan.xml
nmaptocsv -i scan.xml                          # or feed .gnmap into awk/grep
searchsploit --nmap scan.xml                   # auto-suggest exploits from versions
```

## Related scanners

```bash
masscan -p1-65535 192.168.1.0/24 --rate=1000   # very fast, then confirm with nmap -sV
rustscan -a 192.168.1.10 -- -sV -sC            # fast port find, pipes into nmap
naabu -host 192.168.1.10 -top-ports 1000       # ProjectDiscovery fast scanner
unicornscan 192.168.1.10                        # asynchronous scanner
```

---

<div align="center">

**Author / Gresa Hisa**

</div>
