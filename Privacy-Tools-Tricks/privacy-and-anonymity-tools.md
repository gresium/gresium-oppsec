# Privacy & Anonymity — Tools, Techniques & Workflows (Worldwide)

An in-depth reference for protecting your identity and data online: threat modeling, VPNs, Tor, anti-fingerprinting browsers, identifier randomization ("privacy spoofing"), DNS, messaging, email aliases, mobile and desktop OS, payments, metadata, data-broker removal, compartmentalization, and the global legal landscape.

**Legend:** `Free` · `Freemium` (free tier + paid) · `Paid` · `OSS` (open source) · `Built-in` (part of the OS/app)

> Privacy tools and laws change fast — re-check anything critical. Nothing here is legal advice; privacy tools are legal in most countries, but **illegal activity stays illegal** regardless of the tools used.

**Start here:** [Quick Picks — Log-Free Options](#quick-picks--log-free-options)

---

## Quick Picks — Log-Free Options

"No-logs" claims are marketing until tested. This table ranks by **evidence** (raids, court cases, subpoena responses, audits). Details in the linked sections.

| Category | Best-evidenced log-free options | Evidence / caveat |
|---|---|---|
| **VPN** | **Mullvad**, Windscribe, Private Internet Access, ExpressVPN, IVPN, Proton VPN | Mullvad: 2023 police raid left with nothing · Windscribe: Greek charges dismissed 2025 + Dutch server seizure 2026 found no logs (per Windscribe) · PIA: court-tested 2016 & 2018 · ExpressVPN: Turkish server seizure 2017 · IVPN/Proton: independent audits → [§3](#3-vpns) |
| **DNS** | Quad9, Mullvad DNS, self-hosted Unbound | Quad9 doesn't log IPs; self-hosting = you control logs → [§8](#8-dns-privacy) |
| **Search** | DuckDuckGo, Brave Search, Mojeek, self-hosted SearXNG | No search history tied to you; self-hosted = no third party → [§6](#6-browsers--anti-fingerprinting) |
| **Messaging** | **Signal**, SimpleX Chat, Threema | Signal's published subpoena responses contain only account creation date + last connection date; SimpleX has no user IDs at all → [§9](#9-secure-messaging) |
| **Email** | Proton Mail, Tuta, Posteo | E2EE, but providers *can be ordered* to log IPs of specific accounts going forward (Proton 2021) → access via VPN/Tor → [§10](#10-email-aliases--encryption) |
| **Email aliases** | SimpleLogin, addy.io (self-hostable) | Real address never exposed to sites |
| **Temporary email** | Guerrilla Mail, Mail.tm, 10MinuteMail, Temp-Mail | Throwaway only — inboxes often public; no verified no-log claims → [§10](#10-email-aliases--encryption) |
| **Phone / eSIM** | Silent.Link, PikaSim, nadanada (eSIM); JMP.chat (VoIP) | Crypto payment, no ID — but the carrier still sees IMEI and cell location → [§11](#11-phone-numbers--sims) |
| **Browser** | Tor Browser, Mullvad Browser | Uniform fingerprint, no history kept by default → [§6](#6-browsers--anti-fingerprinting) |
| **File / text sharing** | OnionShare, PrivateBin (self-hosted) | Peer-to-peer over Tor / zero-knowledge pastes → [§16](#16-encryption--private-storage) |
| **Payments** | Cash, Monero | Mullvad, IVPN, Posteo accept cash; crypto still subject to tax/AML law → [§17](#17-payments) |

**Reality check:** every service sees *something* while you're connected (your IP, timing). "No-logs" means it isn't stored — and RAM-only servers aren't foolproof if a server is seized while still powered on. Combine tools (e.g. temp email **over** a VPN, eSIM **plus** VPN) instead of trusting one.

---

## Contents

0. [What Changed 2025-2026](#0-what-changed-2025-2026)
1. [Threat Modeling First](#1-threat-modeling-first)
2. [Core Concepts](#2-core-concepts)
3. [VPNs](#3-vpns)
4. [Censorship Circumvention](#4-censorship-circumvention)
5. [Tor & Anonymity Networks](#5-tor--anonymity-networks)
6. [Browsers & Anti-Fingerprinting](#6-browsers--anti-fingerprinting)
7. [Identifier Randomization (Privacy Spoofing)](#7-identifier-randomization-privacy-spoofing)
8. [DNS Privacy](#8-dns-privacy)
9. [Secure Messaging](#9-secure-messaging)
10. [Email, Aliases & Encryption](#10-email-aliases--encryption)
11. [Phone Numbers & SIMs](#11-phone-numbers--sims)
12. [Mobile Operating Systems & App Stores](#12-mobile-operating-systems--app-stores)
13. [Desktop Operating Systems](#13-desktop-operating-systems)
14. [Firewalls & Network-Level Blocking](#14-firewalls--network-level-blocking)
15. [Files, Photos & Metadata](#15-files-photos--metadata)
16. [Encryption & Private Storage](#16-encryption--private-storage)
17. [Payments](#17-payments)
18. [Data Brokers & Footprint Removal](#18-data-brokers--footprint-removal)
19. [Compartmentalization & Pseudonymous Identities](#19-compartmentalization--pseudonymous-identities)
20. [Test Your Privacy](#20-test-your-privacy)
21. [Global Legal Landscape](#21-global-legal-landscape)
22. [Resources & Help](#22-resources--help)
23. [Defunct / Changed](#23-defunct--changed)
24. [Workflows](#24-workflows)

---

## 0. What Changed 2025-2026

| Change | Impact |
|---|---|
| **Mullvad removed OpenVPN** (Jan 15, 2026) — WireGuard only. | Old OpenVPN configs stopped working; switch to WireGuard or the Mullvad app. |
| **Windscribe server seized in the Netherlands** (reported Feb 2026) — Windscribe says no logs existed on the RAM-only node. | Another real-world no-logs test; note that powered-on seizures can still capture RAM. |
| **Android developer verification** — Google requires developers to register (ID, fee) for apps to install on certified Android devices, **including sideloaded APKs**. Enforcement started **Sept 30, 2026** in Brazil, Indonesia, Singapore, Thailand; worldwide planned for **2027**. An "advanced flow" lets experienced users still install unverified apps (multi-step, 24 h wait); ADB unaffected for now. | Major threat to F-Droid and pseudonymous developers. Custom OSes (e.g. GrapheneOS) are the most robust path. |
| **CalyxOS paused** — last security patch June 2025; leadership left Aug 2025; still no new release in 2026. | Migrate to GrapheneOS (Pixel) or /e/OS / iodéOS. |
| **EU "Chat Control"** — interim *voluntary* CSAM scanning extended to **April 3, 2028** (excludes end-to-end encrypted services). The permanent regulation is still in trilogue; client-side scanning remains the key fight. | E2EE messengers are not forced to scan — for now. |
| **UK Online Safety Act** — age checks since July 2025 triggered a huge VPN surge; VPNs remain legal for adults; restricting VPNs for minors is being debated. Apple's Advanced Data Protection is unavailable to new UK users since Feb 2025. | UK users lose iCloud E2EE option; expect more age-verification pressure. |
| **Switzerland** — the proposed surveillance-ordinance revision (VÜPF: IP/metadata retention, user identification for services > 5,000 users) is **on hold** after strong opposition (Feb 2026). Proton moved most of its physical infrastructure to Germany and Norway in response. | "Swiss-based" is no longer an automatic privacy guarantee — check where servers and legal entities actually are. |
| **Russia** — more VPN app removals, AI-based traffic filtering; major providers pulled servers. **India** — 2022 rules (5-year logging) still push VPNs to keep no servers there. | Anti-censorship protocols (§4) matter more than classic VPN protocols in these countries. |

## 1. Threat Modeling First

There is no "maximum privacy" setting — choose tools for **your** risks. Answer:

1. **What** do I want to protect? (identity, location, contacts, messages, browsing, finances)
2. **From whom?** (advertisers/data brokers, hackers, employer, abusive ex, ISP, platform, government)
3. **How likely** is it, and **how bad** if it fails?
4. **How much effort** am I willing to invest — consistently?

| Adversary | Typical defenses |
|---|---|
| Advertisers, data brokers | Tracker-blocking browser, aliases, data-broker opt-outs, fewer accounts |
| Public Wi-Fi snoopers, ISP | HTTPS everywhere, encrypted DNS, VPN |
| Hackers / account takeover | Password manager, FIDO2/passkeys, updates |
| Stalker / someone you know | Location permissions off, separate accounts, device checks, data-broker removal, safety-planning help (§22) |
| Platforms (Google, Meta) | De-Googled OS, alternative services, minimal data sharing |
| Powerful state adversaries | Tor/Tails, Qubes-Whonix, strict compartmentalization — and expert help (§22) |

**Privacy** = controlling who sees your data. **Anonymity** = actions can't be tied to your identity. **Security** = protecting data from attackers. They overlap but aren't the same.

## 2. Core Concepts

| Concept | Key point |
|---|---|
| **What a VPN hides** | Your IP from websites and your browsing destinations from your ISP/local network. |
| **What a VPN does NOT hide** | Logged-in accounts, browser fingerprint, cookies, what you tell sites. You shift trust from ISP to the VPN provider. |
| **Tor** | Routes through 3 volunteer relays; no single relay knows both who you are and where you go. Much stronger anonymity than a VPN, slower. |
| **Fingerprinting** | Sites identify you by screen size, fonts, GPU, timezone, language, etc. — no cookies needed. Defense: look like everyone else (uniformity) or randomize per site. |
| **Metadata** | Who, when, where, how often — often more revealing than content. E2EE protects content, not always metadata. |
| **Correlation** | Linking separate activities by timing, writing style, usernames, avatars, payment, or reused accounts. Most anonymity failures are correlation, not broken crypto. |
| **Compartmentalization** | Separate identities/activities with separate browsers, accounts, devices (§19). |

## 3. VPNs

### Selection criteria
- **No-logs policy proven** (audits, court cases, raids) — not just marketing
- Anonymous signup (no email) & anonymous payment (cash/crypto)
- Open-source, audited apps; **WireGuard**; RAM-only servers
- Kill switch, DNS/IPv6/WebRTC leak protection
- Jurisdiction **and** where servers/legal entities actually are
- Business model you understand — **avoid free VPNs with unclear funding** (often sell data)

### Providers commonly recommended by privacy communities
| Provider | Base | Pricing | Highlights |
|---|---|---|---|
| [Mullvad](https://mullvad.net) | Sweden | Paid (flat monthly) | Account = random number (no email); cash & Monero accepted; 2023 police raid found no user data; WireGuard only; multihop; **DAITA** (traffic-analysis defense); quantum-resistant tunnels |
| [IVPN](https://www.ivpn.net) | Gibraltar | Paid | No-email accounts; cash/Monero; open source; audited; multihop; AntiTracker |
| [Proton VPN](https://protonvpn.com) | Switzerland (infra largely moved to DE/NO) | Freemium | Good free tier; Secure Core multihop; open source; audited no-logs; Stealth protocol for censorship |
| [AirVPN](https://airvpn.org) | Italy | Paid | Technical features, port forwarding, many protocols |
| [Windscribe](https://windscribe.com) | Canada | Freemium | Free tier; no-logs claim tested in a Greek court case (2025); anti-censorship modes |
| [NymVPN](https://nym.com) | Switzerland | Paid | 5-hop **mixnet** mode (adds timing noise) + fast 2-hop WireGuard mode |
| [Private Internet Access](https://www.privateinternetaccess.com) | USA | Paid | No-logs proven in US court cases (2016, 2018); owned by Kape |
| [ExpressVPN](https://www.expressvpn.com) | BVI | Paid | Server seized in Turkey 2017 — no logs; RAM-only "TrustedServer"; owned by Kape |
| [OVPN](https://www.ovpn.com) | Sweden | Paid | No-logs confirmed in a 2020 Swedish court case |

### No-logs: proven vs. only claimed
| Provider | Year | Event | Result |
|---|---|---|---|
| Private Internet Access | 2016, 2018 | FBI subpoenas / court cases |  No identifying data |
| ExpressVPN | 2017 | Server seized in Turkey |  No logs found |
| Perfect Privacy | 2017 | Servers seized in Rotterdam |  No user data |
| OVPN | 2020 | Swedish court case |  Nothing to hand over |
| Mullvad | 2023 | Swedish police raid with warrant |  Police left without data |
| Windscribe | 2025 | Greek criminal case vs. founder |  Dismissed — no data collected |
| Windscribe | 2026 | Dutch authorities seized a server |  No logs (per Windscribe; RAM-only) |
| HideMyAss | 2011 | UK/US investigation (LulzSec) |  Provided connection logs |
| IPVanish (previous owner) | 2016 | DHS summons |  Provided IP + timestamps despite "zero-log" claim |
| PureVPN | 2017 | FBI cyberstalking case |  Provided timestamps + origin IPs ("only usage logs" were excluded) |
| UFO VPN & 6 related apps | 2020 | Misconfigured database |  Leaked ~20M log records from "no-log" services |

**Audits:** Mullvad, IVPN, Proton VPN, ExpressVPN, PIA, NordVPN and Surfshark publish independent audits (Cure53, Securitum, Deloitte, KPMG, etc.). Audits are snapshots — real-world tests above are stronger evidence.

### Self-hosted VPN
| Tool | Notes |
|---|---|
| [WireGuard](https://www.wireguard.com) on your own VPS | You control logs — but the VPS IP is linked to your payment/identity |
| [Algo](https://github.com/trailofbits/algo) | Scripted personal WireGuard/IPsec VPN setup |
| [Outline](https://getoutline.org) | Easy self-hosted Shadowsocks server (anti-censorship) |

Self-hosting gives **security on untrusted networks**, not **anonymity** (only one user = you).

### VPN usage rules
- Enable kill switch + "block connections without VPN" (Android/Windows/macOS settings).
- Match browser timezone/language to the VPN exit if you rely on it for location privacy.
- Logging into your real accounts over the VPN links the VPN IP to you.
- Test for leaks after setup (§20).

## 4. Censorship Circumvention

For countries/networks that block VPNs via deep packet inspection.

| Tool | Pricing | Notes |
|---|---|---|
| Tor bridges: **obfs4**, **Snowflake**, **WebTunnel** | OSS | Built into Tor Browser; get bridges at [bridges.torproject.org](https://bridges.torproject.org) or via Telegram/email |
| [Snowflake](https://snowflake.torproject.org) | OSS | Run a browser extension to help others bypass censorship |
| [Amnezia VPN](https://amnezia.org) | OSS | Self-hosted; AmneziaWG (obfuscated WireGuard), XRay — strong in Russia/Iran |
| [Outline](https://getoutline.org) | OSS | Shadowsocks-based, by Jigsaw |
| [Xray-core](https://github.com/XTLS/Xray-core) (VLESS + REALITY) | OSS | Disguises traffic as normal TLS to real websites |
| [Hysteria 2](https://github.com/apernet/hysteria) | OSS | QUIC-based, fast on lossy networks |
| [Shadowsocks](https://shadowsocks.org) | OSS | Classic encrypted proxy |
| Commercial "stealth" modes | Paid | Proton Stealth, Windscribe Stealth/WStunnel, Mullvad with Shadowsocks/QUIC obfuscation |

 In some countries using unapproved circumvention tools is illegal (§21). Know the local risk.

## 5. Tor & Anonymity Networks

| Tool | Pricing | Notes |
|---|---|---|
| [Tor Browser](https://www.torproject.org) | OSS | Best anonymity for everyday browsing; uniform fingerprint across all users |
| [Tails](https://tails.net) | OSS | Amnesic live USB OS; everything through Tor; leaves no trace (part of the Tor Project) |
| [Whonix](https://www.whonix.org) | OSS | Two VMs: Gateway (Tor) + Workstation (can't leak your real IP even if compromised) |
| [Qubes OS](https://www.qubes-os.org) + Whonix | OSS | Strongest compartmentalization: disposable VMs, Tor-only qubes |
| Arti | OSS | Tor rewritten in Rust (gradually replacing C Tor) |
| [I2P](https://geti2p.net) | OSS | Separate anonymity network, mainly for internal services |
| Onion services | OSS | Sites reachable only via Tor (e.g. many news outlets, SecureDrop) |

### Tor rules
- Don't log into accounts tied to your real identity in the same session as anonymous activity.
- Don't install extensions or change Tor Browser settings (breaks uniform fingerprint) — use the **Security Level** slider instead (Safer/Safest disables risky JavaScript).
- Don't torrent over Tor.
- Don't open downloaded documents (PDF/DOCX) while online — they can fetch resources outside Tor. Use Tails/Whonix or open offline.
- Tor hides *where you are*, not *who you are* if you reveal it.

## 6. Browsers & Anti-Fingerprinting

### Two strategies
| Strategy | Example | Idea |
|---|---|---|
| **Uniformity** | Tor Browser, Mullvad Browser | Every user looks identical → you blend into a crowd |
| **Randomization** | Brave | Fingerprint values change per site/session → harder to link visits |

Both beat "stock browser + random extensions". **Every extra extension or custom setting makes you more unique.**

| Browser | Pricing | Notes |
|---|---|---|
| [Tor Browser](https://www.torproject.org) | OSS | Maximum anonymity |
| [Mullvad Browser](https://mullvad.net/browser) | OSS | Tor Browser's privacy protections without the Tor network — use with a trustworthy VPN |
| [Brave](https://brave.com) | OSS | Chromium; fingerprint randomization ("farbling"), built-in blocker; disable crypto/rewards extras if unwanted |
| [LibreWolf](https://librewolf.net) | OSS | Hardened Firefox fork, uBlock Origin included |
| Firefox + [arkenfox user.js](https://github.com/arkenfox/user.js) | OSS | Highly configurable hardening (may break sites) |
| Safari | Built-in | Advanced Fingerprinting Protection, Private Relay (iCloud+) |

### Extensions (keep minimal)
| Extension | Notes |
|---|---|
| [uBlock Origin](https://github.com/gorhill/uBlock) | Best blocker on Firefox; on Chromium only **uBlock Origin Lite** (Manifest V3) |
| [Firefox Multi-Account Containers](https://addons.mozilla.org/firefox/addon/multi-account-containers/) | Isolate cookies per site/identity |

### Private search engines (no search history tied to you)
| Engine | Pricing | Notes |
|---|---|---|
| [DuckDuckGo](https://duckduckgo.com) | Free | No search history stored; Bing-based results + own sources |
| [Brave Search](https://search.brave.com) | Freemium | Own independent index |
| [Mojeek](https://www.mojeek.com) | Free | UK, own independent index, no tracking |
| [Startpage](https://www.startpage.com) | Free | Google results via proxy; owned by ad-tech company System1 |
| [Kagi](https://kagi.com) | Paid | Ad-free, account required (privacy pass tokens available) |
| [SearXNG](https://github.com/searxng/searxng) | OSS | Self-hosted metasearch — you control the logs |

### Fingerprint "spoofing" — do's and don'ts
-  Random user-agent switchers usually make you **more** unique (mismatches with other signals are detectable).
-  Timezone UTC + German language + Swiss IP + US keyboard = very rare combination.
-  Use a browser designed for uniformity or randomization instead of DIY spoofing.
-  Disable/limit **WebRTC** IP exposure (default protected in Tor/Mullvad/Brave/LibreWolf).
-  Keep window size default (Tor/Mullvad Browser use letterboxing).

## 7. Identifier Randomization (Privacy Spoofing)

Changing or hiding your *own* device identifiers so networks, shops, and trackers can't follow you.

| Identifier | How to protect it |
|---|---|
| **Wi-Fi MAC address** | iOS/iPadOS: *Private Wi-Fi Address* → Rotating · Android: *Randomized MAC* (default; per-network) · Windows: *Random hardware addresses* · macOS: Private Wi-Fi address · Linux NetworkManager: `wifi.cloned-mac-address=random` · [macchanger](https://github.com/alobbs/macchanger) |
| **Hostname** | DHCP leaks it to every network — rename devices from "Firstname-Lastname-iPhone" to something generic |
| **Advertising ID** | Android: delete advertising ID · iOS: "Ask App Not to Track" off · Windows: disable advertising ID |
| **Location** | Deny or use *approximate* location per app; turn off Wi-Fi/Bluetooth scanning; strip GPS from photos (§15). Faked GPS is often betrayed by Wi-Fi/cell positioning — denying access is more reliable than spoofing. |
| **Bluetooth** | Off when unused (Bluetooth beacons track in stores) |
| **IP address** | VPN / Tor (§3, §5); iCloud Private Relay |
| **Browser fingerprint** | §6 |
| **Email / phone** | Aliases (§10), alternative numbers (§11) |
| **IMEI / hardware serials** | Not user-changeable; modifying IMEI is illegal in many countries — protect via OS choice and minimal app permissions instead |

**Out of scope:** spoofing someone *else's* identity (caller ID, email sender, impersonation) — that's fraud, not privacy.

## 8. DNS Privacy

Unencrypted DNS shows every site you visit to your ISP/network.

| Option | Pricing | Notes |
|---|---|---|
| [Quad9](https://quad9.net) | Free | Non-profit (Swiss foundation), malware blocking, no IP logging |
| [Mullvad DNS](https://mullvad.net/help/dns-over-https-and-dns-over-tls) | Free | DoH/DoT, optional ad/tracker blocking, no account needed |
| [NextDNS](https://nextdns.io) | Freemium | Customizable filtering & logs (turn logging off) |
| [AdGuard DNS](https://adguard-dns.io) | Freemium | Ad/tracker blocking |
| Cloudflare 1.1.1.1 | Free | Fast, audited privacy commitments |
| [Pi-hole](https://pi-hole.net) / [AdGuard Home](https://github.com/AdguardTeam/AdGuardHome) | OSS | Network-wide blocking at home |
| [Unbound](https://nlnetlabs.nl/projects/unbound) | OSS | Self-hosted recursive resolver (no third-party resolver) |
| [dnscrypt-proxy](https://github.com/DNSCrypt/dnscrypt-proxy) | OSS | Encrypted DNS client with filtering |

Use **DoH/DoT/DoQ**: Android *Private DNS*, iOS/macOS profiles, Windows 11 DoH settings, browser secure DNS. Encrypted Client Hello (ECH) hides the site name in TLS where supported.

## 9. Secure Messaging

| App | Pricing | Identifier needed | Notes |
|---|---|---|---|
| [Signal](https://signal.org) | Free / OSS | Phone number (hidden via **usernames**) | Gold standard E2EE, minimal metadata (sealed sender) |
| [Molly](https://molly.im) | OSS | (Signal account) | Hardened Signal fork for Android |
| [SimpleX Chat](https://simplex.chat) | OSS | **None** (no user IDs at all) | Strongest metadata protection |
| [Threema](https://threema.ch) | Paid | None (random ID) | Swiss; E2EE; pay once |
| [Session](https://getsession.org) | OSS | None | Onion-routed, no phone number |
| [Briar](https://briarproject.org) | OSS | None | P2P over Tor, Wi-Fi or Bluetooth — works without internet |
| [Element](https://element.io) (Matrix) | OSS | Username | Federated; self-hostable; more metadata on servers |
| WhatsApp | Free | Phone number | E2EE content, but metadata goes to Meta |
| Telegram | Free | Phone number | **Not E2EE by default** (only Secret Chats); since 2024 shares IPs/phone numbers with authorities on valid legal requests |

Enable **disappearing messages**, registration lock/PIN, and check safety numbers for sensitive contacts.

**Proof, not promises:** Signal publishes its subpoena responses at [signal.org/bigbrother](https://signal.org/bigbrother) — the only data it could provide was the account creation date and the last connection date.

## 10. Email, Aliases & Encryption

### Private email providers
| Provider | Base | Notes |
|---|---|---|
| [Proton Mail](https://proton.me/mail) | Switzerland | E2EE between Proton users, PGP, Tor onion site, free tier |
| [Tuta](https://tuta.com) | Germany | E2EE incl. subject lines, own encryption (not PGP), free tier |
| [Mailbox.org](https://mailbox.org) | Germany | Privacy-focused, PGP support, paid |
| [Posteo](https://posteo.de) | Germany | Anonymous payment (cash), no personal data required, paid |

 **E2EE ≠ no logs.** Email providers can be legally ordered to start logging a *specific* account: Proton logged a French activist's IP after a Swiss order (2021); a German court forced Tutanota (now Tuta) to monitor one mailbox's unencrypted incoming mail (2020). Mitigation: always access privacy email via VPN/Tor. See [Proton's transparency report](https://proton.me/legal/transparency).

### Email aliases — one address per service
| Service | Pricing | Notes |
|---|---|---|
| [SimpleLogin](https://simplelogin.io) | Freemium / OSS | Part of Proton; custom domains; reply via alias |
| [addy.io](https://addy.io) | Freemium / OSS | Formerly AnonAddy; self-hostable |
| [Firefox Relay](https://relay.firefox.com) | Freemium | Email (+ phone masking in some countries) |
| [DuckDuckGo Email Protection](https://duckduckgo.com/email) | Free | Also strips email trackers |
| Apple Hide My Email | iCloud+ | Integrated in iOS/macOS |
| Own domain + catch-all | Paid (domain) | Any address @yourdomain — portable between providers |

Aliases stop spam, reveal which company leaked your data, and break cross-site linking by email.

### Temporary / disposable email
For one-off signups, downloads, and Wi-Fi portals — **never** for accounts you want to keep.

| Service | Pricing | Notes |
|---|---|---|
| [Guerrilla Mail](https://www.guerrillamail.com) | Free | Inbox lasts ~1 hour; can also send; scrambled address option |
| [Mail.tm](https://mail.tm) | Free | Private (password-protected) inboxes; API available |
| [10MinuteMail](https://10minutemail.com) | Free | Address expires after 10 min (extendable) |
| [Temp-Mail](https://temp-mail.org) | Freemium | Auto-generated inbox; apps for mobile |
| [Maildrop](https://maildrop.cc) | Free |  Public inboxes — anyone with the name can read |
| [Mailinator](https://www.mailinator.com) | Freemium |  Public inboxes on the free tier |
| [YOPmail](https://yopmail.com) | Free |  Public inboxes, kept 8 days |

**Temp mail vs. alias:**
| | Temp mail | Alias (SimpleLogin/addy.io) |
|---|---|---|
| Lifetime | Minutes–days | Permanent until you disable it |
| Password reset later |  Impossible |  Works |
| Privacy of inbox | Often public | Private, forwarded to you |
| Blocked by sites | Often | Rarely |
| Logging | Unverified claims; provider sees your IP | Provider sees forwarding metadata |

Use temp mail **over a VPN/Tor** — otherwise the temp-mail site sees your real IP.

### Encryption
- [GnuPG](https://gnupg.org) / Thunderbird built-in OpenPGP for PGP email.
- PGP encrypts the body — **not** sender, recipient, time, or (usually) subject.

## 11. Phone Numbers & SIMs

| Topic | Notes |
|---|---|
| SIM registration | Many countries require ID for SIM cards (most of the EU incl. Germany, Switzerland, much of Africa/Asia/Latin America); others don't (e.g. US, UK prepaid). Check local law. |
| Avoid giving your number | Signal usernames, Threema/SimpleX/Session (no number), email instead of SMS 2FA |
| 2FA | Use authenticator apps or FIDO2 keys — **SMS 2FA is vulnerable to SIM swapping** |
| Carrier protection | Set a SIM PIN and a port-out/account PIN with your carrier |

### Privacy eSIMs (virtual SIMs) — no ID, crypto payment
| Provider | What you get | Payment | Caveats |
|---|---|---|---|
| [Silent.Link](https://silent.link) | Pay-as-you-go global data eSIM (balance doesn't expire); optional inbound-only US/UK "identity" numbers | Bitcoin, Lightning, Monero (no cards) | Higher per-GB cost; traffic routed via Poland; plans sometimes sold out |
| PikaSim | Data eSIMs (country/regional/global); US numbers with calls/SMS; one-time SMS numbers | Lightning, BTC, Monero, Zcash, many coins, cards | Small packages cheap, larger ones pricier |
| [nadanada](https://nadanada.me) | Data eSIM plans; rental UK numbers for SMS | Lightning, BTC, Monero, stablecoins, cards | Fixed plans only |

### Travel eSIMs (data only, email signup)
| Provider | Notes |
|---|---|
| [Airalo](https://www.airalo.com) | Huge country coverage; card payment links to you |
| [Holafly](https://www.holafly.com) | Unlimited-data plans in many countries |
| [Saily](https://saily.com) | By Nord Security |

### Virtual numbers (VoIP / second-number apps)
| Service | Numbers | Notes |
|---|---|---|
| [JMP.chat](https://jmp.chat) | US / Canada | Real phone number delivered over XMPP (Jabber); open source; accepts crypto; works with any device |
| [MySudo](https://mysudo.com) | US (and some others) | Multiple "Sudo" profiles, each with its own number + email |
| [Hushed](https://hushed.com) | US, Canada, UK and more | Prepaid second numbers |
| [Firefox Relay](https://relay.firefox.com) phone masking | US / Canada | Forwarding mask for your real number |
| Google Voice | US | Free, but tied to your Google account → not private |
| Public "receive SMS online" sites | Various |  Avoid: codes are visible to everyone → anyone can take over the account; numbers are shared and recycled |

### Limits of virtual SIMs & numbers
- **The mobile carrier still sees your device's IMEI and the cell towers you connect to** — an eSIM hides your *name*, not your *device* or *location*. Using a fresh eSIM in a phone previously used with your real SIM links them via IMEI.
- Many banks, messengers and platforms **reject VoIP numbers**.
- **Numbers get recycled** — don't use a temporary number for accounts you need to recover later.
- Card payments link the purchase to you; crypto exchanges with KYC do too.
- Add a VPN on top for network-level privacy.
- **Laws:** many countries require ID-registered SIMs for domestic numbers; creating bulk/fake accounts with temporary numbers breaks platform rules and, in some countries, the law.

## 12. Mobile Operating Systems & App Stores

| OS | Devices | Notes |
|---|---|---|
| [GrapheneOS](https://grapheneos.org) | Google Pixel | Best-in-class security & privacy: sandboxed Google Play (optional), Storage/Contact Scopes, network permission toggle, duress PIN, auto-reboot. A non-Pixel partner device was postponed to 2027. |
| iOS / iPadOS | iPhone, iPad | Strong security; enable **Lockdown Mode** (high-risk), **Advanced Data Protection** (not available to new UK users), App Privacy Report |
| [/e/OS](https://e.foundation) | Many | De-Googled, user-friendly; weaker security than GrapheneOS |
| [iodéOS](https://iode.tech) | Several | De-Googled with built-in tracker blocking |
| LineageOS | Many | Good for old devices; usually no locked bootloader → weaker physical security |
| CalyxOS | Pixel |  Paused since mid-2025 — migrate |

### App sources
| Source | Notes |
|---|---|
| [F-Droid](https://f-droid.org) | Open-source apps; threatened by Android developer verification (§0) |
| [Obtainium](https://github.com/ImranR98/Obtainium) | Install/update apps directly from GitHub/GitLab releases |
| [Aurora Store](https://auroraoss.com) | Anonymous Google Play client |

### Settings checklist (any phone)
Review app permissions (location "while using" + approximate, microphone, camera, contacts, nearby devices) · disable ad ID · lock-screen notifications hidden · strong alphanumeric passcode · auto-updates on · remove unused apps.

## 13. Desktop Operating Systems

| OS / Tool | Notes |
|---|---|
| [Qubes OS](https://www.qubes-os.org) | Security by compartmentalization; disposable VMs; Whonix integration |
| [Tails](https://tails.net) | Amnesic Tor OS from USB |
| Linux (Fedora, Debian, etc.) | Little telemetry; good privacy defaults |
| Windows | Use local account where possible; minimize diagnostic data; disable advertising ID, activity history, location; [O&O ShutUp10++](https://www.oo-software.com/en/shutup10) for telemetry settings |
| macOS | Disable analytics sharing, review Location Services & Privacy settings, FileVault on |

## 14. Firewalls & Network-Level Blocking

| Tool | Platform | Notes |
|---|---|---|
| [Portmaster](https://safing.io) | Windows, Linux | Per-app network monitor & firewall, DNS protection |
| [OpenSnitch](https://github.com/evilsocket/opensnitch) | Linux | Interactive outbound firewall |
| [LuLu](https://objective-see.org/products/lulu.html) | macOS | Free outbound firewall |
| [Little Snitch](https://www.obdev.at/products/littlesnitch) | macOS | Paid, very detailed |
| [OpenWrt](https://openwrt.org) | Routers | Open router firmware; VPN/DNS for the whole network |
| Pi-hole / AdGuard Home | Network | §8 |

## 15. Files, Photos & Metadata

| Tool | Pricing | Notes |
|---|---|---|
| [ExifTool](https://exiftool.org) | OSS | View/remove all metadata: `exiftool -all= photo.jpg` |
| [mat2](https://0xacab.org/jvoisin/mat2) | OSS | Metadata removal for many formats (included in Tails) |
| [Scrambled Exif](https://gitlab.com/juanitobananas/scrambled-exif) | OSS | Android: strip metadata when sharing |
| Office "Inspect Document" / PDF tools | Built-in | Remove author, comments, revision history |
| [DEDA](https://github.com/dfd-tud/deda) | OSS | Detect/anonymize printer tracking dots (yellow dots on color prints) |

**Visual leaks:** reflections, street signs, window views, documents, screens, unique objects, faces of others. Crop and blur before posting; posting later rather than live hides real-time location.

## 16. Encryption & Private Storage

| Tool | Pricing | Notes |
|---|---|---|
| [VeraCrypt](https://www.veracrypt.fr) | OSS | Encrypted containers/drives; hidden volumes |
| [Cryptomator](https://cryptomator.org) | OSS | Client-side encryption for any cloud |
| [age](https://github.com/FiloSottile/age) | OSS | Simple modern file encryption |
| [Proton Drive](https://proton.me/drive) | Freemium | E2EE cloud |
| [Tresorit](https://tresorit.com) | Paid | Swiss E2EE cloud (business-focused) |
| [Filen](https://filen.io) | Freemium | German E2EE cloud |
| [Ente Photos](https://ente.io) | Freemium / OSS | E2EE Google Photos alternative |
| iCloud Advanced Data Protection | Built-in | E2EE for most iCloud data (not in UK for new users) |
| Full-disk encryption | Built-in | BitLocker / FileVault / LUKS / phone encryption with strong passcode |

Password manager + passkeys/FIDO2 for every account (see **system-hardening.md** §14).

### Ephemeral file & text sharing
| Tool | Pricing | Notes |
|---|---|---|
| [OnionShare](https://onionshare.org) | OSS | Share files, host a site, or chat directly from your computer over Tor — no third-party server |
| [PrivateBin](https://privatebin.info) | OSS | Zero-knowledge pastebin (server can't read pastes); self-host for no third-party logs; burn-after-reading |
| [magic-wormhole](https://github.com/magic-wormhole/magic-wormhole) | OSS | CLI: send a file to another computer with a short one-time code |
| [Wormhole](https://wormhole.app) | Free | Browser E2EE file transfer; links expire automatically |

## 17. Payments

| Option | Notes |
|---|---|
| Cash | Most private; some providers (Mullvad, IVPN, Posteo) accept cash by mail |
| Virtual / single-use cards | Bank or fintech virtual cards with merchant locks; Privacy.com (US only) |
| Prepaid cards | Regulated limits and often ID requirements |
| Cryptocurrency | **Bitcoin is pseudonymous, not anonymous** — every transaction is public and exchanges with KYC link it to you. Monero has stronger privacy by design. Tax and AML laws apply everywhere. |
| Gift cards | Some services accept them; limited |

## 18. Data Brokers & Footprint Removal

| Tool / Method | Pricing | Notes |
|---|---|---|
| GDPR **Art. 15** (access) & **Art. 17** (erasure) requests | Free | EU/EEA residents; similar rights in Switzerland (revDSG), UK GDPR, California (CCPA/CPRA), Brazil (LGPD), and others |
| [datarequests.org](https://www.datarequests.org) | Free | Generates GDPR access/erasure request letters |
| [f*ck Data Brokers](https://databrokers.dev/) | Free / optional paid | MIT-licensed local Python workflow; prepares and optionally sends registry-based requests through your own mailbox. It does not search broker sites or prove deletion, so review recipients and personal fields and verify outcomes. |
| [Big Ass Data Broker Opt-Out List](https://github.com/yaelwrites/Big-Ass-Data-Broker-Opt-Out-List) | Free | Step-by-step opt-outs (mainly US brokers) |
| [JustDeleteMe](https://justdeleteme.xyz) | Free | How hard it is to delete accounts on hundreds of sites |
| [Google "Results about you"](https://myactivity.google.com/results-about-you) | Free | Request removal of results with your contact info (availability varies by country) |
| [Incogni](https://incogni.com), DeleteMe, Optery | Paid | Automated broker removal (coverage differs by region; strongest in US/EU) |
| [Have I Been Pwned](https://haveibeenpwned.com) | Free | Breach exposure |

Also: delete old accounts, lock down social media profiles, remove yourself from public directories, ask friends not to tag you.

## 19. Compartmentalization & Pseudonymous Identities

Legitimate uses: journalism, activism, research, separating work and private life, protection from harassment.

| Rule | Why |
|---|---|
| One identity = one browser profile/container/VM | Prevents cookie & fingerprint overlap |
| Unique email alias + password per identity | Breaks account linking |
| Never reuse usernames, avatars, bios, or photos | Username and reverse-image searches link them instantly |
| Separate payment methods (or none) | Payment records are strong identifiers |
| Don't log into personal accounts from the pseudonymous setup (or vice versa) | IP/fingerprint/time overlap = link |
| Watch writing style, time zone, and activity times | Stylometry & activity patterns link accounts |
| Strip metadata from everything you share | §15 |
| Assume mistakes are permanent | Archives and screenshots outlive deletions |

**Pseudonymity ≠ impunity:** platforms and authorities can still link identities through legal requests, provider logs, or your own mistakes.

## 20. Test Your Privacy

| Test | What it checks |
|---|---|
| [Mullvad Connection Check](https://mullvad.net/check) | VPN status, DNS & WebRTC leaks (works for any VPN) |
| [ipleak.net](https://ipleak.net) | IP, DNS, WebRTC, torrent IP leaks |
| [dnsleaktest.com](https://www.dnsleaktest.com) | Which DNS servers you actually use |
| [BrowserLeaks](https://browserleaks.com) | Detailed fingerprint components |
| [EFF Cover Your Tracks](https://coveryourtracks.eff.org) | Tracker blocking & fingerprint uniqueness |
| [CreepJS](https://abrahamjuliot.github.io/creepjs) | Advanced fingerprinting & spoofing-detection |
| [AmIUnique](https://amiunique.org) | Fingerprint uniqueness vs. dataset |
| [check.torproject.org](https://check.torproject.org) | Confirms you're using Tor |

## 21. Global Legal Landscape

*Laws change often — verify before traveling or relying on a tool. Source mix: official reporting, Freedom House, and provider summaries.*

### VPN / circumvention legality
| Status | Countries (examples) |
|---|---|
| **Banned** | North Korea, Belarus, Turkmenistan, Iraq |
| **Only approved/registered VPNs** | China, Russia, Iran, Oman, Pakistan, Myanmar (proposed heavy penalties) |
| **Legal, but penalties for using VPNs for illegal/blocked content** | UAE (very high fines), Egypt, Vietnam, Turkey (VPN sites blocked) |
| **Legal with data rules** | India (2022 rule: VPN providers with Indian servers must keep user data 5 years → most removed Indian servers) |
| **Legal** | EU, Switzerland, UK, US, Canada, Australia, Japan, most democracies |

### Surveillance & data-retention context
| Region | Notes |
|---|---|
| **EU** | General data retention struck down by the EU Court of Justice (member states still try narrower versions); Chat Control debate (§0); GDPR rights |
| **UK** | Investigatory Powers Act (incl. technical capability notices — reason for Apple ADP withdrawal); Online Safety Act age checks |
| **US** | No general retention law; FISA Section 702 surveillance; subpoenas/warrants to providers; state age-verification laws |
| **Australia** | Mandatory metadata retention (2 years); Assistance and Access Act (TOLA); under-16 social media ban (Dec 2025) |
| **Switzerland** | Telecom retention under BÜPF; VÜPF expansion to VPN/email/messaging providers on hold (2026) |
| **Five / Nine / Fourteen Eyes** | Intelligence-sharing alliances. Matters less than **whether a provider logs** — a provider with no data has nothing to hand over |

## 22. Resources & Help

| Resource | Notes |
|---|---|
| [Privacy Guides](https://www.privacyguides.org) | Community-vetted tool recommendations — best general reference |
| [EFF Surveillance Self-Defense](https://ssd.eff.org) | Guides by scenario (journalists, activists, LGBTQ+ youth, etc.) |
| [Access Now Digital Security Helpline](https://www.accessnow.org/help) | Free 24/7 help for activists, journalists, human-rights defenders |
| [Freedom House — Freedom on the Net](https://freedomhouse.org/report/freedom-net) | Country-by-country internet freedom reports |
| [Citizen Lab](https://citizenlab.ca) | Research on spyware & censorship |
| [Techlore](https://techlore.tech) | Videos & courses on privacy |
| Domestic-violence tech-safety services | If someone you know is tracking you, contact local DV organizations — they help with stalkerware checks and safety planning |

## 23. Defunct / Changed

| Item | Status | Use instead |
|---|---|---|
| Mullvad OpenVPN | Removed Jan 15, 2026 | WireGuard (Mullvad app) |
| Mullvad port forwarding | Removed 2023 | AirVPN (if needed) |
| CalyxOS | Paused since mid-2025 | GrapheneOS, /e/OS, iodéOS |
| Skiff (mail/docs) | Shut down 2024 | Proton, Tuta |
| uBlock Origin on Chrome (MV2) | Removed | uBlock Origin Lite, Firefox + uBO, Brave |
| Apple ADP in the UK | Unavailable to new users since Feb 2025 | Cryptomator / third-party E2EE |
| Telegram "privacy" | 2024 policy shares IP/phone on legal requests | Signal, SimpleX |
| AnonAddy / Tutanota (names) | Renamed | addy.io / Tuta |
| "Swiss = safe" assumption | Weakened by VÜPF debate & provider relocations | Check actual server locations & logging |

## 24. Workflows

### A. Baseline privacy in one afternoon
1. Password manager + unique passwords; passkeys/FIDO2 on email, bank, Apple/Google account.
2. Switch browser (Brave / Firefox + uBlock Origin / Mullvad Browser); minimal extensions.
3. Encrypted DNS (Quad9 or Mullvad DNS) on phone and computer.
4. Signal for chats; enable disappearing messages; set a username.
5. Email aliases (SimpleLogin/addy.io/DDG) for new signups.
6. Phone: review permissions, approximate location, delete ad ID, randomized MAC on.
7. Rename devices to generic hostnames.
8. HIBP check; change reused passwords.

### B. Choose and verify a VPN
1. Define why you need it (public Wi-Fi? hide IP from sites? bypass censorship?).
2. Pick a provider with proven no-logs & anonymous signup (§3).
3. Enable kill switch and leak protection.
4. Test at mullvad.net/check, ipleak.net, dnsleaktest.com (VPN on and off — compare).
5. Re-test after OS/app updates.

### C. Using Tor safely
1. Download Tor Browser only from torproject.org; verify signature if high-risk.
2. Set Security Level to Safer/Safest for sensitive work.
3. No logins to personal accounts, no extensions, no torrents.
4. Use bridges if Tor is blocked or if Tor use itself is risky.
5. For high-risk work: Tails or Qubes-Whonix instead of a normal OS.

### D. Separate pseudonymous identity (research/journalism/activism)
1. Threat model: who would want to link it to you, and what resources do they have?
2. Dedicated environment: Tails, a Whonix VM, or at minimum a separate browser profile + VPN/Tor.
3. New email alias/provider created **inside** that environment; no phone number where possible.
4. Fresh username, avatar, and bio — no reuse.
5. Keep posting times and writing style neutral; strip metadata from all uploads.
6. Never cross-login between real and pseudonymous accounts.

### E. Traveling to a restrictive country
1. Check local laws on VPNs, encryption, and specific apps (§21, Freedom on the Net).
2. Install circumvention tools **before** departure (Tor + bridges, Amnezia/Outline, provider stealth modes).
3. Bring a minimal travel device; back up and remove sensitive data; use strong passcodes and turn devices off before border crossings.
4. Expect messaging apps to be blocked — set up alternatives and tell contacts in advance.
5. Know that device searches at borders are legal in many countries.

### F. Shrink an existing footprint
1. Search your name, usernames, emails, phone (see **osint-tools-in-depth.md** §22 workflow D).
2. Delete unused accounts (JustDeleteMe); lock down remaining profiles.
3. Send data-broker opt-outs / GDPR erasure requests; consider a paid removal service.
4. Request search-result removals (Google "Results about you").
5. Move remaining accounts to aliases; repeat checks every 3–6 months.

---

<div align="center">

**Author / Gresa Hisa**

</div>
