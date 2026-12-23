# ANONYMOUS ACCESS AND SECURE SUBMISSION — FIELD MANUAL

**Purpose:** Researching onion services professionally, and passing sensitive material to a trusted recipient, without linking either activity to your identity.
**Handling:** Keep this off devices tied to your identity. Read it on the clean system or on paper.

Companion documents: **privacy-and-anonymity-tools.md** (tool reference), **home-security-in-depth.md** (document handling and destruction, Part IV).

**Scope.** Lawful anonymous research and the protected passing of information. This manual does not cover buying or selling anything, accessing illegal content, defeating an organisation's monitoring systems, or hiding from a lawful investigation. Laws differ by country. **Get legal advice before passing on material obtained through work or a contract, and before downloading data that may be stolen.**

**Markers**

| Marker | Meaning |
|---|---|
| **[MUST]** | Non-negotiable. Skipping it is how people get identified. |
| **[SHOULD]** | Strongly recommended. |
| **[RISK]** | Common mistake. Read twice. |

Labels in Tails and Tor Browser change slightly between versions. If a label differs from this manual, look for the closest match. Never "click through" a setting you don't understand.

---

## Contents

**Part I: Foundations**
0. [Situation](#0-situation)
1. [How People Actually Get Identified](#1-how-people-actually-get-identified)
2. [Threat Model](#2-threat-model)
3. [Core Rules](#3-core-rules)
4. [Separation](#4-separation)

**Part II: The System**
5. [Operating Environment](#5-operating-environment)
6. [Tails: Every Screen and Setting](#6-tails-every-screen-and-setting)
7. [Tor Browser: Every Setting and Prompt](#7-tor-browser-every-setting-and-prompt)
8. [Window Size and Fingerprinting](#8-window-size-and-fingerprinting)
9. [Network](#9-network)
10. [Finding and Verifying Onion Addresses](#10-finding-and-verifying-onion-addresses)

**Part III: Professional Research**
11. [Before You Start a Case](#11-before-you-start-a-case)
12. [Research Setups](#12-research-setups)
13. [Typical Research Tasks](#13-typical-research-tasks)
14. [Passive and Active Research](#14-passive-and-active-research)
15. [Evidence Capture](#15-evidence-capture)
16. [Handling Downloaded Material](#16-handling-downloaded-material)
17. [Team Rules and Wellbeing](#17-team-rules-and-wellbeing)

**Part IV: Material and Submission**
18. [Behaviour, Language and Timing](#18-behaviour-language-and-timing)
19. [Files: Metadata and Hidden Markers](#19-files-metadata-and-hidden-markers)
20. [Access Records You Cannot Erase](#20-access-records-you-cannot-erase)
21. [Submission Channels Compared](#21-submission-channels-compared)
22. [Using an Onion Submission System](#22-using-an-onion-submission-system)
23. [Receiving Material Safely](#23-receiving-material-safely)

**Part V: Risks, Law, Procedures**
24. [Hazards on Onion Sites](#24-hazards-on-onion-sites)
25. [Phones](#25-phones)
26. [Legal Landscape](#26-legal-landscape)
27. [Lessons From Real Cases](#27-lessons-from-real-cases)
28. [Common Mistakes](#28-common-mistakes)
29. [Procedures](#29-procedures)
30. [Forms](#30-forms)
31. [Resources](#31-resources)
32. [Pocket Card](#32-pocket-card)

---

# PART I: FOUNDATIONS

## 0. Situation

- **Tails 7.x** (based on Debian 13) is the current amnesic system. Since **Tails 7.6** (March 2026), the Tor connection assistant connects automatically and, if Tor is blocked, offers a bridge suited to your region. KeePassXC was replaced by GNOME Secrets, which still opens KeePassXC databases ([AlternativeTo](https://alternativeto.net/news/2026/3/tails-7-6-adds-automatic-tor-bridges-replaces-keepassxc-with-gnome-secrets-and-more)). Emergency point releases follow Tor Browser security fixes. **Update immediately.**
- **Tor Browser 15.x** is current. Since 13.5 (2024), letterboxing has its own settings section, including an option to reuse the last window size (Section 8), and bridges are managed as cards with a "Find more bridges" section ([Tor Project](https://blog.torproject.org/new-release-tor-browser-135/)).
- **SecureDrop:** the recipient-side workstation left its pilot stage in 2025, and a rewritten recipient app was due after an audit in early 2026. A new end-to-end encrypted protocol is in development with ETH Zurich. **Nothing changes yet for submitters**: Tor Browser plus a verified onion address ([Freedom of the Press Foundation](https://freedom.press/tech/news/securedrop-looking-back-at-2025/)).
- **Timing analysis is real.** Reported in 2024: German police identified a Tor user in 2019–2021 through long-term relay monitoring and timing analysis. The Tor Project said outdated software lacking newer protections appeared to be involved ([SecurityWeek](https://www.securityweek.com/tor-responds-to-reports-of-german-police-deanonymizing-users/amp/)). **Keep software current, keep sessions short.**
- **Switzerland** still has no specific private-sector law protecting people who report wrongdoing. Parliament rejected the proposal on 5 March 2020 ([MME](https://mme.ch/en/magazine/articles/after-the-failed-whistleblowing-proposal-what-now)). See Section 26.

---

## 1. How People Actually Get Identified

**Tor is rarely what fails.** People are identified through the things around it.

| Route | What happens | Countermeasure |
|---|---|---|
| **Access logs** | The organisation checks who opened, printed, downloaded or copied the material. A small pool of people means you. | Section 20. Legal advice. |
| **The material itself** | Metadata, printer dots, uniquely marked copies, revealing screenshots | Section 19 |
| **Telling someone** | A friend, partner or online contact talks or reports you | Tell no one |
| **Identity bleed** | A personal login, a reused username or a personal email in the session | Section 4 |
| **Device** | A work device, a managed device, a personal phone nearby | Sections 4, 5 |
| **Network** | One of very few Tor users on a monitored network at that moment | Never use institutional networks. Bridges (Section 9). |
| **Browser fingerprint** | A maximised window, changed settings, add-ons, zoom, fonts | Sections 7, 8 |
| **Behaviour and timing** | Writing style, unusual timing, interest afterwards | Section 18 |
| **Outdated software** | Known weaknesses exploited | Update before every session |

---

## 2. Threat Model

| Observer | Can see | Can't see (with correct use) |
|---|---|---|
| ISP / network owner | That you connect to Tor (or a bridge, which is harder to spot) | Which sites you visit |
| Employer / school network | Tor use on their network; everything on their devices | Nothing, if you never use their network or devices. **So never do.** |
| Onion site operator | Your behaviour on the site, anything typed or uploaded, your browser fingerprint | Your IP address |
| Malicious website | Browser exploits if JavaScript is on; files you open while online | Your IP, with correct settings and offline file handling |
| Recipient of your material | What you send and how you write | Who you are, unless you or the material tell them |
| Adversary watching both ends | Possible timing correlation | Content |
| People around you | Your screen, behaviour, routine changes | Nothing, if you work alone and say nothing |
| Later investigation | Access logs, print logs, phone location, CCTV | Tor activity, if properly separated |

---

## 3. Core Rules

1. **[MUST]** Never use a device, account or network belonging to an employer, school or client for personal anonymous activity. For professional research, use the dedicated setup your organisation approved (Section 12).
2. **[MUST]** Tell no one outside the people who need to know.
3. **[MUST]** Never mix identities.
4. **[MUST]** Never maximise or full-screen Tor Browser (Section 8).
5. **[MUST]** Security level **Safest** unless a verified site requires otherwise (Section 7).
6. **[MUST]** Assume every file carries hidden information until cleaned.
7. **[MUST]** Assume access to source material was logged.
8. **[MUST]** Update Tails and Tor Browser before every session.
9. **[SHOULD]** Short sessions, one task per session.
10. **[SHOULD]** Legal advice before passing on work material or downloading data that may be stolen.

---

## 4. Separation

| Layer | Separated means | Common failure |
|---|---|---|
| Identity | No real name, personal email, phone, username or password | Reused username or password pattern |
| Device | Tails, or a dedicated research machine | Personal laptop with accounts logged in; work laptop for personal matters |
| Network | Not an institutional network (personal matters); Tor always on | University or office Wi-Fi |
| Place | Somewhere normal for you, without unusual cameras | An unusual place, caught on camera |
| Phone | Left behind or off, far away | Phone in pocket records location |
| Time | Not tied to obvious personal triggers | Acting minutes after accessing material |
| Language | Neutral writing | Typical phrases and formatting |
| Case | One case per session (professional) | Two investigations in one browser session |

---

# PART II: THE SYSTEM

## 5. Operating Environment

| Environment | Strength | Weakness | Use for |
|---|---|---|---|
| **Tails** (USB) | All traffic through Tor. No trace on the computer. Forgets everything at shutdown unless saved to Persistent Storage. | Hardware and firmware must be trustworthy | **Standard for sensitive work** |
| **Qubes OS + Whonix** | Strong isolation, persistent, separate VM per case | Complex, compatible hardware needed | Ongoing professional research |
| **Whonix** (VMs on a host) | Tor isolation in a VM | Host compromise defeats it | Advanced users on a clean host |
| **Tor Browser on daily system** | Easy | Surrounded by your accounts and files; malware defeats Tor | Casual research only |
| **Tor on a phone** | Convenient | Identity and location device (Section 25) | Low-risk browsing only |

### Tails installation [MUST]
1. Download only from **tails.net** and use the official verification step.
2. USB stick of at least 8 GB used **only** for Tails. Label it neutrally or not at all.
3. Boot on a computer that is **not owned or managed by anyone else**. For professional research: a dedicated laptop (Section 12).
4. Remove or cover the webcam. Bluetooth off. No personal USB devices plugged in.

### Hardware notes
- A computer with management software, remote-support tools or an asset tag is **not clean**, even off-network.
- Prefer a laptop with no personal history at all.

---

## 6. Tails: Every Screen and Setting

### 6.1 Welcome Screen
The Welcome Screen appears every time Tails starts. Decisions here apply to the whole session.

| Setting | What it does | Recommendation |
|---|---|---|
| **Language** | Interface language; also affects Tor Browser's language | English gives the largest crowd. Use your own language only if you need it. Tor Browser can still request English pages (Section 7.5). |
| **Keyboard layout** | Your physical keyboard | Match your keyboard. Not visible to websites with JavaScript disabled. |
| **Formats** | Date, number, currency formats | Leave at default for the language |
| **Persistent Storage** | Unlock with passphrase, or continue without | Unlock **only** if this session needs saved data (Section 6.3) |

**Additional Settings** (the **+** button):

| Setting | Default | Recommendation |
|---|---|---|
| **Administration Password** | Disabled | **Leave disabled.** It gives admin rights for this session. Only needed to install software or change system settings. |
| **MAC Address Anonymization** | On | **Leave on.** Your network card's hardware address is randomised. Turn off only if a network refuses random addresses, and know that the network then logs your real hardware address. |
| **Offline Mode** | Off | **Turn on** for sessions that only process files (Section 19). Nothing can leak if there is no network. |
| **Unsafe Browser** | Disabled | **Leave disabled.** Enable only to sign in to a Wi-Fi captive portal, then close it. It does **not** use Tor. |

### 6.2 Tor Connection assistant
After connecting to a network, Tails asks how to connect to Tor.

| Option | What it does | Use when |
|---|---|---|
| **Connect to Tor automatically** | Tries public relays first, then built-in default bridges, then asks you for a custom bridge. **Syncs the clock** by contacting a captive-portal detection service **outside Tor**. | Public Wi-Fi, or places where many people use Tor |
| **Hide from your local network that you're connecting to Tor** | Connects only through a bridge you configure. No clock sync outside Tor (you may have to set the clock manually). Doesn't detect captive portals automatically. | Tor use could look suspicious to whoever monitors the connection |

**Bridges in hiding mode**
- Only **obfs4** bridges currently hide Tor use in Tails. Default bridges aren't available in hiding mode.
- **Where to get them:**
  - The CAPTCHA at bridges.torproject.org, **ideally from a different network** than the one you'll hide on. **[SHOULD]**
  - An empty email to bridges@torproject.org from a Gmail or Riseup address. **[RISK]** Never from an account tied to you.
  - The Tor Project's Telegram bot. **[RISK]** Telegram is tied to a phone number. Avoid for sensitive use.
- To reuse a working bridge, enable the **Tor Bridge** feature of Persistent Storage.

**Clock:** Tor needs a correct clock. If connection fails in hiding mode, check the time and time zone first.

**Captive portals** (hotel and café Wi-Fi sign-in pages): enable the Unsafe Browser only for the sign-in, then close it. Don't type anything else into it.

### 6.3 Persistent Storage
An encrypted area on the Tails stick that survives shutdown. **Everything saved there is evidence if the stick is seized and unlocked.**

| Feature | Saves | Recommendation |
|---|---|---|
| **Persistent Folder** | Your files | **On** for professional research (case files, evidence) |
| **Tor Bridge** | Last working bridge | On if you use hiding mode |
| **Tor Browser Bookmarks** | Verified onion addresses | On. Bookmark only verified addresses. |
| **Welcome Screen** | Language, keyboard, additional settings | Optional |
| **Network Connections** | Wi-Fi names and passwords | **[RISK] Off.** It records every network you used, which reveals places. |
| **Additional Software** | Extra packages installed each start | Off unless essential |
| **GnuPG, Thunderbird, Electrum, SSH, Dotfiles** | App data | Off unless the case requires it |

- **Passphrase:** at least 6 random words. Never reused anywhere.
- **Personal sessions:** prefer **no** Persistent Storage at all.
- **Separate sticks** for separate purposes (personal vs professional, or one per major case).

### 6.4 Inside the session
- **Password manager:** GNOME Secrets (KeePassXC still available) in the Persistent Folder for research identities.
- **Screenshots** save to the Pictures folder, which is **erased at shutdown**. Move evidence to the Persistent Folder immediately (Section 15).
- **Metadata Cleaner** is in the Applications menu (Section 19).
- **Unlock VeraCrypt Volumes** and **Disks** handle encrypted USB drives for transfers (Section 16).
- **Shut down** with the system menu or by pulling the stick. Tails wipes memory on shutdown.

---

## 7. Tor Browser: Every Setting and Prompt

### 7.1 Connect screen (Tor Browser on any system)

| Element | What it does | Recommendation |
|---|---|---|
| **Connect** | Connects with current settings | Use after checking settings |
| **Always connect automatically / Quickstart** | Reconnects with the previous settings at every start | **Off** if you move between networks or sometimes need bridges. Decide each time. |
| **Configure Connection** | Opens connection settings | Use when Tor is blocked or would stand out |
| **Connection Assist** | Detects blocking and suggests bridges for your region | Accept its suggestion only if you understand which bridge type it picks |

### 7.2 Connection settings

**Bridges**

| Option | What it does | Notes |
|---|---|---|
| **Select a built-in bridge** | Bridges shipped with Tor Browser | Easy, but built-in bridges are publicly known and more likely to be blocked |
| **Request bridges** (from the Tor Project) | Solve a CAPTCHA, receive private bridges | Better than built-in |
| **Add a bridge manually** | Paste bridge lines you got elsewhere | From a trusted source only |
| **Find more bridges** | Website, email, Telegram | Same [RISK] notes as Section 6.2 |

**Bridge types**

| Type | How it works | Strength | Weakness |
|---|---|---|---|
| **obfs4** | Scrambles traffic so it doesn't look like Tor | Hides Tor use. Good speed. | Can be blocked by advanced censors |
| **Snowflake** | Routes through short-lived volunteer proxies | Works under heavy censorship | Slower, less stable |
| **WebTunnel** | Looks like normal HTTPS web traffic | Hard to distinguish from normal browsing | Fewer available |
| **meek** | Hides behind a large cloud provider | Works almost everywhere | Very slow. Last resort. |

**Advanced**
- **Proxy:** only if your network forces a proxy. Otherwise leave it off.
- **Firewall ports option** ("only allows connections to certain ports"): only if your network blocks everything except web ports.
- **Test internet connection:** checks your connection outside Tor. Harmless.
- **Tor logs:** **don't paste them publicly.** They can contain bridge addresses and timing.

### 7.3 Security Level
Open it with the **shield icon** in the toolbar or in Settings, under Privacy & Security.

| Level | What it disables | Use |
|---|---|---|
| **Standard** | Nothing beyond Tor Browser defaults | **Never** for sensitive work |
| **Safer** | JavaScript on **non-HTTPS** sites. Some fonts and math symbols. Audio/video click-to-play. | **[RISK]** Onion sites count as secure, so **JavaScript still runs on onion sites** at this level. |
| **Safest** | JavaScript on **all** sites. Some fonts, icons, math symbols and images. Audio/video click-to-play. | **Default for all onion research and submission** |

- Some verified platforms need JavaScript (several submission platforms do). Lower the level **only for that verified site**, finish the task, then **set Safest again immediately**. Don't browse anything else at the lower level.
- **Never** change security level mid-session on an unknown site to "make it work".

### 7.4 Settings (General / Privacy & Security)

| Setting | Recommendation | Why |
|---|---|---|
| **Onion Services: Prioritize .onion sites when known** | **Always** | Uses the onion version of sites that offer one: end-to-end inside Tor |
| **HTTPS-Only Mode** | **On** (default) | Prevents unencrypted connections on normal websites |
| **Letterboxing: reuse / remember last window size** | **Off** | A remembered custom size is a fingerprint (Section 8) |
| **Letterboxing: content alignment** | Any | Cosmetic only |
| **Language / "Request English versions of web pages for enhanced privacy"** | **Yes** unless you need local-language pages | English is what most Tor users send |
| **Saved logins and passwords** | **Never save** | Use GNOME Secrets in Tails instead (Section 6.4) |
| **Permissions** (location, camera, microphone, notifications) | **Block all** | Each is a leak or fingerprint |
| **Search engine** | Default (DuckDuckGo), onion version preferred | Changing it adds uniqueness |
| **History / private browsing** | **Leave as is** (Tor Browser is always private) | Changing it breaks protections |
| **Fonts, colours, zoom** | **Leave defaults** | Every change is a fingerprint |
| **Add-ons / extensions** | **None** | Makes you unique, and can leak |
| **about:config** | **Don't touch** | Easy to break anonymity silently |

### 7.5 Prompts and the correct answer

| Prompt | Answer |
|---|---|
| **"Would you like to request English language versions of web pages for enhanced privacy?"** | **Yes** |
| **".onion available"** (badge in the address bar) | Click it, or set **Prioritize .onion: Always** |
| **Download warning** ("Some types of files can cause applications to connect to the Internet without using Tor… only open downloaded files while offline") | **Save, don't open.** Open only offline (Offline Mode in Tails) or through Dangerzone on an isolated machine. |
| **"Open with external application?"** (mail, torrent, chat links) | **Cancel** |
| **Location / camera / microphone / notification request** | **Block** |
| **"Save login for this site?"** | **Never** |
| **"Tor Browser will close all windows and tabs…"** (New Identity) | **Confirm**. Save evidence first (Section 15). |
| **Update available** | **Update now** and restart before continuing |
| **Window-size or maximise warning** | Restore the window to default (Section 8) |
| **Site asks you to lower security or enable JavaScript** | **No**, unless it's a verified site that you deliberately decided to trust for one task (Section 7.3) |

### 7.6 New Identity vs New Tor Circuit

| Action | Shortcut | Effect | When |
|---|---|---|---|
| **New Tor Circuit for this Site** | Ctrl+Shift+L | New route for the current site only. Session and tabs stay. | Site slow or not loading |
| **New Identity** | Ctrl+Shift+U | Closes everything, clears cookies and state, new circuits | **Between unrelated tasks or cases**, after logging out of a research identity |

### 7.7 Circuit display
Click the icon left of the address bar to see the Tor circuit. For onion sites it shows the onion relays. You don't need to check it routinely. It's useful when a site behaves oddly or to confirm you're on the onion version.

---

## 8. Window Size and Fingerprinting

### Why maximising is a rookie mistake
Websites can measure the size of the area where they're displayed. On a normal browser, that size depends on your **screen resolution**, your **operating system's taskbar and window borders**, and **how you sized the window**. Combined with a few other details, it makes you stand out from other Tor users, and it stays the same across sites and sessions.

Tor Browser defends against this with **letterboxing**: it adds grey margins around the page so websites only see one of a small set of standard sizes. Thousands of users share each size. **That crowd is your protection.**

**Maximising, going full-screen or dragging the window to a custom shape** works against that. The size you send gets closer to your real screen, fewer people share it, and you become easier to recognise and link across visits.

### Rules [MUST]
- **Never maximise.** Leave the window at the size Tor Browser opens with. The grey margins are normal and protective.
- **Never use full-screen** (F11), including **full-screen video**. Full-screen mode reveals your screen size directly.
- **Don't drag the window edges** to resize. If you did, close Tor Browser and reopen it. Or use **New Identity**, which also resets state.
- **Keep the "remember last window size" letterboxing option off.**
- **Zoom stays at 100%** (Ctrl+0 resets). Zoom level can be detected.
- **One monitor** for Tor Browser. Moving the window between screens of different sizes can change what sites see.

### Other fingerprint vectors

| Vector | Rule |
|---|---|
| **Fonts** | Don't install fonts. Tails and Tor Browser control which fonts sites can see. |
| **Language** | Request English pages (Section 7.5) unless needed otherwise |
| **Time zone** | Tor Browser reports UTC. Don't mention your local time in messages. |
| **Add-ons** | None |
| **Settings changes** | Each one makes you rarer |
| **Typing and mouse patterns** | Need JavaScript to measure. **Safest** removes most of this. |
| **Behaviour** | Same bookmarks, same visit order, same times: behavioural fingerprint. Vary and keep sessions short. |

### Check yourself
Visit **coveryourtracks.eff.org** in Tor Browser on default settings. The goal isn't "unique: no" in absolute terms. The goal is to look like **other Tor Browser users**. If you changed something, it will show.

---

## 9. Network

| Network | Assessment |
|---|---|
| **Employer / school / client network** for personal matters | **Never.** One of few Tor users; everything logged. |
| **Organisation-approved research line** (professional) | Use the dedicated line or connection your organisation set up for research. Not the general office network. |
| **Home connection** | Acceptable for most research. ISP sees Tor or a bridge. Use hiding mode or bridges if Tor use could attract attention where you live. |
| **Public Wi-Fi** | Hides your home connection but adds cameras and location records. Phone not with you. Automatic mode is fine there. |
| **Mobile hotspot from your personal phone** | **[RISK]** Ties the session to your SIM and location. Avoid. |

**VPN plus Tor:** the Tor Project doesn't recommend adding a VPN unless you know exactly why. In Tails, don't add one.

---

## 10. Finding and Verifying Onion Addresses

**Phishing copies of onion sites are common.** One wrong address and your material, or your research credentials, go to the wrong people.

- Current (v3) onion addresses have **56 characters** before `.onion`. Shorter ones are obsolete.

### Verification [MUST]
1. Get the address from the **organisation's own website**, opened in Tor Browser over HTTPS. Look for the **".onion available"** badge.
2. **Cross-check** with a second independent source: the **SecureDrop directory** (securedrop.org/directory), printed material, verified social accounts, or a reputable threat-intelligence or research source for non-organisational sites.
3. **Compare every character**, not just the beginning and end. Look-alike addresses copy both.
4. **Never trust** an address from a search engine, forum post, link list or unsolicited message.
5. **Bookmark** verified addresses (Tor Browser Bookmarks in Persistent Storage), or keep a paper list handled as CONFIDENTIAL.
6. For research targets that change addresses often (extortion and leak sites move constantly), record **every address with the date and the source** you verified it from (Section 30, Form 2).

### On the site
- Onion services don't need HTTPS. The address is the cryptographic identity.
- If a site asks for personal information, payment, a phone number or a download, **stop**.

---

# PART III: PROFESSIONAL RESEARCH

This part covers using onion services for professional research: monitoring, verification and documentation.

## 11. Before You Start a Case

### Authorisation [MUST]
- **Written approval** from your organisation for onion research on this topic, including the scope.
- **Legal review** if the case involves stolen data, personal data, extremist content, or contact with criminal actors.
- **Data-protection basis** (GDPR / revDSG) for any personal data you will collect.

### Scope document
Write down before the first session:

| Item | Example entry |
|---|---|
| **Question** | "Is data from Organisation X being offered or published on onion sites?" |
| **Allowed** | Read, screenshot, save pages, record addresses |
| **Not allowed** | Purchases, downloads of full data dumps, posting, messaging actors, registering accounts (unless approved separately) |
| **Stop conditions** | Illegal content → leave and report. Threats to life → escalate immediately. Personal data of uninvolved people → minimise. |
| **Retention** | How long evidence is kept, and where |
| **Escalation contacts** | Legal, security, management |

### Case code
Give each case a neutral **case code** (for example `C-2611-04`). Never use real names, organisations or topics in file names, bookmarks, folder names or research identities.

---

## 12. Research Setups

| Setup | Hardware | System | Storage | Suits |
|---|---|---|---|---|
| **Occasional, single researcher** | Dedicated laptop (no personal use) | Tails with Persistent Folder | Case folder in Persistent Storage, exported to encrypted USB | Occasional checks |
| **Ongoing, single researcher** | Dedicated laptop | Qubes OS + Whonix, one VM per case | Encrypted per-case VM storage | Continuous monitoring |
| **Team** | One dedicated laptop **per person** | Tails or Qubes-Whonix | Encrypted case storage on an **offline** evidence machine | Several analysts |
| **Evidence handling** | Separate machine, **never online** | Normal OS with full-disk encryption, or Tails in Offline Mode | Encrypted volumes, hash logs | Opening and analysing downloaded files |

**Rules for every setup**
- [ ] Research devices are **never** used for email, social media, personal browsing or office work.
- [ ] Research devices **never** join the office network. Use a separate connection.
- [ ] No synchronisation, no cloud backup, no personal accounts.
- [ ] Full-disk encryption on all research and evidence machines.
- [ ] Devices stored locked when not in use (home-security-in-depth.md, Section 19).

---

## 13. Typical Research Tasks

| Task | How | Watch out for |
|---|---|---|
| **Monitoring extortion and leak sites** for mentions of an organisation | Verified addresses, Safest level, read and screenshot the listing, record date and claimed data | Sites move and go down often. Phishing clones. **Don't download dumps** without legal approval. |
| **Checking whether data appears for sale or in forums** | Read listings and threads, capture evidence | **Never buy "samples".** Never contact sellers without approval. |
| **Verifying claims** made by a group (attack, leak, statement) | Compare published details with known facts, archive the claim, timestamp it | Claims are often exaggerated or false. Don't amplify unverified claims. |
| **Reading onion versions of blocked sites** | Many organisations offer onion versions. Prioritize .onion: Always. | Verify the address |
| **Collecting public statements** of groups or services | Save the page (HTML + PDF), hash it, log it | Extremist content may be illegal to distribute. Keep it internal. |
| **Contacting an organisation through its onion service** | Use its official onion address and contact form | Same verification as Section 10 |
| **Searching onion indexes** | Use search engines and indexes as **leads only** | Results include scams and traps. Verify every result. |
| **Tracking address changes** | Log every known address with dates and sources (Form 2) | Old addresses may be taken over |

---

## 14. Passive and Active Research

| | Passive | Active |
|---|---|---|
| **What** | Reading, viewing, saving, recording | Registering, posting, messaging, transacting |
| **Approval** | Covered by the scope document | **Separate written approval + legal review** |
| **Risk** | Low, if setup is correct | Higher: interaction leaves traces, can be illegal, can endanger others |
| **Default** | **Yes** | **No** |

### Research identities (only when registration is required and approved)
- **One identity per case**, never reused.
- Generated in the session: random username, unique long password stored in **GNOME Secrets** in the case's Persistent Folder.
- **No real-world details**: no real name, no email tied to anyone, no phone number, no personal interests, no time-zone or language hints in the profile.
- **Read-only use** unless approved otherwise. No posting, no messaging.
- **Never** deceive individuals into revealing personal information, never encourage crimes, never pay.
- **Log in, do the task, log out, New Identity.**
- **Retire** the identity when the case closes (Form 3).

---

## 15. Evidence Capture

Anything you can't prove later didn't happen. Capture it properly the first time.

### For each item, record
| Field | Example |
|---|---|
| **Evidence ID** | `C-2611-04-E017` |
| **Full onion address** | All 56 characters plus the path |
| **Date and time (UTC)** | `2026-11-03 14:22 UTC` |
| **Page title / description** | Listing title, post title |
| **Capture types** | Screenshot, saved page, PDF |
| **SHA-256 hash** of each file | From the terminal |
| **Captured by** | Researcher initials |
| **Notes** | What it shows, what it claims, anything unusual |

### How to capture in Tails
1. **Screenshot** with the **Print Screen** key. It saves to the Pictures folder, **which is erased at shutdown**, so move it to the **Persistent Folder** immediately. Keep the window at default size. The letterbox margins are fine.
2. **Save the page:** Ctrl+S, "Web Page, complete" (preserves the content as delivered).
3. **PDF copy:** Ctrl+P, then Save to PDF. The default header and footer include the address and date, which is useful as evidence.
4. **Hash every file:** open the terminal and run `sha256sum <filename>`. Paste the result into the evidence log.
5. **Log it** immediately in the evidence log (Form 1). Don't rely on memory.

### Evidence rules
- [ ] **Never edit originals.** Work on copies. Highlights and annotations only on copies.
- [ ] **Hash at capture**, hash again on transfer. Matching hashes prove the file is unchanged.
- [ ] Evidence folder named by **case code**, not by topic.
- [ ] **Chain of custody:** every transfer logged (who, when, from where, to where, hash).
- [ ] Capture **before** New Identity, before shutdown, before the site disappears.

---

## 16. Handling Downloaded Material

**Default: don't download.** Read and capture instead. Downloading stolen data, personal data or illegal content can be a crime and creates data-protection obligations.

### If download is approved
1. Download inside Tails into the case folder.
2. **Disconnect** (or restart Tails in **Offline Mode**) before opening anything.
3. **Never run executables.** Treat archives as hostile (malware, archive bombs).
4. **Hash** immediately and log it.
5. Inspect **only offline**: in Tails Offline Mode, or on the offline evidence machine, through **Dangerzone** for documents.
6. **Minimise personal data:** extract only what the case needs. Don't spread raw data internally.
7. **Store encrypted**, with retention limits, and **delete** when the case allows (log the deletion).

### Moving data out of Tails
- Only to an **encrypted USB drive** (LUKS via **Disks**, or a VeraCrypt volume via **Unlock VeraCrypt Volumes**).
- **Never** to a personal cloud, email or messenger.
- Transfer **cleaned outputs and evidence only**, and log each transfer with hashes.

---

## 17. Team Rules and Wellbeing

### Team
- [ ] One person, one device, one Tails stick. **No sharing.**
- [ ] Cases discussed only in person or through the agreed secure channel, never in normal messengers or email.
- [ ] Research identities are never shared between people.
- [ ] Need-to-know: people outside the case don't get addresses, identities or evidence.
- [ ] **Offboarding:** Tails sticks wiped, research identities retired, devices returned, access to evidence storage removed. Same day.

### Wellbeing
Onion research exposes people to violence, abuse material, threats and extremist content.
- **Time limits:** short sessions, regular breaks.
- **Exit immediately** from illegal content. Report it (Section 24). Don't investigate it unless you're trained and mandated.
- **Debrief** after difficult sessions. Rotate tasks.
- **Professional support** available and normal to use.

---

# PART IV: MATERIAL AND SUBMISSION

## 18. Behaviour, Language and Timing

### Writing
- **Writing style identifies you**: word choice, punctuation, spelling habits, sentence length, greetings, emoji use, line breaks.
- Write **short, plain, neutral**. Avoid your typical expressions and favourite punctuation.
- **Don't copy-paste** from your own earlier documents.
- Plain writing in a language you use is safer than imitating another language badly.

### Knowledge
- **Details only a few people know** narrow the pool. Ask: *how many people could know this?*
- Leave out anything that points to your team, access level or location, unless the recipient truly needs it.

### Timing
- Don't act right after accessing material or after a specific meeting.
- Don't change your routine visibly.

### Afterwards
- **[RISK]** Don't follow coverage from work devices or networks, and don't discuss the topic with colleagues.

---

## 19. Files: Metadata and Hidden Markers

| Type | Hidden information | Cleaning |
|---|---|---|
| **Photos** | EXIF: camera, serial number, date, **GPS** | Metadata Cleaner (Tails), ExifTool |
| **Office documents** | Author, organisation, edit history, **tracked changes, comments**, template paths, printer names | Remove changes and comments, then clean metadata. Converting to a flat format helps. |
| **PDFs** | Author, software, paths, fonts, **hidden layers**, invisible text, annotations | Metadata Cleaner. Full safety: convert to an image-based PDF (Dangerzone). |
| **Screenshots** | Device name, clock, notifications, avatar, open tabs, taskbar, screen size | Crop carefully, or describe instead |
| **Photos of screens** | Reflections, screen model, moiré patterns, desk, windows | **[RISK]** Prefer describing |
| **Printed and scanned documents** | **Printer tracking dots** | Don't print. Assume printouts are marked. DEDA can detect and anonymise dots in scans. |
| **Audio and video** | Voice, background sounds, room acoustics, device metadata | Avoid, or professional processing |
| **Forwarded emails** | Headers, internal server names, recipient lists | Describe instead |

### Uniquely marked copies
Organisations sometimes give each recipient a slightly different version (wording, spacing, invisible watermarks). **Assume any internal document may be marked.** Retyping doesn't help if the wording is unique. **Describing the facts** with enough detail for independent verification is often safer.

### File workflow [MUST]
1. Start Tails in **Offline Mode**.
2. Remove tracked changes, comments and hidden content.
3. Clean metadata with **Metadata Cleaner**.
4. Reopen and check the properties.
5. Decide: send or describe?
6. Shut down. Start a new, online session for submission.

---

## 20. Access Records You Cannot Erase

- **Assume every access is logged:** opening, searching, printing, downloading, copying to USB, emailing, photographing at a desk (cameras, badge logs, phone location).
- **You can't erase these records.** Trying to defeat or bypass monitoring is often a crime in itself and leaves its own traces. **Don't.**
- **The pool decides your risk.** Ten people with access means ten names. One printout means one.
- **This is why legal channels exist.** Reporting through internal channels or competent authorities is far better protected than going public directly in many jurisdictions (Section 26).
- **Lawyer first,** contacted from a device and network not tied to the organisation.

---

## 21. Submission Channels Compared

| Channel | Anonymity | Notes |
|---|---|---|
| **SecureDrop** (onion) | High | Random codename for replies. No account, no email. Works on Safest. |
| **GlobaLeaks** (onion or HTTPS) | High via Tor | Open source. Used by organisations and **public authorities**. May need JavaScript (Section 7.3). |
| **Official reporting channels** of authorities | Varies; anonymous options common | **Strongest legal protection** in the EU and elsewhere |
| **Signal** | Medium | Tied to a phone number. Username hides it from contacts, not the service. |
| **Encrypted email** (Proton, Tuta) | Low to medium | Providers can be ordered to log IPs (Proton, 2021). Never a personal account. |
| **Postal mail** | Varies | No network trace. Physical traces (handwriting, printer dots, postmarks, cameras). |
| **In person** | Low | You're seen. Only with full trust and legal advice. |
| **Normal email, phone, social DMs** | **None** | **[RISK]** Never for sensitive material |

---

## 22. Using an Onion Submission System

1. Start Tails. Connect to Tor. Update if prompted.
2. Tor Browser at **Safest**, window at default size.
3. Go to the **verified** onion address (Section 10).
4. The system gives a **codename**: your only key for replies.
   - Memorise it if possible.
   - Otherwise **paper only**, unlabelled, stored securely, destroyed when finished (home-security-in-depth.md, Section 20).
   - Never on a personal device or in a cloud.
5. Write the message per Section 18.
6. Upload **cleaned** files only (Section 19).
7. Submit. Close Tor Browser. Shut down Tails.
8. **Replies:** repeat steps 1–3 later, log in with the codename, read, reply, shut down.
9. **Destroy the codename record** when contact is no longer needed.

---

## 23. Receiving Material Safely

If material is sent to you, protecting the sender is your responsibility.

### Environment
- [ ] A **separate offline machine** (or a dedicated workstation such as SecureDrop Workstation) for opening received files.
- [ ] **Dangerzone** for every untrusted document.
- [ ] **Encrypted at rest**, minimal copies, deleted when no longer needed (check legal obligations).

### Protecting the sender
- [ ] **Never publish original files, scans or screenshots.** Printer dots, metadata, unique wording or layout can identify the sender.
- [ ] **Paraphrase.** Quote only what's essential. Ask whether the exact wording is unique to one copy.
- [ ] **Verify independently** without revealing to the organisation concerned what you have, how much, or from where.
- [ ] Don't ask the organisation for comment in a way that narrows its search.
- [ ] Contact the sender only through **the channel they chose**.
- [ ] Assume your own devices and communications may be demanded by a court. Know your legal protections.

---

# PART V: RISKS, LAW, PROCEDURES

## 24. Hazards on Onion Sites

| Hazard | Rule |
|---|---|
| **Scams and fake services** | Most "services" are scams. **Never pay, never transact.** |
| **Phishing copies** | Verify every address (Section 10) |
| **Malicious files** | Don't download. If approved, open only offline (Section 16). |
| **Browser exploits** | Safest level. Current software. |
| **Illegal content** | **Leave immediately.** Don't download, screenshot or save "as evidence". Viewing can be a crime. Report to a national hotline (INHOPE member). |
| **Trap sites** | Some sites are run or taken over by authorities or criminals to collect user data. Assume everything you type is recorded. |
| **Doxxing and leak forums** | Don't download or spread personal data |
| **Social engineering** | "Helpers" or "exclusive documents" may be traps. Verify, don't trust. |

---

## 25. Phones

- **A phone is an identity and location device**: SIM, carrier, cloud accounts, location history.
- **Android:** Tor Browser for Android. **iOS:** Onion Browser (endorsed by the Tor Project).
- **Low-risk browsing only.** Never for professional research or submission.
- **During sensitive sessions, the phone stays behind or off, far away.**

---

## 26. Legal Landscape

**This is not legal advice. Talk to a lawyer first.**

### Tor
Legal in most countries. Some states block or restrict it. Tor doesn't make an illegal act legal.

### Protection for reporting wrongdoing

| Jurisdiction | Situation |
|---|---|
| **EU** | **Directive 2019/1937**: three tiers — internal channel, competent authority, and public disclosure (protected only under conditions such as authority inaction, imminent danger or risk of retaliation). Covers retaliation, burden of proof and confidentiality. Germany: *Hinweisgeberschutzgesetz* (2023). |
| **Switzerland** | **No specific private-sector law.** Rejected 5 March 2020. Courts apply a cascade: internal first, then authorities, public disclosure as a last resort. Duty of loyalty and secrecy (Art. 321a OR). Dismissal for lawful reporting can be abusive (up to six months' salary in compensation). Federal staff: **Swiss Federal Audit Office (EFK)** platform. |
| **United Kingdom** | Public Interest Disclosure Act 1998 |
| **United States** | Patchwork of federal and state laws, plus specific programmes (SEC, IRS). Classified information is largely excluded. |

### Professional research
- **Possessing stolen data** can be unlawful even if you didn't steal it. Legal review before downloading.
- **Personal data** in leaks falls under data-protection law (GDPR / revDSG). Minimise, secure, delete.
- **Illegal content:** viewing, downloading or storing can be a crime regardless of intent.
- **Paying** criminal actors, including for "samples", can be illegal (sanctions, money laundering).
- **Secrecy laws** (official secrets, banking secrecy, trade secrets) apply regardless of motive.

---

## 27. Lessons From Real Cases

| Year | What happened | Lesson |
|---|---|---|
| **2010, US** | A person confided in an online chat contact about passing on classified material. The contact reported them. | **Tell no one.** |
| **2013, US** | A threat email was sent through Tor from a university network. Very few people were using Tor on that network at that moment. The sender confessed when questioned. | **Never use an institution's network.** Tor hides what you do, not that you use it. |
| **2017, US** | A printed classified document was published as a scan with visible printer dots. Print logs showed six people had printed it, and one had contacted the publisher from a work computer. Identified within days. | Printer dots, access logs, work devices. **Each one alone was enough.** |
| **2019–2021, DE** (reported 2024) | Tor user identified through long-term relay monitoring and timing analysis. Outdated software reportedly involved. | **Update. Keep sessions short.** |
| **2021, CH** | An encrypted email provider was legally ordered to log a user's IP address. | **Encryption isn't anonymity.** |

---

## 28. Common Mistakes

| Mistake | Consequence |
|---|---|
| **Maximising Tor Browser or going full-screen** | Screen size fingerprint, linkable across sites |
| **Dragging the window to a custom size** | Rare size, easier to link |
| **Zooming in or out** | Adds a fingerprint detail |
| **Leaving security at Standard or Safer on onion sites** | JavaScript runs; exploits and fingerprinting possible |
| **Lowering security for one site and forgetting to reset** | Rest of the session exposed |
| **Installing add-ons or changing settings** | Unique browser |
| **Persistent Storage "Network Connections" on** | Stick reveals where you were |
| **Getting bridges via Telegram or a personal email** | Bridge request tied to your identity |
| **Enabling the Administration Password "just in case"** | More attack surface for the whole session |
| **Using the Unsafe Browser for anything except captive portals** | No Tor. Real IP. |
| **Screenshots left in Pictures** | Lost at shutdown. Evidence gone. |
| **Two cases in one session** | Cases linkable to each other |
| Using a work device "just once" | Logged, monitored |
| Searching the topic at work | Search logs link you |
| Telling a partner or friend | Most common exposure |
| Sending the original document | Metadata, dots, unique markings |
| Logging into personal email in the session | Session linked to you |
| Phone in your pocket | Location records place you there |
| Reusing usernames or password styles | Linkable across sites |
| Trusting a forum onion address | Phishing |
| Opening downloads while online | Real IP leaks |
| Outdated Tails or Tor Browser | Known exploits |
| Going public before legal channels | Weaker or no protection |

---

## 29. Procedures

### A. Personal safe research session
1. Phone left behind or off.
2. Start Tails on a computer not managed by anyone else. No Persistent Storage unless needed. Administration Password off. MAC anonymisation on.
3. Tor Connection: automatic, or hiding mode with an obfs4 bridge if Tor use could stand out.
4. Update if prompted. Tor Browser: **Safest**, window default size, never maximise.
5. Verified addresses only. Read. Don't log in, don't transact, don't download unless essential.
6. Shut down. Remove the USB stick.

### B. Passing material
1. **Legal advice first** if the material comes from work.
2. Describe or send? Describe if possible.
3. Clean files in Tails **Offline Mode** (Section 19). Shut down.
4. New online session. Verify the recipient's onion address.
5. Submit (Section 22). Secure the codename. Shut down.

### C. Checking replies
1. Same setup as A.
2. Codename only on the verified address. Read, reply. Shut down.

### D. Receiving material
1. Download only to the dedicated receiving environment.
2. Open through Dangerzone or offline.
3. Store encrypted, minimise copies.
4. Publish nothing original. Paraphrase. Verify independently.

### E. You think you've been identified
1. **Stop all activity.**
2. **Don't destroy or alter evidence.** It can be a separate crime and destroys your own defence.
3. **Lawyer immediately**, from a device and network not tied to the organisation.
4. **Say nothing** to your employer, investigators or colleagues without your lawyer.
5. No public comment.
6. One trusted person for support, chosen with your lawyer.

### F. Opening a professional research case
1. Written approval and scope document (Section 11). Legal review if needed.
2. Assign a case code. Create the case folder in the Persistent Folder (or a new Qubes VM).
3. Create the case log (Form 4), evidence log (Form 1) and address register (Form 2).
4. Verify target addresses and record them with their sources.
5. Research identity only if approved (Section 14). Create it in-session and store it in GNOME Secrets.

### G. Research session (professional)
1. Phone and personal devices outside the room.
2. Dedicated laptop, separate network line. Start Tails, unlock Persistent Storage (Persistent Folder, Tor Bridge and Bookmarks only).
3. Update. Tor Browser: Safest, default window size.
4. Open the case log: start time (UTC), purpose.
5. Work through the task. **Capture and log every item immediately** (Section 15).
6. Move screenshots from Pictures to the case folder. Hash everything.
7. Log out of any research identity. New Identity before any other task.
8. Close the case log: end time, summary, next steps.
9. Shut down. Stick and laptop locked away.

### H. Transferring evidence
1. Offline session (Tails Offline Mode, or the offline evidence machine).
2. Unlock the encrypted USB (Disks or VeraCrypt).
3. Copy evidence. Hash on both sides. Hashes must match.
4. Log the transfer in the chain-of-custody section of Form 1.
5. Lock the USB away. Never connect it to an online personal or office machine.

### I. Closing a case
1. Final evidence transfer (H). Final report written from copies.
2. Research identities retired: logged out, passwords deleted, recorded in Form 3.
3. Delete data no longer needed, per retention rules. Log the deletion.
4. Wipe or reformat the case Tails stick, or destroy it (home-security-in-depth.md, Section 20).
5. Debrief: what worked, what failed, wellbeing check.

---

## 30. Forms

Keep completed forms in the case folder (encrypted). Paper copies are CONFIDENTIAL.

### Form 1: Evidence Log

```text
EVIDENCE LOG - Case: ____________                     Page ___ of ___
------------------------------------------------------------------------------
ID   | UTC date/time | Full onion address + path | Description | Files | SHA-256 | By
-----|---------------|--------------------------|-------------|-------|---------|---
E001 |               |                          |             |       |         |
------------------------------------------------------------------------------
CHAIN OF CUSTODY
Date/time UTC | Item IDs | From (device/location) | To | Hash verified Y/N | By
--------------|----------|------------------------|----|-------------------|---
```

### Form 2: Address Register

```text
ADDRESS REGISTER - Case: ____________
------------------------------------------------------------------------------
Name/label | Onion address (56 chars) | Verified from (source 1, source 2) | First seen | Last working | Status
-----------|---------------------------|------------------------------------|------------|--------------|-------
           |                           |                                    |            |              |
```

### Form 3: Research Identity Record

```text
RESEARCH IDENTITY RECORD - Case: ____________
------------------------------------------------------------------------------
Identity label | Platform (address) | Approved by / date | Created (UTC) | Purpose | Activity (read-only Y/N) | Retired (UTC, by)
---------------|--------------------|--------------------|---------------|---------|--------------------------|------------------
               |                    |                    |               |         |                          |
Password stored in: GNOME Secrets, case folder [ ]   Never reused [ ]
```

### Form 4: Case and Session Log

```text
CASE LOG - Case: ____________   Approved by: ________   Legal review: Y/N
Scope (short): ______________________________________________
------------------------------------------------------------------------------
Session | UTC start | UTC end | Researcher | Purpose | Tails/TB version | Security level | Evidence IDs | Notes / next steps
--------|-----------|---------|------------|---------|------------------|----------------|--------------|-------------------
S01     |           |         |            |         |                  | Safest         |              |
------------------------------------------------------------------------------
Stop-condition events (illegal content, threats): UTC | What | Reported to | By
```

### Form 5: Pre-Session Checklist

```text
PRE-SESSION CHECKLIST                                 Date ________
[ ] Phone and personal devices outside / off
[ ] Dedicated device, separate network (no office/school network)
[ ] Tails: Admin password OFF  MAC anonymisation ON  Unsafe Browser OFF
[ ] Persistent: only Folder / Bridge / Bookmarks unlocked as needed
[ ] Tor Connection mode chosen deliberately (auto / hide + obfs4)
[ ] Updates installed
[ ] Tor Browser security level: SAFEST
[ ] Window at default size - NOT maximised, zoom 100%
[ ] Case log open, UTC start time recorded
[ ] Verified addresses only (Form 2)
Initials ____
```

---

## 31. Resources

| Resource | Use |
|---|---|
| **tails.net** | Download, verification, documentation (Tor connection, Persistent Storage, Offline Mode) |
| **torproject.org** / **tb-manual.torproject.org** | Tor Browser manual: security levels, bridges, letterboxing |
| **bridges.torproject.org** | Bridges (CAPTCHA) |
| **securedrop.org/directory** | Verified onion addresses of SecureDrop instances |
| **globaleaks.org** | Open-source submission platform |
| **dangerzone.rocks** | Safe conversion of untrusted documents |
| **coveryourtracks.eff.org** | Browser fingerprint check |
| **Freedom of the Press Foundation** (freedom.press) | Digital security guides |
| **EFF Surveillance Self-Defense** (ssd.eff.org) | General digital security |
| **Access Now Digital Security Helpline** | Free 24/7 help |
| **INHOPE** (inhope.org) | Find the national hotline for reporting illegal content |
| **Transparency International Switzerland** | Advice on reporting wrongdoing in Switzerland |
| **Swiss Federal Audit Office (EFK)** | Official reporting platform (federal matters) |
| **DEDA (TU Dresden)** | Printer tracking-dot detection and anonymisation |

---

## 32. Pocket Card

```text
ANONYMOUS ACCESS - POCKET CARD

NEVER: personal matters on work/school devices or networks. Never tell anyone.
PHONE: left behind or off, far away.

TAILS: Admin password OFF. MAC anonymisation ON. Unsafe Browser OFF.
       Persistent: Folder/Bridge/Bookmarks only. Network Connections OFF.
       Offline Mode for file work.
TOR CONNECT: automatic, or HIDE + obfs4 if Tor use stands out.
             Bridges via CAPTCHA, not Telegram, not personal email.

TOR BROWSER: SAFEST. Never maximise. Never full-screen. Never drag-resize.
             Zoom 100%. No add-ons. No setting changes.
             "Request English?" -> Yes.  Prioritize .onion -> Always.
             Download warning -> save, open only offline.
             External app / permissions / save login -> No.
             New Identity between tasks (Ctrl+Shift+U).

ADDRESSES: official site + second source. Compare all 56 characters.

WORK: approval + scope + case code. Passive by default.
      Capture: screenshot -> move to Persistent -> save page + PDF -> sha256 -> log.
      Don't buy. Don't download dumps without legal OK. Illegal content: leave, report.

FILES: offline -> remove changes/comments -> Metadata Cleaner -> check.
ACCESS IS LOGGED. Lawyer first. Legal channels first.

IDENTIFIED? Stop. Destroy nothing. Lawyer. Say nothing.
```

---

<div align="center">

**Author | Gresa Hisa**

</div>
