# Google Dorking

Using search-engine operators to find exposed files, panels, devices and data.

**Legal & ethical use.** Finding something exposed is not permission to access it.
Logging into exposed panels or downloading exposed data without authorisation can
be illegal. Dork your own assets, authorised targets, or for passive research.

---

## Operators

| Operator | What it does | Example |
|---|---|---|
| `site:` | limit to a domain | `site:example.com` |
| `-site:` | exclude a domain | `site:example.com -site:www.example.com` |
| `filetype:` / `ext:` | a file type | `filetype:pdf` |
| `intitle:` | word in the title | `intitle:"index of"` |
| `allintitle:` | all words in the title | `allintitle:admin login` |
| `inurl:` | word in the URL | `inurl:admin` |
| `allinurl:` | all words in the URL | `allinurl:auth login` |
| `intext:` | word in the body | `intext:"confidential"` |
| `allintext:` | all words in the body | `allintext:username password` |
| `cache:` | cached copy | `cache:example.com` |
| `related:` | similar sites | `related:example.com` |
| `inanchor:` | text in inbound links | `inanchor:login` |
| `AROUND(n)` | two terms within n words | `user AROUND(3) password` |
| `"..."` | exact phrase | `"internal use only"` |
| `OR` / `|` | either term | `admin | login` |
| `*` | wildcard | `"login * admin"` |
| `..` | number range | `"budget 2020..2024"` |

## Open directories & index pages

```text
intitle:"index of" "backup"
intitle:"index of" "*.sql"
intitle:"index of" ".git"
intitle:"index of" "parent directory"
intitle:"index of" "wp-content"
```

## Logins & admin panels

```text
inurl:admin/login | inurl:/wp-login.php | inurl:/phpmyadmin/
intitle:"admin panel" | intitle:"Dashboard [Jenkins]"
inurl:/user/login intitle:drupal
inurl:"/cgi-bin/luci"              # router panels
intitle:"RouterOS" | intitle:"Webfig"
```

## Config files & secrets

```text
filetype:env "DB_PASSWORD"
ext:yml inurl:docker-compose
filetype:json inurl:credentials
ext:ini intext:password | ext:conf intext:password
inurl:wp-config.php | inurl:configuration.php intext:password
filetype:xml inurl:web.config
```

## Databases, dumps & backups

```text
filetype:sql "INSERT INTO" | filetype:sql "wp_users"
ext:bak | ext:old | ext:backup inurl:wp-config
filetype:sql "CREATE TABLE" "password"
```

## Logs, errors & info disclosure

```text
filetype:log "password"
intext:"sql syntax near" | intext:"syntax error has occurred"
intext:"Warning: mysql_connect()"
intext:"Index of /" "access.log"
filetype:log inurl:"access.log"
```

## Documents & personal data

```text
filetype:xls | filetype:xlsx "email"
filetype:pdf "confidential" site:example.com
filetype:docx "internal"
"not for distribution" ext:pdf
filetype:csv intext:"@gmail.com"
```

## Cloud storage buckets

```text
site:s3.amazonaws.com example
site:blob.core.windows.net example
site:storage.googleapis.com example
site:digitaloceanspaces.com example
```

## Cameras, IoT & devices

```text
inurl:"/view.shtml"                 # webcams
inurl:"ViewerFrame?Mode="
intitle:"Live View / - AXIS"
inurl:"/control/userimage.html"
intitle:"webcamXP" | intitle:"webcam 7"
inurl:"setup.cgi" intitle:"router"
```

## Code & paste sites

```text
site:github.com "example.com" password
site:gitlab.com "example.com"
site:pastebin.com intext:example.com
site:trello.com "example"
site:stackoverflow.com "example.com" api_key
```

## Potentially injectable params (your own sites)

```text
inurl:"product.php?id="            # SQLi-prone
inurl:"page.php?id="
inurl:"search.php?q="              # XSS-prone
inurl:"redirect?url="              # open redirect / SSRF
```

## Other search engines & query syntaxes

```text
# Bing
ip:1.2.3.4            instreamset:(url title):"admin"
# DuckDuckGo supports site:, filetype:, intitle:, inurl:
# Shodan
org:"Example Inc"  port:443  http.title:"Admin"  product:nginx  vuln:CVE-2021-44228
# Censys
services.service_name: HTTP and services.tls.certificates.leaf_data.subject.common_name: example.com
# GitHub code search
"example.com" password  |  org:example filename:.env  |  extension:sql "INSERT INTO users"
```

## Automation

```bash
pagodo -d example.com -g dorks.txt -l 50 -s   # automate GHDB dorks against a domain
dorkscout -e google -l dorks.txt              # run a list of dorks
# the GHDB itself:
```
- **[Google Hacking Database (GHDB)](https://www.exploit-db.com/google-hacking-database)** — thousands of categorised dorks.
- **[DorkSearch](https://dorksearch.com)**, **[dorki.io](https://dorki.io)** — build/run dorks in the browser.

---

# Advanced

## API-driven dorking (scale past the browser)

```bash
# GitHub code search API (token) -> secrets across an org
gh api -X GET search/code -f q='org:example AWS_SECRET_ACCESS_KEY' --jq '.items[].html_url'
# Shodan CLI with facets to profile an org's exposure
shodan stats --facets port,product,org 'net:1.2.3.0/24'
shodan download out 'ssl.cert.subject.cn:example.com' ; shodan parse --fields ip_str,port out.json.gz
# Censys ASM / search API for the same via their CLI
```

## Chaining dorks into recon

```bash
# pull every indexed subdomain Google knows, then probe them
# (scrape "site:*.example.com -www" results) | unfurl -u domains | httpx -silent
# regex-filter a dumped result set for juicy hits
grep -EiI 'password|secret|api[_-]?key|BEGIN RSA' dumped_pages.txt
```

## Dork logic

- Negate noise: `-site:www -inurl:blog -intitle:help` to strip the obvious.
- Pair a tech fingerprint with a known-vuln path: `inurl:/wp-content/ "<plugin>" <versioned path>`.
- Use `..` ranges and `AROUND(n)` to find structured leaks (IDs, dates, "password AROUND(2) is").
- Rotate engines — Bing/Yandex index pages Google drops, and vice-versa.

## Defending against dorking (blue team)

- Audit your own exposure: run `site:yourdomain.com`, Shodan and GitHub searches regularly.
- Keep sensitive files out of web roots; disable directory listing (`Options -Indexes`).
- `X-Robots-Tag: noindex` for files that must stay out of search (robots.txt is public and only advisory).
- Lock down cloud buckets; never commit secrets — scan with gitleaks in CI.

---

<div align="center">

**Author / Gresa Hisa**

</div>
