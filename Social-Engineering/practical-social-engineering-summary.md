# Practical Social Engineering: A Primer for the Ethical Hacker — Summary & Study Notes

Author: Gresa Hisa
**Publisher:** No Starch Press (final edition 2022; one of your two PDFs is the 2021 *Early Access* edition — both are the same book, just different layouts/stages)
**ISBN:** 978-1-7185-0098-3 (print) · 978-1-7185-0099-0 (ebook)
**Technical reviewer:** Ken Pyle

> **Note on the two files.** The file produced with *calibre* is the complete published book (294 pp.); the one produced with *Adobe InDesign* ("Early Access edition, 6/14/21", 210 pp.) is a pre-release that only contained some chapters. The content, structure, tools and references below are identical between them, so this is a single summary covering both.

> **Framing (the author's, and worth keeping front of mind).** This is a book about *ethical* social engineering — copying an attacker's tactics **with written permission** to find and fix weaknesses, without harming people. Every offensive technique in the book is wrapped in rules about scope, law, consent and employee dignity. The operational detail below is summarized so you understand *how the attacks work and therefore how to defend* — it is not a licence to run any of this against people or systems you don't own or aren't contracted to test.

---

## Table of Contents

- [What the book is and who it's for](#what-the-book-is-and-who-its-for)
- [How the book is organized](#how-the-book-is-organized)
- [Part I — The Basics](#part-i--the-basics)
  - [Ch 1 · What Is Social Engineering?](#chapter-1--what-is-social-engineering)
  - [Ch 2 · Ethical Considerations](#chapter-2--ethical-considerations-in-social-engineering)
- [Part II — Offensive Social Engineering (operational)](#part-ii--offensive-social-engineering-operational)
  - [Ch 3 · Preparing for an Attack](#chapter-3--preparing-for-an-attack)
  - [Ch 4 · Gathering Business OSINT](#chapter-4--gathering-business-osint)
  - [Ch 5 · Social Media & Public Documents](#chapter-5--social-media-and-public-documents)
  - [Ch 6 · Gathering OSINT About People](#chapter-6--gathering-osint-about-people)
  - [Ch 7 · Phishing](#chapter-7--phishing)
  - [Ch 8 · Cloning a Landing Page](#chapter-8--cloning-a-landing-page)
  - [Ch 9 · Detection, Measurement & Reporting](#chapter-9--detection-measurement-and-reporting)
- [Part III — Defending Against Social Engineering](#part-iii--defending-against-social-engineering)
  - [Ch 10 · Proactive Defense Techniques](#chapter-10--proactive-defense-techniques)
  - [Ch 11 · Technical Email Controls](#chapter-11--technical-email-controls)
  - [Ch 12 · Producing Threat Intelligence](#chapter-12--producing-threat-intelligence)
- [Appendices](#appendices)
- [What it's actually used for (legitimate uses)](#what-its-actually-used-for-legitimate-uses)
- [How to defend yourself — consolidated](#how-to-defend-yourself--consolidated)
- [Quick reference: the psychology](#quick-reference-the-psychology)
- [References, tools, standards & sources cited in the book](#references-tools-standards--sources-cited-in-the-book)

---

## What the book is and who it's for

Social engineering is **any attack that leverages human psychology** to make a target perform an action or reveal information. Gray teaches it from a penetration tester's seat: you emulate a real adversary to expose gaps, but you do so legally, within an agreed scope, and without victimizing the staff who fail.

The book is aimed at:

- **Penetration testers / red teamers** who want to add social engineering and OSINT to their service.
- **Blue teamers, sysadmins, SOC and compliance staff** who need to understand the attacks in order to detect and stop them.
- **Beginners** — it is explicitly a "primer," assuming little prior knowledge.

A recurring theme: **OSINT (open source intelligence) makes or breaks social engineering.** Experienced testers quote a 30/70-to-70/30 ratio of recon time to actual attacking. Better reconnaissance = better pretexts = higher success.

---

## How the book is organized

| Part | Focus | Chapters |
|------|-------|----------|
| **I — The Basics** | Concepts, psychology, ethics, law | 1–2 |
| **II — Offensive Social Engineering** | The operational playbook: scoping, OSINT, phishing, vishing, cloning, measuring | 3–9 |
| **III — Defending Against Social Engineering** | Awareness, incident response, email controls, threat intelligence | 10–12 |
| **Appendices** | Scoping worksheet, report template, info-gathering worksheet, pretext samples, practice exercises | A–E |

---

## Part I — The Basics

### Chapter 1 · What Is Social Engineering?

Defines the field and the core attack types:

- **Pretexting** — impersonating someone (a uniform, a backstory, a "context for the contact," i.e. your excuse for making contact).
- **Phishing** — fraudulent email to make a target click, open a file, or hand over info. Conventional phishing is untargeted/bulk.
- **Spear phishing** — phishing a *specific* target using tailored OSINT. The book cites industry reporting that spear phishing is the #1 vector in targeted attacks.
- **Whaling** — spear phishing senior executives (more access, often more trusting).
- **Vishing** — voice/phone attacks. Harder than phishing (requires improvisation) but gives immediate results and can do a lot of damage fast.
- **Baiting** — leaving physical bait (USB drives, a Hak5 **Rubber Ducky** keystroke-injection device, QR codes) for targets to run.
- **Dumpster diving** — recovering information from discarded trash.

**The psychology** (the real engine of the discipline):

- **Influence** vs **manipulation** — influence is neutral/positive driving of behavior; manipulation is influence intended to cause harm. Ethical SE aims for influence.
- **Rapport** — mutual trust; the "name of the game." Built through shared (real or bluffed) experience, playing to interests, and sympathy/empathy.
- **Sympathy vs empathy** — sympathy = caring that someone feels bad; empathy = understanding how they feel as if you were them.
- **Robert Cialdini's six principles of persuasion** (from *Influence: The Psychology of Persuasion*): **Authority, Likability, Urgency/Scarcity, Commitment/Consistency, Social Proof, Reciprocity.** The book gives real examples of each (e.g. a "reciprocity" story of taking tourists' photo then extracting their mother's-maiden-name-style answers via a fake "anthropology survey").

> **Legal landmine flagged early:** never impersonate a government agent (FBI, IRS, police, etc.) — it is a crime.

### Chapter 2 · Ethical Considerations in Social Engineering

The chapter that separates ethical practice from crime. Key points:

- **Protect the people.** Keep victims anonymous to the client ("someone in Finance clicked," not "Ed clicked"), scaled to company size. Praise defenders publicly; never publicly shame victims.
- **Boundaries.** Stop if someone asks you to. **Don't target personal accounts or people outside work.** Don't copy everything criminals do (no DoS, no doxing, no ransomware against clients).
- **Legal considerations:** two main ones are **spoofing** (illegal in some states, e.g. Tennessee) and **call recording** (one-party vs two-party consent states — the book tabulates the two-party states: CA, CT, DE, FL, IL, MD, MA, MT, NV, NH, OR, PA, WA). Always use client-owned assets, not employees' BYOD devices. Retain **E&O insurance** and get authorization in writing.
- **Service terms of use:** using Google/Microsoft infrastructure to phish can violate ToS and get you (and your unrelated personal accounts) locked out — the book's cautionary tale is Mike Felch's "How to Purge Google and Start Over."
- **Debriefing:** tell the organization and victims what you did, in general terms, so they learn. Negotiate contract clauses so employees aren't fired for failing.
- **OSINT ethics & data protection:** assign value to collected data, use a dedicated encrypted VM per engagement, practice chain-of-custody, minimize retention, and respect **GDPR** and similar laws (and the "right to be forgotten").
- **Case studies:** the Kate Middleton hospital hoax-call that ended in a nurse's suicide (SE "taken too far"); and Gray's own vishing call where he struck a nerve with a grieving widow and chose to stay human, debrief her, and stop for the day. Takeaways: always allow opt-out, be in a private place for sensitive questions, bring people back to a stable place, and tell management.

---

## Part II — Offensive Social Engineering (operational)

> This part is the hands-on playbook. Summaries below describe **what each step accomplishes and why**, name the tools, and keep the book's authorization framing. They deliberately stop short of being a copy-paste attack recipe.

### Chapter 3 · Preparing for an Attack

- **Coordinate with the client** before anything. Your criminal record is on the line — know explicitly what you may and may not do.
- **Scoping:** define point of contact, hours budgeted, time windows, blackout periods, legal protections, size (number of emails/calls). Document it all in a **Statement of Work (SOW)** with clear **rules of engagement**; name all testers; confirm the signer is authorized; carry **E&O insurance**.
- **Define objectives and methods:** spoof vs squat? pose as vendor/client/partner? credential harvest vs malicious-document delivery? chain a vish + phish? automated vs manual?
- **Build pretexts** from current events in the target's world (local news, hashtags, events, sports leagues). Present 3–5 pretexts and let the client pick; confirm a time *frame* but not an exact time (keeps defenders honest).
- **Specialized operating systems:** **Kali Linux** (ships with the Social-Engineer Toolkit (SET), theHarvester, Ghost Phisher, Maltego, Recon-ng); the **Trace Labs OSINT VM** (a Kali fork for OSINT/missing-persons CTFs); and a hardened cloud **VPS** running a custom toolset (SpiderFoot, Recon-ng, Metasploit, Metagoofil, theHarvester) with disposable IPs to avoid attribution and blacklisting.
- **The social engineering process** (the book's adapted attack cycle): **Scoping → Reconnaissance → Design & Approval → Implementation → Detection → Measurement → Reporting.**
- **The OODA loop** (Observe-Orient-Decide-Act) for iterating on OSINT.
- **Case study — "Why Scoping Matters":** the 2019 **Coalfire** pentesters arrested at an Iowa courthouse because physical access wasn't clearly scoped/authorized. Lesson: get authorization in writing, carry a notarized copy, define what *isn't* allowed, communicate in email.

### Chapter 4 · Gathering Business OSINT

Collecting intelligence about an organization. Categories: **business, people, cyber threat intelligence (CTI).** Tools covered:

- **Crunchbase** — company basics, financials, key people, tech, news.
- **WHOIS** (via DomainTools or the `whois` command) — domain owners, name servers, age (older ≈ legit; also tells you to age your own fake domains 6–12 months). Note GDPR/ICANN changes redacted a lot of EU WHOIS data.
- **Recon-ng** (Tim Tomes) — a modular, Metasploit-style OSINT framework with workspaces, a module marketplace, and API keys. Notable modules: `metacrawler` (finds Office/PDF files on a site and reads their metadata — the equivalent of a Google "dork"), `whois_pocs` (points of contact), `mx_spf_ip` (mail servers and SPF records — reveals tech stack: Office 365, Proofpoint, DocuSign, Adobe, etc.).
- **theHarvester** (Christian Martorella) — emails, names, hosts; good second opinion against Recon-ng.
- **OSINT Framework** (Justin Nordine) — a GUI directory of OSINT resources.
- **Hunter** — company **email-address syntax** and addresses (so you can construct others yourself).
- **Mapping/geolocation** — Google Maps & Bing Maps satellite + street view for dumpsters, gates, guards, delivery vendors, building names and dress codes (useful for on-site pretexts). Use both providers; imagery differs by date.
- **BuiltWith / Wappalyzer / Shodan** for technology fingerprinting.

### Chapter 5 · Social Media and Public Documents

OSINT without fancy tools — "the most innocent posts can be weaponized." Focus on **habits, culture, connections.**

- **LinkedIn** — an "OSINT gold mine": employee roster, roles, tenure, tech stack (search for cert acronyms like CISSP, GPEN, OSCP, CEH, Security+ to gauge security maturity), org chart, and over-detailed **job postings** (e.g. a posting naming a specific vulnerable software version → look up CVEs on Exploit-DB). Check archived/old postings (Indeed, Ladders, archive.org).
- **Facebook** — create a non-personal research account (noting this violates ToS). Mine company pages for contact info, timelines, press releases, and the Community/reviews tab to find real customers (great for a "customer" vishing pretext).
- **Instagram** — "a treasure trove" (Gray once got 90%+ of his SECTF intel here). Who the company *follows*, hashtags (internal lingo/initiatives), and geotagged posts revealing **badges** (potentially clone-able with a **Proxmark**; or make non-functional lookalikes) and **desk photos** (exposing the tech in use).
- **Shodan** (John Matherly) — search engine for internet-connected devices. Parameters: `city, country, geo, hostname, net, os, port, before/after`. Reveals open ports/services, banners, software versions, TLS/SSL cert quality, CVEs, patching cadence.
- **Hunchly** (Justin Seitz) — a Chrome/Brave extension that auto-screenshots and timestamps everything you visit, with hashes — vital if OSINT will be evidence in court.
- **SEC EDGAR filings** — for US public companies. **Form 10-K** (annual report): executives, board, risks, tech, legal activity, auditors, employee terminology ("associates"), fiscal-year timing. Also **8-K** (material change) and **10-Q** (quarterly).

### Chapter 6 · Gathering OSINT About People

Targeting individuals (to learn about them, or to leverage them against their employer). Introduces the **OSINT Heartbeat** — expanding and contracting focus between the individual (micro) and their network (macro), while filtering what actually has intelligence value.

- **Have I Been Pwned (HIBP)** (Troy Hunt), via Recon-ng `hibp_breach`/`hibp_paste` — whether an email appears in breaches (indicates risky password-reuse behavior and security maturity).
- **Sherlock** (Sherlock Project) — finds a username across social sites.
- **WhatsMyName** (Micah Hoffman; web app with Chris Poulter / OSINT Combine) — enumerates 250+ sites where a username exists; also a Recon-ng `profiler` module.
- **Pwdlogy** (tch1001) — builds a candidate password wordlist from facts meaningful to a target (names of spouse/kids/pets, favorite words/numbers, birthdays). Dual-use: defenders can *ban* such variants; attackers can password-spray.
- **Image analysis** — foreground, background, what's missing, and **EXIF metadata** (via right-click Properties, **ExifTool**, or Jeffrey's Image Metadata Viewer): camera make/model, iOS version, MACB timestamps, and **GPS coordinates** → drop into Google Maps to pinpoint where a photo was taken.
- **Platform-specific tips** — LinkedIn LIONs (open networkers), Instagram "who they interact with," Facebook granular privacy, Twitter's three privacy modes.
- **Case study — "The Dinner That Gave All the Gold Away":** overhearing two strangers at dinner, Gray reconstructs names, relationships, home address and more purely from public Facebook data + property records + Street View — illustrating both the power of casual oversharing and the identity-theft/home-invasion risk.

### Chapter 7 · Phishing

Building a phishing campaign. The chapter is a full infrastructure walkthrough; the defensive takeaways are what matter here.

- **Architecture decisions** driven by scope: just measuring clicks (simple web server + logs) vs harvesting credentials (a convincing landing page) vs delivering malicious documents.
- **Spoofing vs squatting** — spoofing a real domain is easy to detect; **typo/domain squatting** (e.g. a `.co.uk` or `.us` variant of a `.com`, or a near-miss spelling) is lower-risk and more likely to clear filters.
- **A hardened VPS** (the book uses **DigitalOcean** "droplets") as disposable attack infrastructure: SSH key-pair auth, disable password login, a firewall (**ufw** + provider firewall) restricting access to tester/QA/target IP ranges, kept patched, Apache stopped when idle to avoid scans. Stand it up ≥2 weeks early (some mail filters reject domains <2 weeks old).
- **Email platform choices** and their spoofing/squatting support: **Dovecot** (IMAP/POP3 — squatting only), **Sendmail** (SMTP — spoof or squat), **cloud email** (Microsoft 365 / Google Workspace — squatting; often bypasses filters because Google/MS servers are trusted). Protocols: SMTP (25/587/465), IMAP (143/993), POP3 (110/995).
- **Domains:** a cheap landing-page domain (long subdomain hides it) + a better-TLD sending domain **with domain privacy** so you aren't linked to it.
- **Automation with Gophish** — an open-source phishing framework: landing pages, sending profiles, email templates (import a real email to mimic its style), campaigns, and built-in metrics. (Automated tools are convenient but can embed detectable signatures.)
- **Add-ons:** tracking pixels (1×1 images to measure opens — but opens are an over-hyped metric), **Let's Encrypt** HTTPS (padlock realism), URL shorteners (Bitly — but often stripped/blocked), and **SpoofCard** for call spoofing + background-noise injection (with heavy warnings about recording law).
- **Timing** — allow enough prep time; send during the impersonated person's plausible working hours.
- **Case study — "The \$25 Advanced Persistent Phish":** using a CEO-retirement event, a squatted `.us` domain, a cloned SurveyMonkey page, and quotes/lingo lifted from press releases, Gray breached a 150-person org for under \$25. **His own listed mitigations:** train users on suspicious context and shortened URLs; add an `[External]` tag to inbound mail (Proofpoint-style); teach URL evaluation; coordinate security/networking so warnings don't backfire; have a social-engineering incident-response plan.

### Chapter 8 · Cloning a Landing Page

How a believable landing page is built (so you can recognize the tells).

- A typical **three-page credential-harvest flow:** a fake login (captures username/password) → an "account recovery" page asking **password-reset questions** (mother's maiden name, first school, honeymoon location, etc.) → an error page. The forms **capture but don't validate** input, so anyone "logs in."
- **HTTrack** (a Linux CLI tool) clones real pages; the clone is hosted on the Chapter-7 Apache box.
- **Why defenders can catch it:** credentials passed via HTTP **GET** land in the server log in cleartext — which, if the org monitors its traffic, is an **alert opportunity** (seeing `password=` in cleartext is a tell that an attack is underway). Visual tells: missing/incorrect HTTPS padlock, a URL lacking the real domain, logos where the real site has none.
- Captured data is later extracted from logs (the book shows small Python regex parsers). Harvested passwords feed follow-on attacks like **password spraying** and **pass-the-hash**.

### Chapter 9 · Detection, Measurement, and Reporting

> This chapter straddles offense and defense; its metrics are exactly what a blue team should track.

- **Detection:** ethical SEers *want* to be detected. Agree stealth level with the client; vary attack difficulty so staff get a chance to spot and report you. Conditioning the org to detect/report is the real endgame.
- **Measurement — pick meaningful metrics, not vanity ones.** Opens alone are weak. The useful ones are *relational and time-based*:
  - **Open/Click report distance** — time from first open/click to first report (how much time the SOC had to react).
  - **Open/Click reporting ratios** — reports ÷ opens (or clicks): user engagement with reporting.
  - **Input ratio** — info submitted ÷ clicks; **Input report ratio** — info submitted ÷ reports.
  - **Validity ratio** — valid creds ÷ creds submitted (needs client password hashes).
  - **Compromised ratio** — users found in HIBP who submitted ÷ submitters.
  - **Open/Click corrective distance** — time to the corrective action.
  - **Vishing analogues** — answer report distance, answer reporting ratio, solicit ratio, solicit report ratio.
  - Basic stats: **ratios, median, mean, standard deviation** (≥30 data points for significance).
- **A "Streisand effect" war story:** an admin who tried to warn staff by forwarding the phish (without sinkholing the link) *tripled* the victim count — don't amplify.
- **Risk ratings:** qualitative (Critical/High/Medium/Low/Informational) is recommended over quantitative; or use OWASP Risk Rating / CVSS. Weigh likelihood × impact.
- **Reporting** — the actual deliverable. Call the client immediately if human life or critical systems are at risk; otherwise the report is the one official record (informal updates can contradict it in court). Write as you go; tell a *story* in active voice. Structure: background → executive summary (TL;DR, nontechnical) → major findings (Critical/High, each with what/how/outcome/how-to-test/how-to-fix) → OSINT (with evidence/screenshots) → social engineering section (per pretext, with metrics) → full findings → remediation & recommendations. Encrypt or even physically mail sensitive reports (e-discovery concerns). Have NDA'd reviewers check accuracy and prose. Never include actual captured passwords — provide a reset list out-of-band.

---

## Part III — Defending Against Social Engineering

> This is the part you specifically asked about. It's also the part that makes the whole book "ethical" rather than just an attack manual.

### Chapter 10 · Proactive Defense Techniques

**1. Awareness programs.** Generic advice ("look for the padlock, check spelling") is **no longer enough** against sophisticated attackers. Instead:
- Train on the *specific* threats your org is actually seeing (e.g. a current CFO-impersonation BEC wave).
- Train **at least quarterly**; monthly is more secure but can become a nuisance. Use recent real phishes as examples; dissect them on logic, language and technical grounds (why would the CFO in Thailand need \$45M sent to PayPal then texted to Belize?).
- "Security Thought of the Month" tied to the calendar (W-2 phishing in January, identity theft before holiday shopping).
- Teach the concrete steps: hover over links, forward suspicious mail to security, don't forward chain letters.

**2. Nonpunitive policy.** The #1 reason people don't report is fear/embarrassment. Make reporting safe (extra training, not firing). Firing is a last resort. Many SE firms contract so employees can't be fired over testing.

**3. Incentives — carefully.** Reward reporting of *clever/unique* phishes or passing simulations — **not** sheer quantity (that just makes people get themselves on more phishing lists; cf. the 2016 Wells Fargo fake-accounts incentive disaster). Cheap rewards: 15 minutes off, a \$10 gift card, a reserved parking spot, a prize drawing, free lunch.

**4. Running your own phishing campaigns** (internal vs outsourced; vendors named: **Proofpoint, Cofense, KnowBe4**). Budget and frequency drive the choice.

**5. Reputation / OSINT monitoring** (a.k.a. brand/dark-web monitoring) — periodically OSINT *yourself* to see what attackers see, then remove/monitor/deceive. Keep it scoped and ethical (don't spy on employees' private lives); **outsourcing** reduces bias and harassment/stalking risk. Monthly/quarterly cadence.

**6. Incident response** — the **SANS PICERL** process: **Preparation → Identification → Containment → Eradication → Recovery → Lessons Learned.** Triggers in an SE context: user self-reports, ransomware alerts, honeypot-email hits, spidering/anomalous log activity, filter alerts.
- **Responding to phishing:** expedite containment/eradication; pre-define user actions (log out/lock/power off/unplug/hibernate — depends on whether you'll do forensics); use one distinctive network-cable color so you can say "unplug the red cable"; collect the time, source address, open apps, anything unusual. **Laminate the steps at each desk.**
- **Responding to vishing:** no IDS/SIEM covers phone calls, so it relies on reporting. Users: hang up / ask to call back / extract info / (riskily) lie; then report time, number, questions asked, info given, caller's accent/mood/background noise.
- **Responding to OSINT collection:** hard to detect (Shodan/Censys/HIBP don't alert), but it co-occurs with detectable scanning; use CDN/web/app logs; block on excessive 404s, rate-limit spidering, block honey-page visitors.
- **Media handling:** enforce a media blackout except designated spokespeople; give everyone else a template "I'm not authorized to discuss this" line; involve PR.
- **How users report:** set up `phishing@`, `incidents@`, `cyber@` addresses — but if the mail system itself may be compromised, use out-of-band channels (face-to-face, phone, **Signal/Wickr/Wire**).
- **Technical containment:** collect the email + source IP, block senders, check who else was contacted, **VirusTotal** any attachment, hash it and hunt the network for matches, tune the SIEM, **sinkhole** malicious URLs/IPs, then feed it into threat intelligence.

### Chapter 11 · Technical Email Controls

The safety net that removes burden from users. **Crucial reframing:** SPF/DKIM/DMARC do **not** mainly stop *incoming* phishing — they protect **your reputation** by letting *other* domains detect someone spoofing *you*. They only work if the **recipient's** server is configured to check them.

- **The From fields:** `5322.From` (what the reader sees) vs `5321.MailFrom` (the actual sending service) — like the letterhead vs the envelope return address. DMARC "alignment" checks these match.
- **DKIM (Domain Keys Identified Mail)** — cryptographically signs parts of the email (incl. `5322.From`); public key in a DNS TXT record. RFCs 6376/8301/8463; use **rsa-sha256** (SHA-1 is broken), 2048-bit RSA minimum, optionally Ed25519. Implementation walkthrough on Google Workspace + cPanel DNS (watch the 255-char TXT limit and DNS concatenation for 2048-bit keys; propagation 24–72h).
- **SPF (Sender Policy Framework)** — DNS TXT list of hosts/IPs/domains allowed to send for you. Mechanisms `ip4, ip6, mx, a, include`; policies `+` pass, `?` neutral, `~` soft fail, `-` hard fail. RFC 7208. *Shortcoming:* it leaks your IP ranges and business relationships (MailChimp, Mailgun, Constant Contact, GoToMeeting…) to attackers.
- **DMARC** — ties SPF+DKIM together, adds **alignment** and **reporting** (RFC 7489; mandated for US federal agencies by DHS BOD 18-01). Record fields: `v, p` (none/quarantine/reject), `sp, pct, rua, ruf, fo, adkim, aspf`. **Roll it out safely:** start `p=none; pct=100`, review reports, then tighten to `quarantine` and raise enforcement gradually (use an alias for `rua`/`ruf` since OSINT collectors read them).
- **Limits to be honest with management about:** none of these encrypt mail or stop a *legitimately-sent* email from an already-compromised third party. A careful attacker can even configure SPF/DKIM on their *squatted* domain.
- **Transport encryption:** **Opportunistic TLS / STARTTLS** (falls back to plaintext; vulnerable to STRIPTLS/MITM), **Enforced TLS**, **DANE** (via DNSSEC), **MTA-STS**, and **TLS-RPT** reporting.
- **Email filtering** vendors/appliances/cloud (scan before you receive; but changing MX/DNS reveals the relationship via OSINT).
- **Other controls:** anti-malware/EDR, **File Integrity Monitoring (FIM)**, and **Data Loss Prevention (DLP)** — DLP also curbs the USB habit, reducing baiting risk. (Nods to Winn Schwartau's *Time Based Security*: build systems that contain abuse long enough to detect and respond.)

### Chapter 12 · Producing Threat Intelligence

Turning a defended-against attack into reusable intelligence — and verifying whether something is malicious.

- **AT&T Alien Labs OTX** (formerly AlienVault Open Threat Exchange) — a free intel-sharing platform. A **"pulse"** = a set of **indicators of compromise (IOCs)** for an attack. Integrates with SIEMs (USM/OSSIM), Suricata, Zeek/Bro, TAXII; APIs in Java/Python/Go; search via YARA/STIX/TAXII.
- **Analyze the email source** (in **Thunderbird** → View Source, or Gmail → Show original) to see the *real* vs spoofed sender and source IP. When building a pulse, **exclude** your own mail-server IPs and reputable providers (Microsoft/Google/GoDaddy addresses, private RFC-1918 IPs) to avoid false-positive floods.
- **IOC types OTX accepts:** IPv4/IPv6, domain, hostname, email, URL, URI, file hashes (MD5/SHA-1/SHA-256), PEHASH, IMPHASH, CIDR, file path, MUTEX, CVE, YARA.
- **Detonating safely:** analyze suspicious links/files only in an isolated VM on a separate segment, with malware protection, firewall, VPN, and optionally Tor/Brave. **Burp Suite** (web proxy, free Community Edition) to intercept and inspect/drop the site's requests and redirects (the book's example reveals a fake PayPal page on an `.es` domain).
- **File analysis:** hash with `md5sum`/`sha1sum`/`sha256sum`/`sha512sum`; compare against known-bad; note polymorphic malware changes its own hash.
- **Verification resources:** **VirusTotal** (60+ AV engines, file/URL/IP/domain/hash), **WHOIS** (registration country, ASN, domain age — young domains + young name servers warrant suspicion; Cloudflare ASN ≈ probably not malicious), **PhishTank** (OpenDNS; search/report by domain/URL/ASN), **ThreatCrowd** (visual relationship graphs), and **ThreatMiner** (single-pane aggregator pulling RiskIQ, PassiveTotal, VirusTotal, DomainTools, ThreatCrowd, OTX, SecurityTrails, Robtex; also APT Notes).
- **Bottom line:** threat intel is more than vendor feeds ("snake oil" vs legitimate) — produce your own from your own incidents and share it.

---

## Appendices

- **A · Scoping Worksheet** — a checklist to run the client scoping meeting (operations requested, timeline, budgeted hours/rate, legal/insurance checks, sizing, pretext constraints, source IPs, blackout periods, start/end dates).
- **B · Reporting Template** — a full SE/OSINT report skeleton: intro, executive summary (with BOLD risk level), SOW, scope (in/out), completion date, location, "About the Company," tools & methodologies, metrics (the phishing/vishing formulas), a findings severity key, per-finding structure (Discussion/Problem/Validation/Potential Outcomes/Mitigation), recommendations, and discovered assets.
- **C · Information-Gathering Worksheet** — a recon roadmap/vishing guide across Physical (fences, gates, guards, dumpster access, badges, CCTV on Shodan), Technical (domains, subdomains, webmail/VPN portals, tech from career sites, CVEs, cloud providers, SPF/DKIM/DMARC), Company (email syntax, execs, PR staff, dress code), Vendors (cloud, AV, HVAC, dumpsters, elevators — all pretext fodder), and People OSINT.
- **D · Pretexting Samples** — three ready pretext scripts Gray has used: "Confused Employee" (calling HR about food service), "IT Inventory" (asset audit extracting OS/AV/browser/badge details), and "Transparency Survey." All route the target toward a phishing site and exit with an "urgent" excuse. *(These are the actual social-engineering scripts; use only within an authorized engagement.)*
- **E · Exercises to Improve Your Social Engineering** — ice-breaking/confidence drills: help a stranger then prompt for "flags" (phrasing "what was your mom's name before she married?" to bypass the mental maiden-name firewall), improv, standup comedy, public speaking/Toastmasters, consensual OSINT on friends/family, and competing in **CTFs** (SEVillage/DEF CON via Chris Hadnagy, Recon Village, Chris Silvers' OSINT CTFs, Trace Labs Search Party).

---

## What it's actually used for (legitimate uses)

The techniques in this book are dual-use; Gray's point is to apply them on the **defensive/authorized** side:

1. **Authorized penetration tests & red-team engagements** — simulating real adversaries (spear phishing, vishing, baiting, physical/on-site, OSINT) under a signed SOW to find exploitable human and process gaps.
2. **Security-awareness programs** — using real, tailored phishing simulations and findings to train staff on the threats they actually face.
3. **Blue-team / SOC readiness** — measuring detection and response times, tuning SIEM/filters, and rehearsing incident response (PICERL) for social-engineering incidents.
4. **Reputation / brand / attack-surface monitoring** — OSINT'ing your own org to find and remove data attackers would use.
5. **Threat-intelligence production** — turning observed phishing into shareable IOCs/pulses to help yourself and the community.
6. **Investigations & OSINT work** — missing-persons CTFs (Trace Labs), fraud/abuse investigations, due diligence, journalism — with court-admissibility practices (Hunchly, chain of custody).
7. **Compliance** — meeting testing/awareness requirements (and email-authentication mandates like DMARC).
8. **Personal/professional skill-building** — competing in SE/OSINT CTFs and practicing the soft skills (improv, public speaking) the discipline depends on.

---

## How to defend yourself — consolidated

A single checklist drawn from Parts II and III, split into personal and organizational defenses.

### As an individual

- **Shrink your OSINT footprint.** Assume anything public — LinkedIn tech details, Instagram desk/badge photos, geotags, over-detailed posts — can be weaponized. Tighten privacy settings; strip or avoid EXIF/GPS in photos; be vague about employer specifics.
- **Treat "security questions" as passwords.** Mother's maiden name, first school, pet, honeymoon spot are all guessable from social media or elicited in conversation. Use fake/randomized answers stored in a password manager.
- **Don't reuse passwords.** Use a **password manager** and unique passwords; check yourself on **Have I Been Pwned**; it limits password-spraying and credential-stuffing from breaches.
- **Turn on MFA everywhere** — it blunts credential harvesting even when a password leaks.
- **Slow down on urgency/authority/scarcity.** Those are the exact persuasion levers attackers pull. A "CEO/CFO, act now, keep it quiet, wire the money" message is a red flag by design.
- **Verify out-of-band.** Hover links; check the real domain (watch for squatting/typo domains and look-alike TLDs); for any money/credential/sensitive request, confirm via a *known* phone number or in person — not the contact details in the message.
- **On the phone (vishing):** you can hang up and call back on an official number; never give passwords, maiden-name answers, or tech details to an unsolicited caller.
- **Be wary of physical bait** — don't plug in found USB drives; be cautious with unexpected QR codes.
- **Don't overshare in public** — the "dinner" case study shows how fast casual talk + public records rebuild your identity.

### As an organization

- **Layer defenses (defense in depth).** No single control is enough; combine people + technical controls.
- **Technical email controls:** implement **SPF, DKIM, DMARC** (roll DMARC from `p=none` to enforcement gradually) to protect your domain's reputation; add an **`[External]`** tag to inbound mail; deploy **email filtering** (Proofpoint/Mimecast/etc.), transport encryption (TLS/MTA-STS/DANE), anti-malware/EDR, **FIM**, and **DLP** (which also reduces USB/baiting risk).
- **Awareness training** that's specific, recent, and at least quarterly; teach link-hovering, URL evaluation, and exactly how/where to report — but don't make users the only line of defense.
- **Nonpunitive reporting culture + smart incentives.** Reward reporting (especially clever catches), never punish honest victims; reward quality, not quantity (remember Wells Fargo).
- **Set up reporting channels** (`phishing@`, out-of-band options like Signal/Wickr/Wire if mail may be compromised) and make the first actions trivially clear (laminated desk cards; "unplug the red cable").
- **Have a social-engineering incident-response plan** (SANS PICERL): identify, contain (sinkhole URLs/IPs, block senders, isolate hosts, force resets), eradicate, recover, and capture lessons learned. Don't let a warning email amplify the attack (the Streisand effect).
- **Monitor your own exposure** — periodic, scoped OSINT/reputation monitoring (ideally outsourced); minimize what careers pages, job posts and filings reveal.
- **Produce and consume threat intelligence** — turn incidents into IOCs/pulses (OTX), verify with VirusTotal/WHOIS/PhishTank/ThreatMiner, and share.
- **Measure what matters** — report distances and reporting ratios, not just opens; low dwell/detection time is the goal.
- **Media & PR discipline** during incidents; designated spokespeople only.
- **Get the legal/contract basics right** if you hire testers: written authorization, clear SOW with in/out scope, E&O insurance, recording/spoofing law compliance, and no-fire clauses for tested employees.

---

## Quick reference: the psychology

| Lever | How attackers use it | Defensive tell |
|-------|----------------------|----------------|
| **Authority** | "I'm acting for the CEO/CISO/law" | Verify via known channel; authority ≠ legitimacy |
| **Likability** | Compliments, charm | Charm doesn't earn access |
| **Urgency / Scarcity** | "Act in 5 minutes or lose out" | Artificial deadlines = slow down |
| **Commitment / Consistency** | "I always look out for my clients…" | Consistency claims aren't proof |
| **Social Proof** | "Everyone in your role does this" | Verify independently |
| **Reciprocity** | Do you a favor, then ask one back | A favor doesn't obligate you to overshare |
| **Sympathy / Empathy** | Shared (often fake) hardship to build rapport | Emotional rapport ≠ trustworthiness |

---

## References, tools, standards & sources cited in the book

> The book has no formal bibliography; these are the works, tools, standards, laws, organizations, people and sites it cites. (Both PDFs reference the same set.) Several book-specific resource URLs use the author's `seosint.xyz` domains.

### Books & publications referenced
- Robert B. Cialdini — *Influence: The Psychology of Persuasion* (Harper, 1983) — the six principles.
- Chris Sanders — *Practical Packet Analysis* (No Starch Press, 2017) — report-as-storytelling philosophy.
- Winn Schwartau — *Time Based Security* (Impact Press/Interpact, 1999) — contain-detect-respond timing.
- Symantec **Internet Security Threat Report (ISTR)** — phishing/spear-phishing statistics.
- ACLU report (Jay Stanley, 2012) — big data / predictive policing caution.
- Mike Felch (Black Hills Information Security) — "How to Purge Google and Start Over" (parts 1 & 2) blog posts.
- John Carl Villanueva — "SMTP vs IMAP vs POP3" (jscape.com) — mail protocol primer.
- Cybrary — "Summarizing the Five Phases of Penetration Testing."
- Investopedia — guide to SEC forms.
- Brent White & Tim Roberts — Proxmark/RFID-cloning cheat sheet (wehackpeople.wordpress.com).

### People named
Joe Gray (author); Ken Pyle (technical reviewer); Robert Cialdini; Troy Hunt (HIBP); Tim Tomes/@LaNMaSteR53 (Recon-ng); Christian Martorella (theHarvester); Justin Nordine (OSINT Framework); Micah Hoffman & Chris Poulter (WhatsMyName / OSINT Combine); tch1001 (Pwdlogy); Justin Seitz (Hunchly); John Matherly (Shodan); Chris Sanders; Winn Schwartau; Chris Hadnagy (SEVillage); Chris Silvers (OSINT CTFs); Mike Felch; Brent White & Tim Roberts.

### Tools & platforms
- **Operating systems / distros:** Kali Linux (Offensive Security), Trace Labs OSINT VM, Ubuntu, Buscador.
- **OSINT frameworks/tools:** Recon-ng, theHarvester, OSINT Framework, SpiderFoot, Maltego, Metagoofil, Ghost Phisher, Social-Engineer Toolkit (SET), Metasploit.
- **Company/people intel:** Crunchbase, WHOIS/DomainTools, BuiltWith, Wappalyzer, Shodan, Hunter, Sherlock, WhatsMyName, Pwdlogy, Have I Been Pwned, WiGLE.net, SEC EDGAR, Bloomberg.
- **Image/metadata:** ExifTool, Jeffrey's Image Metadata Viewer.
- **Documentation/evidence:** Hunchly.
- **Phishing infrastructure:** DigitalOcean (droplets), Apache, Gophish, King Phisher, HTTrack, Let's Encrypt/Certbot (ISRG), Bitly, SpoofCard, PuTTY/PuTTYgen, WinSCP, Termius, Cyberduck, iTerm2, ufw.
- **Email services/tech:** Dovecot, Sendmail, Microsoft 365, Google Workspace/Gmail, Exchange, Proofpoint, Mimecast, MailChimp, Mailgun, Constant Contact; registrars/hosts Namecheap, Bluehost, SiteGround, GoDaddy.
- **Badge/physical:** Proxmark; Hak5 Rubber Ducky.
- **Threat intel / analysis:** AT&T Alien Labs OTX (AlienVault), VirusTotal, PhishTank (OpenDNS), ThreatCrowd, ThreatMiner, Burp Suite (PortSwigger), Thunderbird, Suricata, Zeek/Bro, YARA, STIX, TAXII, AT&T USM/OSSIM, RiskIQ, PassiveTotal, SecurityTrails, Robtex; Tor/Brave.
- **Phishing-simulation vendors:** Proofpoint, Cofense, KnowBe4.
- **Risk methodologies:** OWASP Risk Rating Methodology; Common Vulnerability Scoring System (CVSS); Common Vulnerabilities and Exposures (CVE); Exploit-DB.

### Standards & RFCs
- **DKIM** — RFC 6376, RFC 8301, RFC 8463.
- **SPF** — RFC 7208.
- **DMARC** — RFC 7489 (updates RFC 8553, RFC 8616); DHS **BOD 18-01**.
- **Mail protocols** — SMTP (RFC 5321), IMAP (RFC 3501), POP3 (RFC 1939).
- **WHOIS** — RFC 9312.
- **Transport/auth** — STARTTLS / Opportunistic TLS, Enforced TLS, DNSSEC + **DANE**, **MTA-STS**, **TLS-RPT**, HSTS.
- Incident response — **SANS PICERL**.
- Attack lifecycle — reconnaissance, scanning/enumeration, gaining access, maintaining access, clearing tracks, reporting.

### Laws, regulations & bodies
- **GDPR** (EU, in force 25 May 2018) and the "right to be forgotten."
- **DMCA** (Digital Millennium Copyright Act).
- US state **call-recording** laws (one-party vs two-party consent).
- **ICANN** (WHOIS governance); **SEC** (EDGAR; 10-K/10-Q/8-K); **ISACs** (Information Sharing and Analysis Centers); **SANS Institute**; **ISRG** (Let's Encrypt).
- Insurance: **E&O / professional indemnity (PII) / professional liability (PLI)**.

### Author's companion resources (as cited)
- API-key tutorials & book resources: `theosintion.com/practical-social-engineering/`
- Cloned-page source/parsers: `sm-phish.seosint.xyz`
- Email-security tutorials: `email-security.seosint.xyz`
- Threat-intel / sample files: `cti.seosint.xyz`
- Trace Labs OSINT VM: `tracelabs.org/trace-labs-osint-vm/`
- Author's OSINT/SE Discord (as listed in the book).

### Case studies & real events referenced
- Kate Middleton hospital hoax call (2012) — SE taken too far.
- Coalfire pentesters arrested, Dallas County Courthouse, Iowa (2019) — scoping failure.
- Wells Fargo fake-accounts scandal (2016) — incentives gone wrong.
- DerbyCon **SECTF** win (2017) — why OSINT matters.
- "The \$25 Advanced Persistent Phish" — the author's own low-cost breach.
- The CWI Amsterdam/Google **SHA-1 collision** — why DKIM dropped SHA-1.
- Equifax / US OPM breaches — examples of "Critical" risk.
- Ashley Madison breach — HIBP domain-verification example.

---

*Summary prepared from both supplied PDFs of Joe Gray's* Practical Social Engineering: A Primer for the Ethical Hacker *(No Starch Press). Paraphrased for study; consult the book itself for the full walkthroughs, figures, screenshots and exact commands. Everything here is intended for authorized, legal, defensive use.*

---

<div align="center">

**Author / Gresa Hisa**

</div>
