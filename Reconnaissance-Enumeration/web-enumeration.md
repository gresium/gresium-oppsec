# Web Enumeration

Discovering content, parameters, technologies and vulnerabilities on a web
server — directories, files, virtual hosts, and the software behind the site.

**Test only web apps you own or are authorised to test** (your own box, DVWA,
PortSwigger / HTB labs).

---

## Fingerprinting

```bash
whatweb http://example.com           # server, CMS, frameworks, versions
whatweb -v http://example.com        # verbose
curl -I http://example.com           # response headers
wafw00f http://example.com           # detect a WAF (and which one)
nikto -h http://example.com          # web server vuln scan
nikto -h https://example.com -ssl
```

## Crawling & endpoint discovery

```bash
katana -u http://example.com         # modern crawler
hakrawler -u http://example.com      # fast crawler, pipe-friendly
gospider -s http://example.com       # another crawler
echo example.com | gau               # URLs from Wayback/CommonCrawl/etc.
echo example.com | waybackurls       # archived URLs
```

## Directory & file brute forcing

```bash
# ffuf — flexible fuzzer (FUZZ marks the injection point)
ffuf -u http://example.com/FUZZ -w /usr/share/wordlists/dirb/common.txt
ffuf -u http://example.com/FUZZ -w list.txt -e .php,.html,.txt   # add extensions
ffuf -u http://example.com/FUZZ -w list.txt -mc 200,301,302      # match status codes
ffuf -u http://example.com/FUZZ -w list.txt -fc 404              # filter out 404s
ffuf -u http://example.com/FUZZ -w list.txt -fs 0 -recursion     # recurse

# feroxbuster — fast + recursive by default
feroxbuster -u http://example.com -w /usr/share/wordlists/dirb/common.txt
feroxbuster -u http://example.com -x php,txt -d 2                # extensions, depth 2

# gobuster
gobuster dir -u http://example.com -w /usr/share/wordlists/dirb/common.txt -x php,html

# classics
dirb http://example.com /usr/share/wordlists/dirb/common.txt
dirsearch -u http://example.com -e php,html,js
```

## Virtual host & subdomain fuzzing

```bash
ffuf -u http://example.com -H "Host: FUZZ.example.com" -w subdomains.txt -fs 0
gobuster vhost -u http://example.com -w subdomains.txt --append-domain
gobuster dns -d example.com -w /usr/share/seclists/Discovery/DNS/subdomains-top1million-5000.txt
```

## Parameter discovery

```bash
arjun -u "http://example.com/page"           # brute-force hidden GET/POST params
paramspider -d example.com                    # params from archived URLs
ffuf -u "http://example.com/page?FUZZ=1" -w params.txt -fs 0   # fuzz param names
```

## Vulnerability scanning

```bash
nuclei -u http://example.com                      # template-based vuln scanner
nuclei -l live-hosts.txt -severity high,critical  # scan many hosts, high sev only
nuclei -u http://example.com -t cves/             # only CVE templates
httpx -l subs.txt -title -tech-detect -status-code -o live.txt   # triage first
```

## Login / auth brute forcing

```bash
# HTTP POST form with hydra (the failure string marks a wrong login)
hydra -L users.txt -P /usr/share/wordlists/rockyou.txt example.com \
  http-post-form "/login:user=^USER^&pass=^PASS^:Invalid credentials"

# HTTP Basic auth
hydra -L users.txt -P rockyou.txt example.com http-get /admin

# ffuf for login fuzzing
ffuf -u http://example.com/login -X POST -d "user=admin&pass=FUZZ" \
  -H "Content-Type: application/x-www-form-urlencoded" -w rockyou.txt -fc 200
```

## CMS-specific

```bash
# WordPress
wpscan --url http://example.com --enumerate u,vp,vt    # users, vuln plugins/themes
wpscan --url http://example.com -U admin -P rockyou.txt # password attack
# Joomla / Drupal
joomscan -u http://example.com
droopescan scan drupal -u http://example.com
# general
cmseek -u http://example.com                            # detect + enumerate a CMS
```

## Specific vulnerability classes

```bash
# SQL injection -> see the dedicated SQL Injection file (sqlmap + manual)
# Command injection
commix -u "http://example.com/ping?ip=127.0.0.1"
# CORS misconfig
python3 corsy.py -u http://example.com
# CRLF injection
crlfuzz -u http://example.com
# Open redirect / SSRF params: fuzz with ffuf + interactsh for callbacks
interactsh-client                                    # get an OOB callback domain
# 403 / 401 bypass
byp4xx http://example.com/admin
# HTTP request smuggling
smuggler -u https://example.com
# Subdomain takeover
subjack -w subs.txt -ssl -v ; nuclei -l subs.txt -t takeovers/
# JWT
jwt_tool eyJhbGci... -T                               # tamper/analyse a token
# GraphQL
graphw00f -t http://example.com/graphql               # fingerprint
clairvoyance http://example.com/graphql -o schema.json  # recover schema
# API endpoint brute force
kr -A apiroutes-large http://example.com              # kiterunner
```

## TLS / SSL

```bash
testssl.sh https://example.com       # protocols, ciphers, vulns
sslscan example.com:443
nmap --script ssl-enum-ciphers -p443 example.com
```

## Screenshotting many hosts

```bash
gowitness scan file -f urls.txt      # screenshots for quick visual triage
aquatone -ports xlarge -out ./aq < urls.txt
eyewitness --web -f urls.txt -d ./ew
```

---

# Advanced

## Full recon-to-vuln pipeline (one chain)

```bash
subfinder -d example.com -all -silent \
 | dnsx -silent -a -resp-only \
 | naabu -silent -top-ports 1000 \
 | httpx -silent -title -tech-detect -status-code -o live.txt
cat live.txt | awk '{print $1}' | nuclei -severity medium,high,critical -o findings.txt
# content + params in parallel
cat live.txt | awk '{print $1}' | while read u; do
  feroxbuster -u "$u" -w seclist-raft-med.txt -q -o "ferox_$(echo $u|md5sum|cut -c1-8).txt" &
done; wait
```

## Authenticated / session-aware fuzzing

```bash
ffuf -u https://example.com/FUZZ -w list.txt -H "Cookie: session=..." -b "session=..."
ffuf -u https://example.com/api/FUZZ -w api.txt -H "Authorization: Bearer <jwt>"
# keep a session alive in Burp with a session-handling rule / macro, then Intruder
# detect auth boundary: diff authenticated vs anonymous responses for the same path
```

## Rate-limit & WAF-aware fuzzing

```bash
ffuf ... -p 0.1-0.5 -rate 20            # random delay, cap requests/sec
ffuf ... -H "X-Forwarded-For: 127.0.0.1"  # per-request spoof to dodge IP limits
ffuf ... -replay-proxy http://127.0.0.1:8080   # send only matches to Burp
```

## 403 / 401 bypass techniques

```text
/admin -> /admin/  /admin/.  /%2e/admin  /admin..;/  /ADMIN  /admin%20  /admin?x=
Headers: X-Original-URL: /admin | X-Rewrite-URL: /admin | X-Forwarded-For
         X-Custom-IP-Authorization: 127.0.0.1 | Referer: /admin
Verbs:   GET->POST, HEAD, TRACE, or an unknown method
Tools:   byp4xx, 4-ZERO-3, nuclei -t http/misconfiguration/
```

## HTTP request smuggling

```text
CL.TE / TE.CL / TE.TE desync between front-end and back-end.
smuggler -u https://example.com         # detect the desync class
# then hand-craft in Burp Repeater (disable auto Content-Length/update), e.g. CL.TE:
#   Content-Length: 6
#   Transfer-Encoding: chunked
#   0\r\n\r\n G   -> 'G' prefixes the next victim request
```

## Race conditions

```bash
# single-packet attack / parallel requests for TOCTOU (coupon reuse, balance, limits)
# Turbo Intruder (Burp) or:
seq 30 | xargs -P30 -I_ curl -s -X POST https://example.com/redeem -d 'code=ONCE' &
```

## Parameter mining at scale

```bash
arjun -u "https://example.com/api" -m GET,POST -oT params.txt
x8 -u "https://example.com/" -w params-wordlist.txt      # finds hidden params by reflection/size
cat urls.txt | unfurl keys | sort -u                      # harvest known param names
```

## Custom nuclei templates

```yaml
# minimal template: detect a specific exposed path + string
id: exposed-actuator
info: {name: Spring Actuator env, severity: medium}
http:
  - method: GET
    path: ["{{BaseURL}}/actuator/env"]
    matchers:
      - type: word
        words: ["systemProperties"]
```
```bash
nuclei -u https://example.com -t ./exposed-actuator.yaml
```

## GraphQL & APIs

```bash
graphw00f -t https://example.com/graphql          # fingerprint engine
clairvoyance https://example.com/graphql -o schema.json   # introspection off? recover it
# introspection query (if enabled):
curl -s https://example.com/graphql -H 'Content-Type: application/json' \
  -d '{"query":"{__schema{types{name fields{name}}}}"}'
kr scan live.txt -w routes-large.kite             # kiterunner API route brute
```

## Wordlists on Kali

| Path | Use |
|---|---|
| `/usr/share/wordlists/dirb/common.txt` | quick directory brute force |
| `/usr/share/wordlists/dirbuster/directory-list-2.3-medium.txt` | thorough directories |
| `/usr/share/wordlists/rockyou.txt` | passwords (`gunzip` it first) |
| `/usr/share/seclists/` | huge collection — `sudo apt install seclists` |

---

<div align="center">

**Author | Gresa Hisa**

</div>
