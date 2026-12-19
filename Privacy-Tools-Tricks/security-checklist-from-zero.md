# Security & Privacy Checklist — Starting From Zero (High-Risk)

A step-by-step action list for a high-profile person, in the order that gives the most protection fastest. Tick items off as you go. Section references (§) point to **privacy-and-anonymity-tools.md** (High-Risk Edition).

> **Order matters.** Add hardware keys *before* removing SMS 2FA. Give contacts your Signal username *before* deleting WhatsApp. Save recovery codes *before* changing account security. Don't try to do everything in one day — follow the phases.

---

## Phase 0 — Prepare (1–2 hours)

- [ ] **List your accounts**: email addresses, Apple Account, bank, government portals, social media, party/parliament systems, cloud storage, domain registrar.
- [ ] **List your devices**: phones, laptops, tablets, smartwatches, home router, smart-home devices.
- [ ] **List who has access**: staff, family members, shared accounts, shared passwords.
- [ ] **Write down incident contacts** (§21): parliament/party security service, national CERT/cyber agency, [Access Now Helpline](https://www.accessnow.org/help), a trusted IT person.
- [ ] **Order equipment** (see [Shopping list](#shopping-list)) — at minimum **two hardware security keys** per person.

## Phase 1 — Today (2–3 hours): stop account takeover & harden the phone

Your email account and phone number are the master keys to everything else — secure them first.

- [ ] **Update everything**: phone OS, apps, laptop OS, browser.
- [ ] **Set up a password manager** — [Bitwarden](https://bitwarden.com) or [KeePassXC](https://keepassxc.org). Master password = passphrase of 6+ random words, written down once and stored in a safe place.
- [ ] **Primary email account**:
  - [ ] new unique password from the password manager
  - [ ] add **both hardware keys** (when they arrive; until then use an authenticator app — [Ente Auth](https://ente.io/auth) or [Aegis](https://getaegis.app))
  - [ ] save recovery codes on paper, offline
  - [ ] remove SMS and phone number as recovery/2FA
  - [ ] check **forwarding rules, filters, app passwords, connected apps, active sessions** — delete anything unknown
- [ ] **Apple Account** (if iPhone): new password · security keys (when available) · **Stolen Device Protection** on.
- [ ] **Phone**:
  - [ ] alphanumeric passcode ≥ 10 characters
  - [ ] **Lockdown Mode** on (iPhone/iPad/Mac) — or plan a move to GrapheneOS (Phase 3)
  - [ ] **Advanced Data Protection** on (where available)
  - [ ] lock-screen notification previews off; no widgets/Control Center when locked
  - [ ] AirDrop off, Bluetooth off when not needed, forget public Wi-Fi networks
  - [ ] delete every app you don't really need
- [ ] **Carrier**: set a **port-out / account PIN** and a **SIM PIN** (call your provider or use their portal).
- [ ] **Signal** (§5): install · create a username · Phone number → *Who can find me* = Nobody · **Registration Lock** on · **Always relay calls** on · default disappearing messages (check records rules for official business first).
- [ ] **Tell key contacts your Signal username**, then **delete WhatsApp and Telegram** from your primary phone.
- [ ] **New habit: reboot your phone every day.**

## Phase 2 — This week: lock down all accounts & devices

### Accounts
- [ ] Change passwords on your **top 20 accounts** using the password manager (bank, social media, cloud, government portals first).
- [ ] Add **hardware keys** wherever supported; authenticator app where not; **remove SMS 2FA everywhere**.
- [ ] Remove your **phone number** as account-recovery option on all accounts.
- [ ] Protect the password manager itself with a hardware key.
- [ ] Store the **second hardware key + recovery codes** in a safe or bank deposit box.
- [ ] Check all addresses on [Have I Been Pwned](https://haveibeenpwned.com) and set up alerts; change any leaked/reused passwords.

### Email & identity separation
- [ ] Create a **private email** (Proton Mail / Tuta / Posteo) separate from official and campaign addresses (§6).
- [ ] Set up **aliases** ([SimpleLogin](https://simplelogin.io) or [addy.io](https://addy.io)) — one alias per service from now on.
- [ ] Decide which identity uses which email, phone, browser profile: **official · campaign/party · private**.
- [ ] Social media: hardware keys, staff get their **own delegated access**, never your password.

### Network & browsing
- [ ] Install a VPN on all devices — [Mullvad](https://mullvad.net) or [IVPN](https://www.ivpn.net) (§7); enable **kill switch / block connections without VPN**.
- [ ] Test it: [mullvad.net/check](https://mullvad.net/check) and [ipleak.net](https://ipleak.net).
- [ ] Encrypted DNS: [Quad9](https://quad9.net) or Mullvad DNS (§9).
- [ ] Browser: [Brave](https://brave.com), [Mullvad Browser](https://mullvad.net/browser) or [LibreWolf](https://librewolf.net); only uBlock Origin; remove all other extensions.
- [ ] Separate browser profiles per identity.

### Laptop
- [ ] Full-disk encryption on (FileVault / LUKS).
- [ ] macOS: **Lockdown Mode** on; standard user account for daily work.
- [ ] Install [**Dangerzone**](https://dangerzone.rocks) — rule from now on: **no unexpected attachment is opened directly**.
- [ ] Outbound firewall: [LuLu](https://objective-see.org/products/lulu.html) (macOS) / [OpenSnitch](https://github.com/evilsocket/opensnitch) (Linux).

### Device identifiers
- [ ] Rename devices to generic names (not "Firstname's iPhone").
- [ ] Wi-Fi: Private/rotating MAC address on.
- [ ] Location: "while using" + approximate only; camera location tagging off.

### Backups
- [ ] Encrypted backup of important files ([Cryptomator](https://cryptomator.org) / [VeraCrypt](https://www.veracrypt.fr)) to an external drive kept offline; second copy in E2EE cloud (§15).

## Phase 3 — Weeks 2–4: separation, doxxing protection, people

### Devices per role
- [ ] **Separate phones** for official/government and private life (and campaign if relevant). Never mix accounts.
- [ ] Private phone: iPhone with Lockdown Mode **or** Pixel with [GrapheneOS](https://grapheneos.org) (§3) — set auto-reboot, USB-C charging-only when locked, duress PIN.
- [ ] Optional: privacy data eSIM in a separate device for sensitive private contacts (§12 — understand the IMEI limits first).

### Doxxing & physical safety (§16)
- [ ] Start **data-broker removal** ([DeleteMe](https://joindeleteme.com) / [Optery](https://www.optery.com) or manual opt-outs).
- [ ] Send **data-protection access/erasure requests** (GDPR / revDSG / local equivalent) to companies holding your data — [datarequests.org](https://www.datarequests.org).
- [ ] Request **address disclosure blocks** in resident/voter/company registries for you and your household.
- [ ] Remove phone-directory listings.
- [ ] Review public photos: house, car plates, street views, children's schools, routines — delete or ask others to remove.
- [ ] Inform local police that you're a public figure at risk (swatting, threats).

### Home network
- [ ] Router: new admin password, firmware update, WPA3, guest network for visitors and smart devices.
- [ ] Remove smart speakers/cameras from rooms used for sensitive conversations.

### Family (they are part of your attack surface)
- [ ] Partner/children: password manager, 2FA/keys, Signal, private social profiles, no geotags, no real-time posting.
- [ ] Explain tracker risks; enable tracker alerts (iPhone built-in; [AirGuard](https://github.com/seemoo-lab/AirGuard) on Android).
- [ ] Agree on **code words** for urgent calls/messages (deepfakes, kidnapping scams).

### Staff
- [ ] Every staff member has **individual accounts** and only the access they need.
- [ ] Hardware keys for staff with access to your accounts.
- [ ] **Offboarding checklist**: revoke access the same day someone leaves.
- [ ] Phishing awareness briefing; **callback rule** for any unusual request (money, access, meetings, documents).
- [ ] Code words / verification process with staff (§18).

### Institutions & legal
- [ ] Meet your **parliament/party security service** and register with your **national CERT** if they offer programs for officials.
- [ ] Check **records/archiving law** before using disappearing messages for official business.

## Phase 4 — Months 2–3: advanced protection

- [ ] Create a **Tails USB** for sensitive research and communication (§8).
- [ ] Consider **Qubes OS** on a dedicated laptop for handling untrusted documents.
- [ ] Build a **travel kit**: travel phone + laptop (minimal data), USB data blockers, Faraday bag, privacy screen (§17).
- [ ] **Spyware baseline check** — [MVT](https://github.com/mvt-project/mvt) / [iVerify](https://iverify.io), ideally a professional forensic assessment (§20).
- [ ] Delete old, unused accounts ([JustDeleteMe](https://justdeleteme.xyz)).
- [ ] Write an **incident response plan**: who calls whom, which device is "clean", public statement templates (spyware, account takeover, deepfake, doxxing) — see §24 workflows.
- [ ] Professional **threat-model review** with a security firm or your institution.

---

## Ongoing routines

### Daily
- [ ] Reboot your phone.
- [ ] Install updates the same day they appear.
- [ ] No unexpected attachments opened directly — Dangerzone or a separate device.
- [ ] Verify unusual requests via callback/Signal.

### Weekly
- [ ] Check Signal **Linked devices**.
- [ ] Review login alerts / active sessions on main accounts.
- [ ] Check for trackers when traveling or after events.

### Monthly
- [ ] Review installed apps and permissions; delete what you don't use.
- [ ] Check email forwarding rules, connected apps, recovery options.
- [ ] Test a backup restore.
- [ ] HIBP / breach alerts reviewed.

### Quarterly
- [ ] Re-run data-broker removals; search your name + address.
- [ ] Review staff and family access; remove what's no longer needed.
- [ ] Practice the incident plan (tabletop exercise with your team).
- [ ] Review your threat model — new role, new opponents, upcoming elections or travel?

### Before / after travel
- [ ] Before: legal check of destination, travel devices prepared, primary devices stay home, devices off at borders, biometrics off.
- [ ] After: wipe travel devices, rotate passwords used abroad.

### If something happens
- [ ] **Spyware notification** → don't reset, Lockdown Mode, call security service + Access Now (§24 B).
- [ ] **Phone shows "No service" unexpectedly** → call carrier from another phone immediately (§24 C).
- [ ] **Doxxing / threats** → document, report, inform household and police (§24 F).

---

## Shopping list

| Item | Quantity | Why |
|---|---|---|
| Hardware security keys ([YubiKey](https://www.yubico.com) / [Nitrokey](https://www.nitrokey.com)) | 2 per person (you, partner, key staff) | Phishing-proof login; one carried, one stored safely |
| Separate phone for private life | 1 | Role separation; iPhone (Lockdown Mode) or Pixel (GrapheneOS) |
| Travel phone + travel laptop | 1 each | Clean devices for high-risk trips |
| External encrypted backup drive | 2 | Offline backups, one stored off-site |
| USB data blockers | 2–3 | Safe charging in hotels, airports, events |
| Faraday bag | 1–2 | Phones out of signal range in sensitive meetings |
| Privacy screen filter | 1 per laptop | Against shoulder-surfing on trains/planes |
| Home safe | 1 | Backup keys, recovery codes, passphrase |
| Webcam covers | as needed | Physical camera blocking |

---

## Quick score: where am I?

| Level | You have done |
|---|---|
|  Exposed | Phase 0 only |
|  Basic | Phase 1 complete |
|  Solid | Phases 1–2 complete |
|  Strong | Phases 1–3 complete + daily/weekly routines |
|  High-risk ready | All phases + professional review + practiced incident plan |

---

<div align="center">

**Author / Gresa Hisa**

</div>
