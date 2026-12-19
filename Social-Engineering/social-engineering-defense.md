# Resisting Social Engineering — Extensive Defensive Guide (High-Risk)

A complete defensive program against manipulation for a high-profile person, their office, campaign, and family: psychology, red flags, verification protocols, technical controls that make manipulation fail, role-specific rules, election and event risks, incident playbooks, tabletop exercises, and metrics.

> **Focus:** recognizing and stopping manipulation. Attack patterns are described only as far as needed to recognize them. Pair this with **security-checklist-from-zero.md** and **privacy-and-anonymity-tools.md** (High-Risk Edition).

---

## Contents

1. [Why This Matters at Your Level](#1-why-this-matters-at-your-level)
2. [The Three Core Rules](#2-the-three-core-rules)
3. [Why Smart People Fall for It — and the Counter for Each Trigger](#3-why-smart-people-fall-for-it--and-the-counter-for-each-trigger)
4. [Red Flags](#4-red-flags)
5. [The Verification Protocol](#5-the-verification-protocol)
6. [What to Say: Defender Scripts](#6-what-to-say-defender-scripts)
7. [Never-Do List](#7-never-do-list)
8. [By Channel](#8-by-channel)
9. [AI Voice & Deepfakes](#9-ai-voice--deepfakes)
10. [Risks Specific to Politicians & Public Figures](#10-risks-specific-to-politicians--public-figures)
11. [Election Periods](#11-election-periods)
12. [Events, Travel & Public Appearances](#12-events-travel--public-appearances)
13. [Reduce What Attackers Can Learn About You](#13-reduce-what-attackers-can-learn-about-you)
14. [Technical Controls That Make Manipulation Fail](#14-technical-controls-that-make-manipulation-fail)
15. [Role-Based Rules](#15-role-based-rules)
16. [Office Policies to Put in Writing](#16-office-policies-to-put-in-writing)
17. [Decision Tree](#17-decision-tree)
18. [Incident Playbooks](#18-incident-playbooks)
19. [Lessons From Real Cases](#19-lessons-from-real-cases)
20. [Tabletop Exercises](#20-tabletop-exercises)
21. [Training Program & Metrics](#21-training-program--metrics)
22. [Self-Assessment](#22-self-assessment)
23. [Where to Report & Get Help](#23-where-to-report--get-help)
24. [Pocket Card](#24-pocket-card)

---

## 1. Why This Matters at Your Level

- Your **name, voice, face, staff, schedule and network are public** — attackers can research you cheaply.
- You are a **gateway**: to party data, donor lists, constituent data, government systems, and other officials who trust you.
- Attackers range from scammers to **state-linked groups** with time, money, and patience for multi-week approaches.
- Technical defenses (hardware keys, Lockdown Mode) remove many paths — so attackers increasingly target **people around you**: staff, volunteers, family, helpdesks, carriers.
- AI makes **convincing voice, video and text cheap** — "I recognized the voice" is no longer verification.

## 2. The Three Core Rules

1. **Verify out-of-band.** Never act on a request through the channel it arrived on. Use a contact method you already had *before* the request.
2. **Separate urgency from action.** Urgent feelings are a signal to slow down, not speed up. Real emergencies survive a 5-minute callback.
3. **Make security procedural, not personal.** Rules apply to everyone, including you. "It's policy" removes awkwardness and protects people from pressure.

## 3. Why Smart People Fall for It — and the Counter for Each Trigger

Manipulation exploits normal, healthy instincts. Knowing which instinct is being pulled is half the defense.

| Trigger | Why it works | Your counter |
|---|---|---|
| **Authority** | We're trained to cooperate with senior people, officials, IT, police | Authority is easy to claim. Verify the *person* via official channels; real authorities accept verification |
| **Urgency / time pressure** | Stress narrows thinking and skips checks | "Urgent" = mandatory pause. Ask: what actually breaks if this waits 10 minutes? |
| **Fear** | Threats of scandal, leaks, account loss, legal trouble trigger fight-or-flight | Fear messages get the same verification as any other. Contact your security/legal team, not the sender |
| **Helpfulness** | Staff want to solve problems, especially for a principal | Being helpful = following the process. Train staff that verification *is* helping |
| **Reciprocity** | A favor, gift, or useful info creates a sense of obligation | Gifts and favors don't change rules. Log gifts; no access or information in return |
| **Liking / rapport** | Friendly, flattering, similar-seeming contacts lower guard over weeks | Rapport isn't identity. Long friendly contact followed by an unusual request is a classic pattern |
| **Social proof** | "Your colleagues already did this", "everyone's using this link" | Check with those colleagues directly |
| **Commitment / consistency** | Small yeses lead to bigger yeses | Each request is evaluated alone; earlier cooperation doesn't oblige you |
| **Curiosity** | Leaks, "you were mentioned", exclusive documents | Curiosity bait is a top attachment lure — Dangerzone or don't open |
| **Scarcity / exclusivity** | "Only you", "limited invitation", "last chance" | Exclusive offers get extra scrutiny, not less |
| **Fatigue / overload** | Busy, tired, traveling people skip checks; repeated prompts wear you down | Don't decide security questions when exhausted; hardware keys end "prompt fatigue" |
| **Secrecy** | "Don't tell anyone" isolates you from people who'd spot the scam | Secrecy requests are themselves a red flag — tell your security contact |

## 4. Red Flags

**One flag = slow down. Two or more = assume manipulation until verified.**

### In the request
- Codes, passwords, sign-in approvals, recovery steps
- Money transfers, changed bank details, gift cards, crypto
- Documents, donor/constituent lists, schedules, travel plans
- Installing software, apps, extensions, profiles, "updates"
- Remote access, screen sharing, "let me check your device"
- Bypassing a normal process "just this once"

### In the delivery
- New number, new email, new account "from" a known person
- Slight domain/name differences; display name doesn't match address
- Unusual time (night, weekend, during travel or a crisis)
- Request to switch apps or move to a "more secure" channel
- Poor audio/video combined with an urgent ask
- Attachment or login link you didn't expect

### In the behavior
- Urgency, secrecy, flattery, fear, guilt
- Irritation or escalation when you want to verify
- Name-dropping senior people instead of using official processes
- Detailed knowledge of you (from public sources) used to build trust quickly
- Story keeps changing when you ask questions

**Strongest single signal: resistance to verification.**

## 5. The Verification Protocol

| Situation | Protocol |
|---|---|
| **Any unexpected request** | Callback via a number/Signal contact saved *before* this request, or the organization's official switchboard |
| **Money, access, credentials, documents** | **Two-person rule**: a second trusted person verifies and approves; written record |
| **Urgent call/video from someone you know** | **Code word / challenge question** agreed in person; or end the call and call back |
| **New number/account from a known person** | Treat as a stranger until confirmed on the old channel or in person |
| **Signal** | Verify safety numbers in person with key contacts; a changed safety number + urgent request = stop |
| **Links** | Don't click; open the known website/app manually |
| **Attachments** | Verify sender first; open only in **Dangerzone** or on a separate device |
| **"Security alerts"** | Check inside official app/settings/website yourself — never via the message |
| **Invitations / interviews** | Find the organization independently; contact via its official website; confirm the person works there |
| **Bank detail changes** (vendors, venues, donors) | Call the known contact on a number from earlier records — never from the change request |
| **IT / helpdesk requests** | Call your IT via the known internal number; IT never needs your password or codes |
| **Government / police contact** | Call the agency's official public number and ask to be connected |

### Code words — how to do them right
- Agree **in person**, never by message or email.
- Different code words for family vs. staff.
- Rotate after staff changes and every few months.
- Use **challenge questions** with non-public answers as a backup ("What did we eat after the debate in March?").
- A caller who "forgot" the code word gets a callback, not an exception.

## 6. What to Say: Defender Scripts

Short phrases that make verification easy and non-confrontational:

| Situation | Say |
|---|---|
| Unexpected urgent request | "Understood. Our policy is that I confirm everything via a callback. I'll call you back right away on the number I have." |
| Caller refuses callback | "Then I can't proceed. Please contact our office through the official number." — then report it. |
| Someone claims to be IT/support | "I'll call the helpdesk directly and reference this. What's your name and ticket number?" |
| Journalist/researcher with a link | "Please send the questions in the message body. I don't open links or attachments from new contacts." |
| "Senior official" on a new number | "Happy to talk — I'll confirm via your office first." |
| Family emergency call | "What's our code word?" / "I'll call you back on your number right now." |
| Request to keep it secret | "I don't keep security-relevant requests secret from my team. If it's legitimate, that's no problem." |
| Pressure, anger, threats | End the conversation politely. Pressure confirms it's a scam. |

## 7. Never-Do List

-  Share any **login, 2FA, recovery, or verification code** — no legitimate organization asks.
-  Approve a **sign-in prompt or tap a security key** for a login you didn't start.
-  **Install** apps, software, extensions, certificates, or configuration profiles on request.
-  Give **remote access** or share your screen with someone who contacted you.
-  **Transfer money** or change payment details based on a message, call or video alone.
-  **Move conversations** to a new app/number on request without verification.
-  **Disable security** (Lockdown Mode, 2FA, VPN, antivirus) because someone says it's necessary.
-  **Confirm schedules, addresses, travel, or family details** to unverified contacts.
-  **Plug in** unknown USB sticks, chargers, or devices; scan unknown QR codes for logins.
-  **Forward** a suspicious message to colleagues asking "is this real?" — forward it to security instead.
-  **Make exceptions** for VIPs — including yourself.

## 8. By Channel

### Email
| Watch for | Defense |
|---|---|
| Look-alike domains (letter swaps, extra words, different TLD) | Check the actual address, not the display name |
| Reply-chain hijacks (real old thread, new malicious link) | Unexpected link in an old thread = verify |
| "Shared document" or "secure message" login pages | Hardware keys + password manager won't autofill on fake domains — a warning sign |
| Attachments (PDF, Office, archives, calendar invites) | Dangerzone; verify sender first |
| "Your mailbox is full / password expires" | Ignore; check in your real account settings |

### Messengers (Signal, SMS, others)
| Watch for | Defense |
|---|---|
| "Hi, it's [colleague], new number" | Verify on old number / in person |
| Group invites from unknown people | Don't join; check with the supposed organizer |
| Message requests with links | Don't click; Lockdown Mode limits link previews |
| "Signal/Apple support" messages | These services don't contact you for codes |

### Phone calls
| Watch for | Defense |
|---|---|
| Caller ID showing your bank, carrier, police, or office | Caller ID can be faked → hang up, call the official number |
| Cloned voice of someone you know | Code word / callback |
| Questions that seem harmless (schedule, assistant's name, travel) | Don't confirm details to unverified callers |

### Video calls
| Watch for | Defense |
|---|---|
| Surprise meeting with "senior" participants | Confirm meetings in advance via known staff/protocol offices |
| Poor quality + urgent decisions | Pause, end call, verify |
| Request to keep camera off while they're "on the move" | Verify via separate channel |

### Social media & professional networks
| Watch for | Defense |
|---|---|
| Fake journalists, researchers, recruiters, donors | Check account age, history, mutual contacts; contact employer directly |
| Cloned profiles of people you know | Report; verify via known channel |
| Direct messages with "documents" or "petitions" | No downloads or login links |

### In person
| Watch for | Defense |
|---|---|
| "Technicians", couriers, visitors without appointment | Appointments only; escort; verify with IT/security |
| Tailgating into offices | Every person badges in; staff may challenge politely |
| Gifts containing electronics | Hand to security; don't connect |
| Devices left unattended at events | Never leave phones/laptops alone |

### Carriers, banks, helpdesks (attacks *against your accounts via others*)
| Watch for | Defense |
|---|---|
| Someone convincing your carrier to move your number | Port-out PIN; no SMS-based recovery |
| Someone convincing a helpdesk to reset your account | Ask your IT to require strict identity checks for resets of your accounts |
| Bank phone support | Set a phone-banking password; ask bank to flag your account for extra verification |

## 9. AI Voice & Deepfakes

**Assume voice and video of public figures can be faked convincingly.** Your speeches and interviews provide ample training material.

| Principle | Practice |
|---|---|
| Recognition is no longer verification | Never treat "it sounded/looked like them" as proof |
| Detection tools are unreliable | Don't depend on AI-detectors; depend on **process** (callback, code words) |
| Context beats pixels | Ask: is this request normal for this person, channel, and time? |
| Pre-agree verification | Code words with staff, family, and close colleagues — agreed in person |
| Protect your own image | Publish official channels; sign official media with Content Credentials (C2PA) where possible |
| Prepare for fakes of *you* | Rapid-response plan: who verifies, who publishes the denial, which channels, evidence preservation |

**Tells that *may* appear** (helpful but never sufficient): lip-sync drift, odd blinking, artifacts at hairline/ears/glasses, flat emotion, unnatural pauses, background noise that doesn't match, refusal to move the camera or turn their head. Absence of tells proves nothing.

## 10. Risks Specific to Politicians & Public Figures

| Pattern | Recognize it by | Defense |
|---|---|---|
| **Impersonation of senior officials** | Contact from a "minister/leader/official" via new account or messenger, often with AI voice | Verify via official offices/protocol; never act on unverified senior contacts |
| **Fake interview requests** | New "journalist", big outlet name, link to questions or "booking form" | Verify via the outlet's newsroom; questions in message body only |
| **Fake think-tank / conference invitations** | Flattering invitation, friendly weeks of rapport, then a document or login link | Independently confirm the organization and event |
| **Fake constituents / whistleblowers** | "Leaked documents", emotional story, urgency to act publicly | Treat material as untrusted (Dangerzone); involve legal/staff; verify before acting |
| **Kompromat setups** | Unusual meeting offers, donors, "business opportunities", private meetings | Formal processes for meetings/donors; never alone with unknown offers; staff present |
| **Fake security notices** | Account-lock, spyware, or "suspicious login" alerts with links | Check only in official settings/websites |
| **Targeting staff** | Aides receive requests "on behalf of" you | Staff rules (§15) and code words |
| **Targeting family** | Relatives contacted for schedules, photos, or with emergency scams | Family rules (§15) |
| **Long-game relationships** | Months of friendly contact before a single request | Evaluate requests independently of rapport |
| **Disinformation via your accounts** | Account takeover to post fake statements | Hardware keys on all social accounts; delegated staff access |

## 11. Election Periods

Risk peaks in the weeks before votes and during campaigns.

| Risk | Defense |
|---|---|
| Surge of phishing at campaign staff and volunteers | Short, repeated briefings; volunteers get minimal access |
| Fake polls, surveys, and "voter complaint" forms with links | Verify sender; no logins via links |
| **Deepfake audio/video released shortly before the vote** | Prepared rapid-response plan; pre-bunk ("expect fakes; here are our official channels"); relationships with platforms and media fact-checkers |
| Fake donation requests in your name | Publish official donation channels only |
| Impersonation accounts | Monitor; report quickly; verified accounts where available |
| Volunteer churn | Offboarding same day; shared accounts forbidden |
| Leaked or forged documents | Decoy-aware handling; legal review before responding |

## 12. Events, Travel & Public Appearances

| Situation | Practice |
|---|---|
| QR codes on posters, tables, badges | Don't use them for logins; type known addresses |
| Event Wi-Fi & charging stations | Phone hotspot + VPN; USB data blocker |
| "Event app" requests | Install only from official store after verifying with organizer |
| Selfie/photo requests | Be aware of screens, badges, documents, and devices visible in shots |
| Gifts, business cards with QR/NFC, USB giveaways | Hand electronics to security |
| Unknown helpers offering to carry/charge devices | Decline; devices stay with you or trusted staff |
| Hotels | Don't leave devices in rooms; "front desk" calls asking for card or room details → call front desk back via the main number |
| Abroad | Higher risk of approaches; see travel workflows in the privacy file |

## 13. Reduce What Attackers Can Learn About You

Every manipulation starts with research. Less public detail = weaker pretexts.

| Information | Reduce exposure |
|---|---|
| Staff names, roles, email format | Generic role addresses for public contact (press@, office@) |
| Org chart & who handles money/IT | Not public; staff profiles don't list internal responsibilities in detail |
| Schedules & travel | Publish after events, not before (except where legally required) |
| Personal phone/email | Never public; separate public office channels |
| Family details | Private profiles; no school, address, routines |
| Voice/video samples | Unavoidable for public figures → rely on code words |
| Home address & assets | Data-broker removal, registry suppression (privacy file §16) |
| Technology you use | Don't post screenshots of internal tools/apps |

## 14. Technical Controls That Make Manipulation Fail

Good controls turn a successful lie into a dead end.

| Control | What it stops |
|---|---|
| **Hardware security keys (FIDO2/passkeys)** | Credential phishing — a fake site can't use your key |
| **Password manager autofill** | Fails on look-alike domains → instant warning sign |
| **No SMS 2FA; port-out PIN** | SIM-swap takeovers |
| **Signal Registration Lock** | Account takeover via code theft |
| **DMARC `p=reject` on all your domains** | Exact spoofing of your own email domains |
| **Look-alike domain monitoring** ([dnstwist](https://github.com/elceef/dnstwist)) & defensive registration of obvious variants | Phishing domains imitating yours |
| **External-email banners** | Makes outside mail posing as internal obvious |
| **Attachment sandboxing / Dangerzone** | Malicious documents |
| **Protective DNS** (e.g. Quad9) | Many known phishing/malware domains |
| **Lockdown Mode** | Many message- and link-based exploits |
| **Strict helpdesk identity checks** for password/MFA resets (in-person or video + manager approval) | Helpdesk impersonation |
| **Payment controls**: two-person approval, vendor-bank changes verified by callback | Invoice and payment fraud |
| **Least privilege & just-in-time admin** | Limits damage when one person is fooled |
| **Delegated social-media access** (no shared passwords) | Account takeover via staff |
| **Login alerts & session reviews** | Early detection |
| **Easy "report phishing" button / address** | Fast reporting |

## 15. Role-Based Rules

### You (the principal)
- You follow the same rules as everyone — **no VIP exceptions**. Staff must be allowed to verify *you*.
- Never send urgent unusual requests via new channels; if you must, use the code word.
- Tell staff explicitly: "If I ever ask you to skip verification, assume it isn't me."

### Chief of staff / office manager
- Owns the policies (§16) and code-word rotation.
- Approves access changes; runs onboarding/offboarding.
- Leads drills and incident response.

### Scheduler / personal assistant
- Most targeted for schedule and location information.
- Confirms meetings only via known contacts; never shares schedules with unverified requesters.
- Verifies every meeting "added" by third parties.

### Press / communications
- Most exposed to fake journalists and interview requests.
- Verifies journalists through their newsroom; no links/attachments from new contacts.
- Controls social accounts via delegated access with hardware keys; monitors impersonation.
- Owns the deepfake rapid-response plan.

### Finance / treasurer
- Two-person approval for payments; callback for any bank-detail change.
- Donor-related requests verified; watch for unusual donations or refunds.
- Never pays from a message alone, regardless of who it appears to be from.

### IT / helpdesk
- Strict identity verification for resets, especially for the principal and senior staff.
- Never asks for passwords/codes; announce this to everyone.
- Maintains technical controls (§14) and reporting channel.

### Campaign volunteers
- Least trained, often most targeted → minimal access, short rules, clear reporting path.
- Personal devices: basic protections (updates, 2FA, Signal).

### Partner & adult family
- Family code word; callback rule.
- Never confirm your schedule/whereabouts to callers.
- Private profiles; no posting of locations or home.

### Children & teens
- Age-appropriate rules: tell a parent about strange contacts; no sharing of school, address, travel, or family photos.
- Code word for "someone says they're picking you up / Mum/Dad needs something".

## 16. Office Policies to Put in Writing

Signed by everyone, reviewed yearly:

1. **Callback policy** for all unusual requests.
2. **Two-person approval** for payments, access, password/MFA resets, sensitive data sharing.
3. **No sharing of passwords or codes** — ever, with anyone, including internally.
4. **Individual accounts only**; no shared logins.
5. **Code-word policy** (agreement in person, rotation, no exceptions).
6. **Visitor & technician policy** (appointments, escorts, IT verification).
7. **Information-sharing policy**: who may confirm schedules, travel, locations — and to whom.
8. **Device policy**: no unknown USB devices, no unapproved apps on work devices.
9. **Social media policy** for staff (what not to post about work, schedules, office).
10. **No-blame reporting policy**: report fast; no punishment for reporting a mistake.
11. **Onboarding & offboarding** checklists (same-day access removal).
12. **Incident response contacts** posted at every desk.

## 17. Decision Tree

```text
Request arrives
   │
   ├─ Expected and normal for this person/channel/time? ── yes ──► proceed normally
   │
   no
   │
   ├─ Involves codes, passwords, sign-in approval? ─────── yes ──► REFUSE. Report.
   │
   ├─ Involves money, access, documents, schedules,
   │  installing something, or bypassing process? ──────── yes ──► Callback + two-person rule
   │
   ├─ Urgent, secret, emotional, or channel switch? ────── yes ──► Pause. Callback on known contact.
   │
   ├─ Sender resists verification? ──────────────────────── yes ──► Treat as attack. Report.
   │
   └─ Verified via trusted channel? ─────────────────────── yes ──► Proceed and document
                                                             no ──► Do not proceed. Report.
```

## 18. Incident Playbooks

### A. Suspicious message received (not acted on)
1. Don't click, reply, or forward to colleagues.
2. Report to security/IT with the original (forward as attachment or screenshot incl. sender details).
3. If it impersonates someone, warn that person via a known channel.
4. Security checks whether others received it.

### B. Clicked a link / entered credentials
1. From a **clean device**: change the password; revoke all sessions.
2. Check account recovery options, forwarding rules, connected apps.
3. Report to security immediately.
4. If hardware keys are enforced, the attacker likely couldn't log in — still report.

### C. Shared a code or approved a prompt
1. Change password; revoke sessions; remove unknown devices/keys.
2. Report immediately; security reviews recent account activity.

### D. Opened a suspicious attachment / installed something
1. Disconnect from the network (Wi-Fi off, airplane mode).
2. **Don't wipe** — evidence matters.
3. Call security/CERT; use a different device meanwhile.

### E. Money sent
1. Call your bank **immediately** — speed determines recovery.
2. Report to police; preserve all messages and details.
3. Review payment approval process.

### F. Impersonation of you (account, voice, video)
1. Preserve evidence (archived links, screenshots with timestamps, files).
2. Report to the platform; request takedown.
3. Publish a short statement on official channels.
4. Warn staff, family, close contacts.
5. Inform security service; police if threats/fraud are involved.

### G. Staff member manipulated
1. Contain (revoke access, reset accounts).
2. Debrief without blame — find which control failed.
3. Fix the process; brief the whole team.

## 19. Lessons From Real Cases

| Case | What happened (short) | Lesson |
|---|---|---|
| **Podesta emails (US, 2016)** | A fake Google security alert led to a password being entered; a reply meant to warn ("illegitimate") reportedly went out as "legitimate" | Never act on security alerts via their link; hardware keys would have blocked the login |
| **German Bundestag (2015)** | Spear-phishing contributed to a major compromise of parliamentary systems | Parliaments are prime targets; attachment/link hygiene + segmentation |
| **Macron campaign (France, 2017)** | Staff mailboxes compromised via phishing; documents leaked just before the vote; the campaign had prepared decoy material | Expect leaks in the final days; prepare responses in advance |
| **Twitter (2020)** | Employees were manipulated by phone into giving access to internal tools; prominent accounts hijacked | Helpdesk/insider tools need strict verification; phone pretexts work on insiders |
| **Fake opposition-figure calls (2021)** | Several European MPs held video calls with an impersonator of a Russian opposition aide (first reported as a deepfake) | Pre-verify high-profile meetings via known offices |
| **Uber (2022)** | Repeated login prompts plus a message posing as IT led an employee to approve access | Hardware keys end prompt fatigue; IT never asks you to approve prompts |
| **MGM Resorts (2023)** | Attackers called the IT helpdesk impersonating an employee researched online; led to a costly ransomware incident | Strict helpdesk identity checks; limit public staff details |
| **Slovakia election (2023)** | Fake audio of a party leader spread days before the vote | Rapid-response plan; pre-bunking; platform contacts |
| **US primary robocall (2024)** | AI-cloned voice of the President told voters not to vote | Voters and supporters need to know official channels |
| **Arup, Hong Kong (2024)** | Employee joined a video call with deepfaked executives and transferred ~$25M | Video presence isn't verification; two-person payment approval with callback |
| **US Secretary of State impersonation (2025)** | AI voice/text messages via Signal impersonated the Secretary of State to reach foreign ministers and officials | Verify senior contacts via official offices; new accounts = strangers |

## 20. Tabletop Exercises

Run quarterly with the team. Each takes 20–30 minutes: present the situation, let people decide, then discuss.

| # | Situation | Correct response | Discussion questions |
|---|---|---|---|
| 1 | Late evening voice message "from you" to your assistant: send the donor list to a new email immediately | Refuse; callback to your known number; code word | What made it convincing? Who else could get this request? |
| 2 | A "journalist" from a major outlet sends interview questions via a document link | Ask for questions in the message body; verify via newsroom | How do we verify journalists quickly on deadline days? |
| 3 | "IT" calls a staff member to "reset your security key" and asks for a code | Hang up; call IT on known number; report | Does everyone know IT never asks for codes? |
| 4 | A convincing fake audio of you appears 48 hours before an election | Activate rapid-response plan | Who decides? Which channels? Who contacts platforms/media? |
| 5 | Your partner gets a call: your voice, "I've been in an accident, send money" | Code word / call you back | Does the family code word exist and work under stress? |
| 6 | A new volunteer asks for admin access to the social media accounts "to help tonight" | Deny; delegated access via process only | Who approves access? How fast is offboarding? |
| 7 | A venue sends "updated bank details" for an event payment | Callback via previous known contact; two-person approval | Where are the known contact details stored? |
| 8 | A colleague from another party messages from a new number proposing a confidential meeting | Verify via their office; meeting through official channels | How do we handle cross-party sensitive contacts safely? |

## 21. Training Program & Metrics

### Program
| Element | Frequency |
|---|---|
| Onboarding briefing (rules, reporting, code words) | Every new person, day one |
| 10-minute team update on current scams | Monthly |
| Tabletop exercise (§20) | Quarterly |
| Authorized phishing-awareness program run by your IT/security service | Ongoing |
| Code-word rotation | Quarterly / after staff changes |
| Policy review | Yearly |

### Metrics that matter
| Metric | Goal |
|---|---|
| **Reporting rate** (suspicious messages reported) | Up — more reports = more awareness |
| **Time to report** | Minutes, not hours |
| **Verification compliance** in drills | 100% for money/access requests |
| Accounts on hardware keys | 100% of staff and principal |
| Offboarding time | Same day |
| Repeat incidents of the same type | Zero |

Measure **behavior**, not blame. A team that reports quickly is safer than one that never makes mistakes on paper.

## 22. Self-Assessment

Answer honestly — every "no" is a task.

- [ ] Do I verify unusual requests via callback, even from people I know?
- [ ] Do my staff know they must verify **me**?
- [ ] Do code words exist with staff and family, agreed in person?
- [ ] Are all my accounts on hardware keys, with no SMS recovery?
- [ ] Does my carrier have a port-out PIN on my number?
- [ ] Is two-person approval required for payments and access changes?
- [ ] Is there a one-step way to report suspicious messages?
- [ ] Do we have a rapid-response plan for deepfakes of me?
- [ ] Is offboarding done the same day?
- [ ] Have we run a tabletop exercise in the last three months?
- [ ] Are my schedules, family details, and home address kept out of public view?
- [ ] Would I recognize resistance to verification as the main warning sign?

## 23. Where to Report & Get Help

| Where | What |
|---|---|
| Your parliament / party / ministry security service | First call for official accounts, staff, devices |
| National cyber agency / CERT (e.g. BACS/NCSC Switzerland, BSI Germany, NCSC UK, CISA US) | Phishing, impersonation, suspected state targeting |
| Police | Fraud, extortion, threats, money lost |
| Your bank | Payment fraud — immediately |
| Platform (Signal, email provider, social networks) | Impersonation, malicious messages |
| [Access Now Helpline](https://www.accessnow.org/help) | Digital-security help for civil society |

**Further reading:** [UK NCSC — phishing](https://www.ncsc.gov.uk/guidance/phishing) · [CISA — avoiding social engineering](https://www.cisa.gov/news-events/news/avoiding-social-engineering-and-phishing-attacks) · [Defending Digital Campaigns](https://defendcampaigns.org) · [Belfer Center — Cybersecurity Campaign Playbook](https://www.belfercenter.org/publication/cybersecurity-campaign-playbook) · [EFF Surveillance Self-Defense](https://ssd.eff.org) · [S-U-P-E-R.ch](https://www.s-u-p-e-r.ch)

## 24. Pocket Card

Print and keep at every desk and in every family member's wallet.

> **STOP — VERIFY — THEN ACT**
>
> 1. Urgent + unusual = **pause**.
> 2. **Call back** on a number you already had.
> 3. **Never** share codes or passwords. Never approve prompts you didn't start.
> 4. Money, access, documents → **two people** approve.
> 5. Ask for the **code word**. Familiar voice or face ≠ proof.
> 6. Links → type the address yourself. Attachments → Dangerzone.
> 7. Never install anything because someone asked.
> 8. Secrecy or pressure = **red flag**. Resistance to checking = **scam**.
> 9. No exceptions — not for VIPs, not for the boss.
> 10. Clicked something? **Report immediately — no blame.**

---

<div align="center">

**Author / Gresa Hisa**

</div>
