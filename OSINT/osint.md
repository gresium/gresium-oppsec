# OSINT (Open-Source Intelligence)

Collecting public information: domains, subdomains, hosts, emails, people,
breaches, metadata, exposed services. For search-operator dorking, see the
Google Dorking file.

**Legal & ethical use.** Passive collection is fine; accessing exposed data or
contacting people you find without a lawful reason can be illegal. Use on your own
assets, authorised engagements, or passive research only.

---

## Domains & subdomains

```bash
subfinder -d example.com -all -recursive       # passive, many sources
amass enum -passive -d example.com             # passive attack-surface map
amass enum -active -brute -d example.com -w names.txt
amass intel -d example.com                      # related domains/ASNs/orgs
assetfinder --subs-only example.com
findomain -t example.com
sublist3r -d example.com
github-subdomains -d example.com -t <token>     # subs from GitHub code
puredns bruteforce names.txt example.com -r resolvers.txt
shuffledns -d example.com -w names.txt -r resolvers.txt
dnsgen names.txt | dnsx -silent                 # permute + resolve
dnsx -l subs.txt -resp -a -cname                # mass resolve, show records
bbot -t example.com -f subdomain-enum           # recursive OSINT engine
```
- **[crt.sh](https://crt.sh)** (`%.example.com`), **[dnsdumpster.com](https://dnsdumpster.com)**, **[Netlas](https://netlas.io)**.

## WHOIS, DNS & infrastructure

```bash
whois example.com                               # registrant, dates, registrar
dig example.com any +noall +answer
dnsrecon -d example.com -t std
asnmap -d example.com                           # ASN / IP ranges owned by the org
```
- **[ViewDNS.info](https://viewdns.info)** (reverse whois / IP history), **[SecurityTrails](https://securitytrails.com)** (historical DNS).

## Live hosts, ports & web probing

```bash
naabu -host example.com -top-ports 1000         # fast port scan
httpx -l subs.txt -title -tech-detect -status-code -ip -cdn -o live.txt
gowitness scan file -f urls.txt                 # screenshots of many hosts
```
- **Tech stack**: [BuiltWith](https://builtwith.com), [Wappalyzer](https://www.wappalyzer.com).

## URL gathering & filtering

```bash
echo example.com | waybackurls
echo example.com | gau --subs
waymore -i example.com -mode U
cat urls.txt | uro                               # dedupe/clean
cat urls.txt | gf xss | qsreplace '"><svg>'      # grep patterns, swap values
cat a.txt b.txt | anew all.txt                   # keep only new lines
cat urls.txt | unfurl -u domains                 # extract URL parts
```

## JS & secrets in code

```bash
cat urls.txt | subjs                             # find JS files
python3 LinkFinder.py -i https://example.com/app.js -o cli   # endpoints in JS
python3 SecretFinder.py -i https://example.com/app.js -o cli # keys/secrets
trufflehog git https://github.com/org/repo       # secrets in git history
gitleaks detect -s ./repo
```

## Emails, usernames & people

```bash
theHarvester -d example.com -b all -l 500        # emails, subs, hosts
mosint user@example.com                           # email OSINT aggregator
holehe user@example.com                           # sites an email is registered on
h8mail -t user@example.com                        # breach search
sherlock username                                 # username across 400+ sites
maigret username                                  # richer username reports
socialscan user@example.com username              # availability/registration
blackbird -u username
```
- **[hunter.io](https://hunter.io)** (emails + naming pattern), **[WhatsMyName](https://whatsmyname.app)**, **GHunt** (Google account OSINT).

## Breach & leak data

```bash
h8mail -t user@example.com -c config.ini          # with API keys for more sources
```
- **[Have I Been Pwned](https://haveibeenpwned.com)**, **[DeHashed](https://dehashed.com)**, **[IntelligenceX](https://intelx.io)**, **[Snusbase](https://snusbase.com)**.

## Social media & accounts

```bash
instaloader profile <user>                        # scrape public Instagram
toutatis -u <user> -s <sessionid>                 # Instagram email/phone (auth)
```
- **social-analyzer**, **Osintgram**, **Sherlock/Maigret** (above) for cross-platform username hunting.

## Internet-wide device search

```bash
shodan host 1.1.1.1
shodan search 'org:"Example Inc" port:443'
censys search 'example.com'
```
- **Shodan**, **Censys**, **ZoomEye**, **FOFA**, **Netlas**, **Onyphe**, **GreyNoise** (is an IP a known scanner?).

## Cloud buckets

```bash
cloud_enum -k example                             # AWS/Azure/GCP buckets
S3Scanner scan --bucket example-backups
```

## Metadata & documents

```bash
exiftool file.pdf ; exiftool -r -ext jpg ./imgs/ # author, software, GPS, timestamps
exiftool -all= file.jpg                            # strip metadata (defense)
metagoofil -d example.com -t pdf,docx,xlsx -o loot # harvest + extract doc metadata
```

## Phone numbers, geolocation & images

```bash
phoneinfoga scan -n "+41791234567"
ignorant <countrycode> <number>                    # registration checks
```
- Reverse image: Google Images, [Yandex](https://yandex.com/images), [TinEye](https://tineye.com).
- GPS from photo EXIF (`exiftool -gpslatitude -gpslongitude file.jpg`), **GeoSpy**, **Creepy**.

## Frameworks / all-in-one

```bash
recon-ng                         # modular framework (module marketplace)
spiderfoot -l 127.0.0.1:5001     # web UI, 200+ modules
bbot -t example.com -f subdomain-enum email-enum cloud-enum
```
- **[Maltego](https://www.maltego.com)** (link analysis), **[OSINT Framework](https://osintframework.com)** (tool directory), **[IntelTechniques](https://inteltechniques.com/tools/)**.

---

# Advanced

## Pivoting (turn one datapoint into the whole footprint)

```bash
# favicon hash -> find every host serving the same app (Shodan)
curl -s https://example.com/favicon.ico | python3 -c "import mmh3,sys,base64;print(mmh3.hash(base64.encodebytes(sys.stdin.buffer.read())))"
#   shodan search 'http.favicon.hash:-1234567890'
# JARM (TLS fingerprint) -> cluster related servers / C2
jarm example.com
# crt.sh JSON -> subdomains + sibling domains on the same cert
curl -s 'https://crt.sh/?q=%25.example.com&output=json' | jq -r '.[].name_value' | sort -u
# ASN -> all IP ranges the org owns -> reverse-DNS them
asnmap -d example.com | httpx -silent
# tracking IDs (Google Analytics UA-/G-, AdSense) shared across a company's sites
#   -> search builtwith / publicwww / dnslytics for the same ID
# reverse WHOIS (registrant email/org) -> other domains they registered (whoisxmlapi/viewdns)
```

## Passive-only recon (zero packets to the target)

```bash
amass enum -passive -d example.com        # only third-party data sources
subfinder -d example.com -all             # no direct resolution if -nW
# certificate transparency, Wayback, Common Crawl, Rapid7 FDNS, search engines
# use when you must stay off the target's logs entirely
```

## Correlation & scale

```bash
# chain + dedupe into one asset DB
subfinder -d example.com -all -silent | anew subs.txt
cat subs.txt | dnsx -silent -a -resp | anew resolved.txt
cat subs.txt | httpx -silent -json | jq -r '[.url,.status_code,.tech] | @tsv' | anew web.tsv
```

## OPSEC for OSINT

- Use **sock-puppet** accounts and a VPN/Tor for anything that touches a target's
  site, social media, or a service that logs you in.
- Passive sources (CT logs, Wayback, Shodan cache) never touch the target; prefer them.
- Don't log into exposed panels or trip auth — that crosses from OSINT into intrusion.
- Rate-limit API keys and rotate them; many OSINT sites fingerprint scrapers.

## Defending against OSINT (blue team)

- Audit your exposure regularly (Shodan, crt.sh, GitHub, HIBP for staff emails).
- Keep secrets out of git (gitleaks in CI); rotate anything leaked.
- Strip metadata from public files (`exiftool -all=`).
- Lock down cloud buckets; disable open directory listing.
- Minimise what staff publish (profiles, out-of-office, job posts that leak the tech stack).

---

<div align="center">

**Author / Gresa Hisa**

</div>
