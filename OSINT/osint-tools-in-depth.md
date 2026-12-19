# OSINT — In-Depth Tools, Methodology & Workflows

An in-depth reference for Open Source Intelligence: methodology, OPSEC, tools by selector/category, Swiss & EU sources, legal limits, and step-by-step workflows.

**Legend:** `Free` · `Freemium` (free tier + paid) · `Paid` · `OSS` (open source, self-run) · `Restricted` (application / vetted access)

> OSINT tooling dies fast (platform API changes, legal pressure). Read [§0](#0-what-changed-2024-2026) and [§21](#21-defunct--changed) before trusting older guides.

---

## Contents

0. [What Changed 2024–2026](#0-what-changed-2024-2026)
1. [Methodology](#1-methodology)
2. [OPSEC & Investigation Environment](#2-opsec--investigation-environment)
3. [Tool Directories & Frameworks](#3-tool-directories--frameworks)
4. [Automation & Link-Analysis Platforms](#4-automation--link-analysis-platforms)
5. [Search Engines & Dorking](#5-search-engines--dorking)
6. [Archives & Historical Content](#6-archives--historical-content)
7. [Selectors: Usernames, Emails, Phones, Breaches](#7-selectors-usernames-emails-phones-breaches)
8. [Social Media (SOCMINT)](#8-social-media-socmint)
9. [Images, Video & Verification](#9-images-video--verification)
10. [Geolocation & Chronolocation (GEOINT)](#10-geolocation--chronolocation-geoint)
11. [Domains, IPs & Infrastructure](#11-domains-ips--infrastructure)
12. [Threat Intelligence & Dark Web](#12-threat-intelligence--dark-web)
13. [Companies, Money & Public Records](#13-companies-money--public-records)
14. [Switzerland-Specific Sources](#14-switzerland-specific-sources)
15. [Transport: Aircraft & Ships](#15-transport-aircraft--ships)
16. [Crypto](#16-crypto)
17. [Translation & Language](#17-translation--language)
18. [Documentation, Evidence & Reporting](#18-documentation-evidence--reporting)
19. [Legal & Ethical Limits (CH / EU)](#19-legal--ethical-limits-ch--eu)
20. [Learning, CTFs & Community](#20-learning-ctfs--community)
21. [Defunct / Changed](#21-defunct--changed)
22. [Workflows](#22-workflows)

---

## 0. What Changed 2024-2026

| Change | Impact |
|---|---|
| **X/Twitter lockdown** — X sent cease-and-desist letters to Nitter (Aug 2026); XCancel suspended (Oct 2026). Twint long dead; X API is pay-per-item. | Anonymous X research is now very hard. Use logged-in sock-puppet accounts + native advanced search, archives, or paid APIs. |
| **Google cache removed (2024)** — `cache:` operator gone. | Use Wayback Machine / archive.today instead. |
| **CrowdTangle shut down (Aug 2024)** → Meta Content Library. | Meta research data now requires approved researcher access. |
| **GeoSpy (AI photo geolocation) closed to the public (Jan 2025)** after stalking concerns; now LE/enterprise only. | Manual geolocation skills still matter. |
| **Sentinel Hub EO Browser deprecated** → **Copernicus Browser**. | Free Sentinel imagery moved to `browser.dataspace.copernicus.eu`. |
| **OCCRP Aleph** — open-source version sunset; **Aleph Pro** (closed-source, launched Dec 2025, application-based, free for non-profit journalism). Community fork: **OpenAleph** (DARC). | Self-hosters: OpenAleph or ICIJ Datashare. |
| **Maltego** repriced (2024); Community Edition stays free, CaseFile merged into CE. | CE is fine for learning; serious use costs money. |
| **Trace Labs OSINT VM 2026.05** — rebuilt on Debian (no longer Kali-based). | Lighter, OSINT-only VM. |
| **Bellingcat Toolkit** relaunched as a community-maintained GitBook. | Best curated, up-to-date tool directory. |
| **AI-generated media everywhere**. | Verification (§9) is now a core skill, not optional. |

## 1. Methodology

### Intelligence cycle
1. **Planning & direction** — define the question, scope, legal basis, and what "done" looks like.
2. **Collection** — gather from sources; prefer passive collection first.
3. **Processing** — normalize, translate, deduplicate, timestamp.
4. **Analysis** — corroborate, find links, assess confidence, consider alternative hypotheses.
5. **Dissemination** — report findings with sources and confidence levels.
6. **Feedback** — refine the question and loop.

### Passive vs. active
| Passive | Active |
|---|---|
| Searching, reading public pages, archives, registries | Interacting with the target: contacting, following, joining groups, scanning their systems |
| Target can't easily notice | Target may notice; legal/ethical exposure rises; needs authorization |

### Selectors & pivoting
A **selector** is a unique identifier you can search and pivot on:

`name` → `username` → `email` → `phone` → `domain` → `IP` → `analytics ID` → `image` → `wallet address` → `company ID`

Every new selector found = a new search. Record where each one came from.

### Source evaluation (Admiralty / NATO code)
| Source reliability | | Information credibility | |
|---|---|---|---|
| A | Completely reliable | 1 | Confirmed by other sources |
| B | Usually reliable | 2 | Probably true |
| C | Fairly reliable | 3 | Possibly true |
| D | Not usually reliable | 4 | Doubtful |
| E | Unreliable | 5 | Improbable |
| F | Cannot be judged | 6 | Cannot be judged |

Rule: **one source is a lead, two independent sources is a finding.**

### Common pitfalls
- Same username ≠ same person (false positives from username tools are common).
- Confirmation bias — actively look for evidence that disproves your theory.
- Dates on pages lie; check archives and metadata.
- Screenshots can be faked; capture originals with URL + timestamp.

## 2. OPSEC & Investigation Environment

| Tool | Pricing | Use it for |
|---|---|---|
| [Trace Labs OSINT VM](https://github.com/tracelabs/tlosint-vm) | OSS | Ready-made OSINT VM (Debian-based, 2026.05) |
| [CSI Linux](https://csilinux.com) | Freemium | Investigation-focused distro |
| [Tails](https://tails.net) | OSS | Amnesic live OS over Tor |
| [Whonix](https://www.whonix.org) | OSS | Tor-isolated VMs |
| [Qubes OS](https://www.qubes-os.org) | OSS | Compartmentalized OS (strongest isolation) |
| [Tor Browser](https://www.torproject.org) | OSS | Anonymity + .onion access |
| Firefox Multi-Account Containers | Free | Separate cookies per investigation/persona |
| Brave | Free | Chromium with built-in tracking protection |

**OPSEC rules**
- Never research from your personal accounts, browser profile, or home IP if the target could react.
- **LinkedIn shows who viewed a profile** — switch to private viewing mode first.
- Don't click links sent by a target; detonate them in [urlscan.io](https://urlscan.io) or a sandbox.
- Beware link previews (messengers fetch URLs → target sees your IP / platform).
- Use a dedicated VM per case; snapshot clean state; revert afterwards.
- **Sock-puppet accounts:** keep them clearly fictional — never impersonate a real person (criminal in CH, see §19) and expect platforms to ban them (ToS).
- Strip metadata from anything *you* publish (ExifTool).

## 3. Tool Directories & Frameworks

| Resource | Notes |
|---|---|
| [Bellingcat Online Investigations Toolkit](https://bellingcat.gitbook.io/toolkit) | Best curated directory; each tool has use cases + limitations; community-maintained |
| [OSINT Framework](https://osintframework.com) | Classic tree of tools by category (some links stale) |
| [OSINT Navigator](https://indicator.media/p/announcing-the-beta-of-osint-navigator-tools-directory) (Indicator) | AI-assisted tool finder (beta, 2026) |
| [awesome-osint](https://github.com/jivoi/awesome-osint) | Huge GitHub list |
| [OSINT tool collection (cipher387)](https://github.com/cipher387/osint_stuff_tool_collection) | 1000+ tools by category |
| [IntelTechniques](https://inteltechniques.com) | Michael Bazzell's books & resources (*OSINT Techniques*) |

## 4. Automation & Link-Analysis Platforms

| Tool | Pricing | Notes |
|---|---|---|
| [Maltego](https://www.maltego.com) | Freemium | Graph-based link analysis with "transforms"; CE free, Pro/Org paid |
| [SpiderFoot](https://github.com/smicallef/spiderfoot) | OSS | Automates 200+ modules (domains, IPs, emails, names); HX = paid hosted (Intel 471) |
| [Recon-ng](https://github.com/lanmaster53/recon-ng) | OSS | Modular recon framework (Metasploit-style CLI) |
| [theHarvester](https://github.com/laramies/theHarvester) | OSS | Emails, subdomains, hosts from public sources |
| [sn0int](https://github.com/kpcyrd/sn0int) | OSS | Scriptable recon framework |
| [OSINT Industries](https://www.osint.industries) | Paid | Email/phone → registered accounts lookup |
| [Hunchly](https://www.hunch.ly) | Paid | Auto-captures every page you visit during a case (evidence) |
| [Obsidian](https://obsidian.md) | Free | Markdown notes + graph view — popular free Maltego substitute |
| [Gephi](https://gephi.org) | OSS | Network visualization/analysis |
| [ICIJ Datashare](https://datashare.icij.org) | OSS | Search & analyze large document sets locally |
| [OpenAleph](https://openaleph.org) | OSS | Community fork of Aleph (documents + entity data) |
| [Aleph Pro](https://aleph.occrp.org) | Restricted | OCCRP's hosted data platform (leaks, registries) — apply for access |
| Social Links (SL Crimewall), ShadowDragon, Lampyre, i2 Analyst's Notebook | Paid | Commercial investigation platforms |

## 5. Search Engines & Dorking

### Engines — use several; results differ a lot
| Engine | Strength |
|---|---|
| Google | Biggest index, best operators |
| Bing | Different index; good for `ip:` searches |
| [Yandex](https://yandex.com) | Russia/Eastern Europe; excellent face/place image matching |
| Baidu | China |
| DuckDuckGo / Startpage / Brave / [Mojeek](https://www.mojeek.com) | Alternative/independent indexes |

### Google operators (still working)
| Operator | Example | Finds |
|---|---|---|
| `"..."` | `"Max Muster"` | Exact phrase |
| `site:` | `site:admin.ch` | Results from one domain |
| `-site:` | `-site:linkedin.com` | Exclude a domain |
| `filetype:` / `ext:` | `site:example.ch filetype:pdf` | Specific file types |
| `intitle:` / `inurl:` / `intext:` | `intitle:"index of" backup` | Words in title/URL/body |
| `OR` / `-` | `(cv OR resume) -template` | Boolean logic |
| `before:` / `after:` | `after:2025-01-01` | Date filtering |
| `*` | `"founded in * by"` | Wildcard |

**Removed:** `cache:`, `info:`, `link:`, `+` (use quotes).

| Resource | Notes |
|---|---|
| [Google Hacking Database (GHDB)](https://www.exploit-db.com/google-hacking-database) | Thousands of dorks for exposed files, panels, errors |

## 6. Archives & Historical Content

| Tool | Pricing | Notes |
|---|---|---|
| [Wayback Machine](https://web.archive.org) | Free | Largest archive; `web.archive.org/web/*/example.com*` lists all captures; CDX API for bulk |
| [archive.today](https://archive.ph) | Free | On-demand snapshots; often captures pages Wayback can't |
| [Ghostarchive](https://ghostarchive.org) | Free | Archives incl. social media / video |
| [Common Crawl](https://commoncrawl.org) | Free | Raw crawl data for bulk analysis |
| [waybackpack](https://github.com/jsvine/waybackpack) | OSS | Download all Wayback versions of a page |
| [Bellingcat Auto Archiver](https://github.com/bellingcat/auto-archiver) | OSS | Auto-archive social posts/videos from a spreadsheet |
| [ArchiveBox](https://archivebox.io) | OSS | Self-hosted web archiving |
| [SingleFile](https://github.com/gildas-lormeau/SingleFile) | OSS | Save a full page as one HTML file |

## 7. Selectors: Usernames, Emails, Phones, Breaches

> Use for authorized investigations, threat intel, pentests, and auditing **your own** exposure. Profiling private individuals without a legal basis is a data-protection violation in CH/EU (§19).

### Usernames
| Tool | Pricing | Notes |
|---|---|---|
| [Maigret](https://github.com/soxoj/maigret) | OSS | 3000+ sites, extracts profile data, report output — most thorough |
| [Sherlock](https://github.com/sherlock-project/sherlock) | OSS | Classic username checker |
| [WhatsMyName](https://whatsmyname.app) | Free / OSS | Web UI + community-maintained site list |
| [Blackbird](https://github.com/p1ngul1n0/blackbird) | OSS | Username + email search |

### Emails
| Tool | Pricing | Notes |
|---|---|---|
| [Holehe](https://github.com/megadose/holehe) | OSS | Checks which sites an email is registered on (via password-reset flows) |
| [GHunt](https://github.com/mxrch/GHunt) | OSS | Google account investigation |
| [Epieos](https://epieos.com) | Freemium | Email/phone → linked accounts |
| [Hunter.io](https://hunter.io) | Freemium | Company email formats & addresses (pentest/recon) |
| [EmailRep](https://emailrep.io) | Freemium | Email reputation/age |
| [Google Admin Toolbox — Messageheader](https://toolbox.googleapps.com/apps/messageheader) | Free | Parse email headers (sending IPs, hops, SPF/DKIM) |
| [MXToolbox](https://mxtoolbox.com) | Freemium | MX/SPF/DMARC/blacklist checks |

### Phones
| Tool | Pricing | Notes |
|---|---|---|
| [PhoneInfoga](https://github.com/sundowndev/phoneinfoga) | OSS | Number format, carrier, footprint search |
| [search.ch](https://search.ch/tel) / [local.ch](https://www.local.ch) | Free | Swiss public phone directories (reverse lookup for listed numbers) |

### Breach & leak exposure
| Tool | Pricing | Notes |
|---|---|---|
| [Have I Been Pwned](https://haveibeenpwned.com) | Free | Email/phone breach check; domain search for verified domain owners |
| [Mozilla Monitor](https://monitor.mozilla.org) | Free | Breach alerts |
| [Intelligence X](https://intelx.io) | Freemium | Search engine over leaks, paste sites, dark web |
| [Hudson Rock free tools](https://www.hudsonrock.com/free-tools) | Free | Check if an email/domain appears in infostealer logs |
| Breach-search services (DeHashed, LeakCheck, Snusbase…) | Paid |  Expose actual leaked records — legally risky in CH/EU; use only with clear legal basis |

### Face search
Engines like PimEyes / FaceCheck.ID exist. Use them **only on your own face** (monitoring/opt-out). Identifying strangers by face processes biometric data — high legal risk under GDPR/revDSG and EU AI Act rules.

## 8. Social Media (SOCMINT)

### General
| Tool | Notes |
|---|---|
| Native platform search | Always the first and most reliable option |
| Snowflake ID decoders | X and Discord IDs encode the creation timestamp → account/post age |
| [Meta Ad Library](https://www.facebook.com/ads/library) | All ads on Facebook/Instagram; who paid for political ads |
| [Google Ads Transparency Center](https://adstransparency.google.com) | Advertiser identities & ads |

### X (Twitter)
| Tool | Notes |
|---|---|
| [Advanced Search](https://x.com/search-advanced) | Operators: `from:` `to:` `since:2026-01-01` `until:` `filter:media` `min_faves:` `geocode:lat,long,km` `lang:` |
| "About this account" panel | Shows account country & app-store region — useful for spotting inauthentic accounts |
| X API (pay-per-item) | Official bulk access |
| Archives (Wayback/archive.today) | Deleted posts, if captured |

### Meta / Instagram / TikTok
| Tool | Pricing | Notes |
|---|---|---|
| [Meta Content Library](https://transparency.meta.com/researchtools/meta-content-library) | Restricted | Researcher access to public FB/IG data (CrowdTangle replacement) |
| [Instaloader](https://instaloader.github.io) | OSS | Download public IG posts/metadata (needs login for much; ToS risk) |
| TikTok Research API | Restricted | Approved researchers |

### Telegram
| Tool | Pricing | Notes |
|---|---|---|
| [TGStat](https://tgstat.com) | Freemium | Channel/group search, stats, mentions |
| [Telemetr.io](https://telemetr.io) | Freemium | Channel analytics & search |
| Bellingcat Telegram tools | OSS | See Bellingcat GitHub (group joiner, etc.) |

### Reddit, YouTube, GitHub, LinkedIn, Bluesky
| Tool | Notes |
|---|---|
| [Arctic Shift](https://github.com/ArthurHeitmann/arctic_shift) | Reddit historical data (Pushshift successor for research) |
| [YouTube Metadata](https://mattw.io/youtube-metadata) | Exact upload time, tags, thumbnails |
| [Octosuite](https://github.com/bellingcat/octosuite) | GitHub user/org investigation (Bellingcat) |
| [CrossLinked](https://github.com/m8sec/CrossLinked) | Employee names from search engines → email list (authorized pentests) |
| [Bluesky search](https://bsky.app/search) / [ClearSky](https://clearsky.app) | Bluesky posts; block lists & account history |

## 9. Images, Video & Verification

### Reverse image search — use all of them
| Engine | Strength |
|---|---|
| [Google Lens](https://lens.google.com) | Objects, products, landmarks |
| [Bing Visual Search](https://www.bing.com/visualsearch) | Good alternative index |
| [Yandex Images](https://yandex.com/images) | Best for places & faces (esp. Eastern Europe) |
| [TinEye](https://tineye.com) | Exact copies; sort by oldest → find original source |

### Metadata & forensics
| Tool | Pricing | Notes |
|---|---|---|
| [ExifTool](https://exiftool.org) | OSS | Read/strip all metadata (GPS, camera, timestamps). Most platforms strip EXIF on upload — originals (email, cloud links, docs) often keep it |
| [FotoForensics](https://fotoforensics.com) | Free | Error Level Analysis, metadata |
| [Forensically](https://29a.ch/photo-forensics) | Free | Clone detection, ELA, noise analysis |
| [InVID-WeVerify plugin](https://www.invid-project.eu/tools-and-services/invid-verification-plugin) | Free | Video keyframes, reverse search, magnifier, forensics — journalist standard |
| [Content Credentials Verify](https://contentcredentials.org/verify) | Free | Check C2PA provenance data (AI-generated / edit history) |
| AI-image detectors | Varies |  Unreliable — one signal only, never proof |

### Video
| Tool | Notes |
|---|---|
| [yt-dlp](https://github.com/yt-dlp/yt-dlp) | Download video from 1000+ sites (preserve evidence) |
| [ffmpeg](https://ffmpeg.org) | Extract frames: `ffmpeg -i video.mp4 -vf fps=1 frame_%04d.png` |

**AI-fake tells:** inconsistent text/signage, warped hands/ears/jewelry, mismatched shadows, too-perfect skin, repeated textures, no earlier copies anywhere.

## 10. Geolocation & Chronolocation (GEOINT)

### Maps & street-level imagery
| Tool | Notes |
|---|---|
| [Google Earth Pro](https://www.google.com/earth/about/versions) | **Historical imagery** slider — date when things appeared/changed |
| Google Maps / Street View | Street-level verification |
| Apple Maps Look Around / Bing Maps / Yandex Maps | Alternative street imagery coverage |
| [Mapillary](https://www.mapillary.com) / [KartaView](https://kartaview.org) | Crowdsourced street imagery |
| [Overpass Turbo](https://overpass-turbo.eu) | Query OpenStreetMap: "church within 100 m of a river and a petrol station" |
| [Bellingcat OSM Search](https://osm-search.bellingcat.com) | Easy UI for OSM feature-proximity searches |
| [map.geo.admin.ch](https://map.geo.admin.ch) | swisstopo: Swiss maps, aerial imagery, **historical maps ("Zeitreise")**, 3D |

### Terrain, sun & weather
| Tool | Notes |
|---|---|
| [PeakVisor](https://peakvisor.com) / [PeakFinder](https://www.peakfinder.com) | Match mountain skylines — very useful in Switzerland |
| [SunCalc](https://www.suncalc.org) | Sun position → shadow direction/length → time of day |
| [Meteoblue history](https://www.meteoblue.com/en/weather/archive/export) / [Time and Date](https://www.timeanddate.com/weather) | Historical weather — does it match the photo? |

### Satellite imagery
| Tool | Pricing | Notes |
|---|---|---|
| [Copernicus Browser](https://browser.dataspace.copernicus.eu) | Free | Sentinel-1/2/3/5P imagery (EO Browser replacement) |
| [NASA Worldview](https://worldview.earthdata.nasa.gov) | Free | Daily global imagery, fires, events |
| Planet, Maxar | Paid | High-resolution commercial imagery |

### Geolocation method (short)
1. Extract clues: script/language, signs, plates, road markings, vegetation, architecture, power poles, terrain.
2. Narrow region → country → city.
3. Use OSM/Overpass for feature combinations; confirm with Street View / satellite.
4. Chronolocate: shadows (SunCalc), weather, construction state (historical imagery).
5. Document: side-by-side matches with arrows; coordinates; confidence level.

## 11. Domains, IPs & Infrastructure

### Registration & DNS
| Tool | Pricing | Notes |
|---|---|---|
| [ICANN Lookup](https://lookup.icann.org) | Free | Official RDAP/WHOIS (most data redacted since GDPR) |
| [SecurityTrails](https://securitytrails.com) | Freemium | Historical DNS & WHOIS, subdomains |
| [Validin](https://www.validin.com) | Freemium | Historical DNS, host responses, pivoting |
| [ViewDNS.info](https://viewdns.info) | Freemium | Reverse IP/WHOIS, many DNS tools |
| [DomainTools](https://www.domaintools.com) | Paid | Gold-standard historical WHOIS |
| [DNSDumpster](https://dnsdumpster.com) | Free | DNS recon & mapping |
| [crt.sh](https://crt.sh) | Free | Certificate Transparency → subdomains & first-seen dates |

`.ch` / `.li` registrant data is not publicly shown (privacy).

### Hosts & web analysis
| Tool | Pricing | Notes |
|---|---|---|
| [urlscan.io](https://urlscan.io) | Freemium | Safely load a URL: screenshot, requests, IPs, similar pages |
| [VirusTotal](https://www.virustotal.com) | Freemium | Files/URLs/domains + relationship graph |
| [Shodan](https://www.shodan.io) / [Censys](https://search.censys.io) / [Netlas](https://netlas.io) / [Criminal IP](https://www.criminalip.io) | Freemium | Internet-wide scan data |
| [Wappalyzer](https://www.wappalyzer.com) / [BuiltWith](https://builtwith.com) | Freemium | Tech stack + **relationship pivots** (shared analytics/ad IDs) |
| [DNSlytics](https://dnslytics.com) | Freemium | Reverse analytics/AdSense ID lookups |
| [bgp.he.net](https://bgp.he.net) | Free | ASN, prefixes, peers |
| [RIPEstat](https://stat.ripe.net) | Free | European IP/ASN registry data & history |
| [ipinfo.io](https://ipinfo.io) | Freemium | IP geolocation, ASN, hosting/VPN flags |
| [checkdmarc](https://github.com/domainaware/checkdmarc) | OSS | SPF/DMARC/MX validation |

**Pivot tricks:** shared Google Analytics/AdSense IDs, favicon hash (`http.favicon.hash:` in Shodan), identical TLS certs, same HTML title/body hash, same nameservers, same registration date patterns.

## 12. Threat Intelligence & Dark Web

| Tool | Pricing | Notes |
|---|---|---|
| [abuse.ch](https://abuse.ch) (URLhaus, MalwareBazaar, ThreatFox) | Free | Malware URLs, samples, IOCs |
| [AlienVault OTX](https://otx.alienvault.com) | Free | Community threat pulses & IOCs |
| [Pulsedive](https://pulsedive.com) | Freemium | IOC enrichment |
| [OpenPhish](https://openphish.com) | Freemium | Phishing URL feed |
| [ransomware.live](https://www.ransomware.live) | Free | Tracks ransomware leak-site victim posts |
| [MISP](https://www.misp-project.org) | OSS | Threat-intel sharing platform |
| [OpenCTI](https://github.com/OpenCTI-Platform/opencti) | OSS | CTI knowledge platform (STIX) |
| [Ahmia](https://ahmia.fi) | Free | Search engine for Tor .onion sites |

 Dark-web research: use isolated VMs, never download/open files casually, never buy or access stolen data.

## 13. Companies, Money & Public Records

| Source | Coverage | Notes |
|---|---|---|
| [OpenCorporates](https://opencorporates.com) | 140+ jurisdictions | Largest open company database |
| [North Data](https://www.northdata.com) | DE, CH, AT, EU | Company networks, officers, financials |
| [OpenSanctions](https://www.opensanctions.org) | Global | Sanctions, PEPs, watchlists in one search |
| [EU Sanctions Map](https://www.sanctionsmap.eu) | EU | Official EU sanctions |
| [GLEIF LEI Search](https://search.gleif.org) | Global | Legal Entity Identifiers & parent companies |
| [ICIJ Offshore Leaks](https://offshoreleaks.icij.org) | Global | Panama/Paradise/Pandora Papers entities |
| [SEC EDGAR](https://www.sec.gov/edgar/search) | US | Filings of US-listed companies |
| [Companies House](https://find-and-update.company-information.service.gov.uk) | UK | Free filings, officers |
| [EU Transparency Register](https://transparency-register.europa.eu) | EU | Lobbyists |
| [TED](https://ted.europa.eu) | EU | Public tenders |
| [Espacenet](https://worldwide.espacenet.com) / [Google Patents](https://patents.google.com) | Global | Patents (inventors, assignees) |
| [WIPO Global Brand Database](https://branddb.wipo.int) | Global | Trademarks |
| [CourtListener](https://www.courtlistener.com) | US | Court opinions & dockets |

## 14. Switzerland-Specific Sources

| Source | What it has | Notes |
|---|---|---|
| [Zefix](https://www.zefix.admin.ch) | Central company index (commercial register) | Free, official; links to cantonal register extracts |
| [SHAB / FOSC](https://www.shab.ch) | Swiss Official Gazette of Commerce | Foundings, board changes, bankruptcies, liquidations |
| [UID Register](https://www.uid.admin.ch) | Business ID numbers (CHE-…) | Free |
| [Moneyhouse](https://www.moneyhouse.ch) | Company & officer network views | Freemium |
| [North Data](https://www.northdata.com) | CH company networks | Freemium |
| [search.ch](https://search.ch) / [local.ch](https://www.local.ch) | Phone/address directory | Only for listed entries |
| [map.geo.admin.ch](https://map.geo.admin.ch) | Maps, aerial images, historical maps | swisstopo |
| [simap.ch](https://www.simap.ch) | Public procurement | |
| [entscheidsuche.ch](https://entscheidsuche.ch) | Court decisions (federal + cantonal) | Usually anonymized |
| [Swissreg](https://www.swissreg.ch) | Trademarks, patents, designs (IGE) | |
| [Lobbywatch](https://lobbywatch.ch) | Parliamentarians' interests & lobby links | |
| Betreibungsauszug | Debt-collection register extract | Only on request with proven legitimate interest |
| Grundbuch (land register) | Property ownership | Cantonal; limited public access |

## 15. Transport: Aircraft & Ships

| Tool | Pricing | Notes |
|---|---|---|
| [ADS-B Exchange](https://globe.adsbexchange.com) | Free | Unfiltered flight tracking (shows many blocked aircraft) |
| [adsb.lol](https://adsb.lol) / [adsb.fi](https://globe.adsb.fi) | Free | Community, unfiltered ADS-B |
| [Flightradar24](https://www.flightradar24.com) | Freemium | Filtered; good history on paid plans |
| [OpenSky Network](https://opensky-network.org) | Free | Research-grade historical ADS-B data |
| [MarineTraffic](https://www.marinetraffic.com) / [VesselFinder](https://www.vesselfinder.com) | Freemium | AIS ship tracking |
| [Global Fishing Watch](https://globalfishingwatch.org) | Free | Vessel activity, AIS gaps ("going dark") |
| [Equasis](https://www.equasis.org) | Free (registration) | Ship ownership, managers, inspections |

## 16. Crypto

See **blockchain-analysis-tools.md** (explorers, Arkham, Breadcrumbs, MetaSleuth, Chainabuse, etc.).

## 17. Translation & Language

| Tool | Notes |
|---|---|
| [DeepL](https://www.deepl.com) | Best quality for European languages |
| Google Translate / Yandex Translate | Broad coverage; Yandex strong for Russian/Ukrainian; Google Lens translates images |
| Transliteration | Search names in all scripts/spellings (Cyrillic, Arabic; Albanian ë/ç variants; Swiss German spellings; ü→ue) |

## 18. Documentation, Evidence & Reporting

| Tool | Pricing | Notes |
|---|---|---|
| [Hunchly](https://www.hunch.ly) | Paid | Automatic capture + case log |
| [Obsidian](https://obsidian.md) | Free | Case notes, links, graph |
| [SingleFile](https://github.com/gildas-lormeau/SingleFile) | OSS | Full-page capture |
| [Bellingcat Auto Archiver](https://github.com/bellingcat/auto-archiver) | OSS | Bulk archiving to storage + hashes |
| `sha256sum` | Built-in | Hash every captured file for integrity |
| [draw.io](https://www.drawio.com) | Free | Link charts & timelines |

**Evidence checklist per finding:** URL · capture date/time (UTC) · screenshot + saved page · archive link · file hash · how you found it (query/pivot) · source grade.

**Report structure:** Question → Key findings (with confidence) → Methodology → Detailed findings with sources → Gaps/limitations → Appendix (evidence, hashes).

## 19. Legal & Ethical Limits (CH / EU)

*General orientation, not legal advice.*

| Rule | Relevance |
|---|---|
| **revDSG / nDSG** (Swiss Data Protection Act, since Sept 2023) | Collecting & processing personal data needs a legitimate purpose and proportionality, even if the data is public |
| **GDPR** (EU) | Same principle, stricter; applies when targeting people in the EU |
| **StGB Art. 143bis** | Unauthorized access to IT systems — no logging into others' accounts, no "guessing" passwords, no bypassing logins |
| **StGB Art. 179novies** | Unauthorized obtaining of personal data that is not freely accessible |
| **StGB Art. 179decies** | Identity misuse — never create sock puppets that impersonate a real person |
| **Platform ToS** | Scraping/fake accounts can get you banned or sued (see X vs. Nitter) |
| **Leaked/stolen data** | Accessing or using breach dumps is legally and ethically risky |

**Ethics:** proportionality; minimize collection; protect bystanders (blur/redact); never publish private individuals' home addresses; don't do "doxxing for justice"; when in doubt, don't.

## 20. Learning, CTFs & Community

| Resource | Type |
|---|---|
| [Trace Labs Search Party CTF](https://www.tracelabs.org) | Real missing-persons OSINT CTF (ethical, supervised) |
| [Bellingcat Challenges](https://challenge.bellingcat.com) | Investigation puzzles |
| [GeoGuessr](https://www.geoguessr.com) | Geolocation practice |
| [OSINT Dojo](https://www.osintdojo.com) | Free learning path |
| TryHackMe OSINT rooms | Guided practice (e.g. "OhSINT", "Sakura Room") |
| [SANS SEC497](https://www.sans.org/cyber-security-courses/practical-open-source-intelligence) | Professional OSINT course |
| [GIJN](https://gijn.org) | Investigative-journalism guides & tool tutorials |
| [Indicator](https://indicator.media) | Newsletter on digital investigations & tools |
| [Bellingcat Discord](https://www.bellingcat.com) | Community collaboration |

## 21. Defunct / Changed

| Tool | Status | Use instead |
|---|---|---|
| Google Cache (`cache:`) | Removed 2024 | Wayback, archive.today |
| Nitter / XCancel | C&D from X (Aug 2026); XCancel suspended (Oct 2026); unreliable | Native X search with sock puppet, archives |
| Twint, snscrape (X) | Broken since 2023 | X API (paid) |
| CrowdTangle | Shut down Aug 2024 | Meta Content Library (restricted) |
| Pushshift (Reddit) | Restricted 2023 | Arctic Shift |
| Facebook Graph Search | Gone (2019) | Native search, Ad Library |
| GeoSpy public version | Closed Jan 2025 (LE only) | Manual geolocation (§10) |
| Sentinel Hub EO Browser | Deprecated | Copernicus Browser |
| OCCRP Aleph (open source) | Sunset | OpenAleph, Aleph Pro, Datashare |
| Maltego CaseFile | Merged into CE | Maltego CE |
| Buscador VM | Discontinued | Trace Labs OSINT VM |
| Creepy (geolocation) | Unmaintained | — |

## 22. Workflows

### A. Organization recon (authorized pentest / red team)
1. **Scope & authorization** in writing.
2. Domains: Zefix/OpenCorporates for legal entities → owned domains (WHOIS history, BuiltWith relationships, crt.sh).
3. Subdomains & hosts: crt.sh, subfinder, SecurityTrails → Shodan/Censys for exposed services.
4. People: LinkedIn (private mode) + CrossLinked → roles, departments.
5. Email format: Hunter.io → validate pattern; HIBP domain search (verified owner) / Hudson Rock for exposure.
6. Tech stack: Wappalyzer, job postings (great source for internal tech), GitHub org (Octosuite; check for leaked secrets).
7. Documents: `site:company.ch filetype:pdf|docx|xlsx` → metadata (ExifTool) for usernames/software versions.
8. Report attack surface + recommendations.

### B. Phishing / threat-infrastructure pivoting
1. Detonate the URL in urlscan.io (never your browser).
2. Domain → RDAP, registration date, registrar, nameservers.
3. IP → ASN (bgp.he.net / RIPEstat), co-hosted domains (reverse IP).
4. Pivot: same favicon hash, TLS cert, analytics ID, HTML title → related phishing kits.
5. Enrich in VirusTotal, abuse.ch, OTX.
6. Report: registrar abuse, hosting abuse, NCSC/BACS, URLhaus.

### C. Image / video verification & geolocation
1. Reverse search everything (Google Lens, Yandex, Bing, TinEye) → find the **earliest** copy.
2. Check metadata (if original file) and C2PA credentials.
3. For video: InVID keyframes → reverse search each.
4. Geolocate (§10 method) and chronolocate (shadows, weather).
5. Check for AI/manipulation signs; look for independent footage of the same event.
6. Conclude with confidence level + evidence.

### D. Self-audit of your own digital footprint
1. Search your names/usernames/emails/phone in Google (quotes), Bing, Yandex.
2. Run Maigret / WhatsMyName on your usernames → delete or lock old accounts.
3. HIBP + Mozilla Monitor + Hudson Rock → change reused passwords, enable 2FA/passkeys.
4. Reverse-search your profile photos; use different photos per platform.
5. Check GitHub commits for your personal email (use the GitHub `noreply` address).
6. Strip EXIF before posting; disable location in camera app.
7. Swiss directories: request removal or the "no advertising" star (*) via your telecom provider.
8. Google "Results about you" (where available) and archive takedown requests.

### E. Suspicious account / disinformation check
1. Account age (snowflake ID / "About this account"), name/handle changes.
2. Profile photo reverse search; AI-face tells.
3. Posting patterns: time zone, frequency, copy-paste text across accounts.
4. Network: who they amplify/are amplified by (Gephi).
5. Ads: Meta Ad Library / Google Ads Transparency for paid campaigns.
6. Archive everything before it gets deleted.

---

<div align="center">

**Author / Gresa Hisa**

</div>
