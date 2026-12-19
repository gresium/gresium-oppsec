# RFID/NFC Security — Standards, Attacks, and Defense

Reference on RFID/NFC tag standards, which ones are weak vs. strong, how they actually get abused in the field, and how to protect your own cards/badges/fobs. For lab/CTF and authorized work (auditing your own access control system, testing your own cards) — see Scope at the bottom.

---

## Part 0 — The frequency bands (this decides everything else)

RFID isn't one technology — three very different frequency bands get called "RFID," and the band alone tells you a lot about what's possible:

| Band | Range | Typical read range | Common uses |
|---|---|---|---|
| **LF — Low Frequency** (125 kHz) | Very short | A few cm | Old building access badges (EM4100, HID Prox), some pet microchips, old car immobilizers |
| **HF — High Frequency / NFC** (13.56 MHz) | Short | Up to ~10cm (standard), more with a tuned/powered antenna | Contactless payment cards, MIFARE transit/access cards, modern NFC phones, e-passports |
| **UHF — Ultra High Frequency** (860–960 MHz) | Long | Several meters, up to ~10m+ with a good reader | Retail inventory/EAS tags, toll tags, logistics/supply-chain tracking, some vehicle access |

**Why this matters for security:** LF tags are almost universally simple and unencrypted (the chips are too old/cheap to do crypto). HF is where you find both the weakest cards (MIFARE Classic) and genuinely strong ones (MIFARE DESFire EV2/EV3) — the standard name is what tells you which. UHF trades security almost entirely for range — it's built for inventory counting, not access control, so assume anything UHF is readable from much further away than you'd expect.

---

## Part 1 — Weak / vulnerable standards

### LF 125 kHz — EM4100 / EM4102

The oldest, simplest RFID tag still in wide use. It broadcasts a **fixed, unencrypted ID number** every time it's powered by a reader's field — no authentication, no challenge-response, nothing. Whoever reads it gets the exact number that unlocks the door.

- **Why it's weak:** the chip has no crypto capability at all by design — it's basically a 40-bit (sometimes 64-bit) number that announces itself to anyone listening.
- **Cloning it is trivial:** any LF reader/writer (a cheap $10-20 125kHz RW reader, a Proxmark3, a Flipper Zero) can read the ID in under a second from a few cm away and write it to a blank T5577 (a rewritable LF tag that can emulate EM4100 and several other LF formats).

### LF 125 kHz — HID Prox (HID 1386/1326, "ProxCard")

Extremely common in corporate building access (you'll recognize the white HID-branded cards). Functionally similar weakness to EM4100: a **fixed facility code + card number**, broadcast unencrypted. Some HID formats obscure the numbering scheme slightly, but there's no cryptographic authentication — once you have the facility code + card number, you have a working clone.

### HF 13.56 MHz — MIFARE Classic (1K / 4K)

The single most-cloned access card in the world, and the one you'll run into constantly in cheap building access and transit systems. It DOES have a cryptographic layer (called **Crypto1**) — but Crypto1 was reverse-engineered and is now **fundamentally broken**:

- **Darkside attack** — exploits a flaw in how Crypto1 handles certain nonces to recover a sector key without even knowing a valid key to start from. Slow (can take minutes) but works from zero knowledge.
- **Nested attack** — once you know ONE valid key on the card (common, since many deployments reuse default/well-known keys across their whole card fleet), you can use it to crack every other sector's keys in seconds using a known mathematical weakness in the cipher.
- **Default/well-known keys** — an enormous number of real-world MIFARE Classic deployments never changed the factory default keys (`FFFFFFFFFFFF` and a handful of other widely-published defaults), meaning you don't even need an attack — you just try the known key list first.

Once you have the keys, you dump the entire card and can write an identical clone to a blank magic/UID-changeable MIFARE card.

### UHF EPC Gen2 (retail/logistics tags)

Not really an "access control" standard, but worth naming: these are built purely for cheap long-range inventory tracking, essentially zero authentication, and are readable from meters away with commodity UHF readers. Occasionally misused as makeshift access tokens, which is a bad idea given the total lack of crypto and the long read range.

---

## Part 2 — Strong standards

### HF 13.56 MHz — MIFARE DESFire EV1 / EV2 / EV3

The direct, properly-engineered successor to MIFARE Classic. Uses real, modern cryptography:

- **AES-128** (EV1 onward) for authentication and data encryption, with proper challenge-response mutual authentication — the card and reader each prove knowledge of the key to each other without ever transmitting the key itself.
- **EV2/EV3** add further hardening: secure messaging modes, originality checks (cryptographic proof the chip is a genuine NXP part, not a cheap clone), and transaction/MAC counters that defend against replay.
- No known practical key-recovery attack against a correctly-configured DESFire EV1+ deployment — the weaknesses that exist in the wild are almost always *configuration* mistakes (leaving default keys, disabling mutual auth, not enabling the originality check) rather than breaks in the cipher itself.

### HF 13.56 MHz — HID iCLASS SE / SEOS

HID's modern access-control line. iCLASS SE and especially **SEOS** use strong mutual authentication and AES, and were built specifically in response to older iCLASS (and the even older HID Prox) being broken. SEOS also supports storing credentials in a phone's secure element (mobile access credentials) rather than only a physical card.

### HF 13.56 MHz — FeliCa

Sony's contactless standard (ubiquitous in Japanese transit, e.g. Suica/Pasmo). Uses strong mutual authentication and encryption; no practical widescale key-recovery attack exists against it the way there is for MIFARE Classic.

### Contactless EMV payment cards (credit/debit)

Modern contactless bank cards use strong per-transaction cryptography (dynamic cryptograms, not a static number) specifically so that even a successful "skim" of the radio exchange can't be replayed to make a new fraudulent transaction. This is a different threat model from access badges — see the abuse section below for what's actually exploitable here (mostly relay, not cloning).

---

## Part 3 — How people actually abuse this

### Cloning (the #1 real-world attack)

The classic attack against weak cards (EM4100, HID Prox, MIFARE Classic with default/crackable keys): read the card's ID/keys once, write them to a blank writable tag, now you have a working duplicate.

**Tools people use for this:**
- **Flipper Zero** — the consumer-friendly option. Reads/clones LF (125kHz) tags and many HF (13.56MHz) tags out of the box, including MIFARE Classic with known/cracked keys, directly from its own menu — no laptop needed.
- **Proxmark3** — the serious tool, far more capable than Flipper for anything beyond trivial cloning: runs the actual darkside/nested attacks against MIFARE Classic, supports way more card types, and is scriptable.
  ```
  # Proxmark3 — read and attempt to crack a MIFARE Classic card's keys
  pm3 --> hf mf autopwn          # tries darkside/nested/known-keys automatically, dumps if successful
  pm3 --> hf mf dump             # dump card contents once keys are known
  pm3 --> hf mf restore          # write a dump to a blank/magic card = clone complete

  # Proxmark3 — LF 125kHz EM4100 clone
  pm3 --> lf em 410x read        # read the fixed ID off a nearby EM4100 card
  pm3 --> lf em 410x clone --id <id>   # write that ID to a blank T5577
  ```
- **Chameleon Mini/Ultra, ACR122U + libnfc tools** — other common hardware for the same job, varying in capability/price.

### Long-range skimming / covert reading

Because a 13.56MHz/125kHz read only needs a close pass in theory, but a **tuned, higher-powered antenna** extends that considerably beyond the "tap distance" manufacturers assume — a skimmer built into a bag, doorframe, or a hidden reader near a card reader can pick up a card through a pocket or wallet at a meter or more in some setups. This is the realistic threat for "someone brushed past me and now has my badge number."

### Relay attacks (the real threat to modern cars and some payment flows)

This is a fundamentally different attack from cloning — it doesn't require breaking any crypto at all. Two attackers work together: one stands near the real card/key fob (e.g. by your front door, where your car key sits on a hook) with a radio relay device, the other stands next to the target reader (your car door). The relay just forwards the radio conversation between the real fob and the real reader in real time, over a longer distance than the protocol was ever meant to work at — the reader thinks the legitimate key is right next to it, because cryptographically, as far as the conversation goes, it is. This is the dominant real-world attack against modern **keyless-entry cars** today, and it works even against cars using strong, unbroken cryptography, because the crypto was never the weak point — the *distance assumption* was.

### Brute-forcing / default-key spraying

For MIFARE Classic specifically: because so many real deployments never changed the handful of well-known factory/default sector keys, the fastest "attack" is often just trying that known key list against every sector before resorting to darkside/nested attacks. Tools like the Proxmark3's `autopwn` and Flipper's "dictionary attack" mode do exactly this automatically.

### Replay (mostly defeated on modern systems, still works on old ones)

If a system just checks "did I see this exact bit sequence before and does it match a valid card" with no challenge-response, a captured radio exchange can sometimes be replayed outright. Modern EMV contactless payments and DESFire/SEOS specifically defend against this with per-transaction dynamic data; EM4100/HID Prox have nothing to defend with since the "exchange" is just the static ID being broadcast — which is really just cloning again, not a separate category.

---

## Part 4 — How to protect yourself and your systems

### If you're choosing/managing an access control system

- **Never deploy EM4100, HID Prox, or plain MIFARE Classic for anything that actually needs to be secure.** They're fine for things like loyalty cards or low-stakes asset tracking, not for building/server-room access.
- **Use MIFARE DESFire EV2/EV3, iCLASS SEOS, or FeliCa** for anything access-control related — these have no practical key-recovery attack when configured correctly.
- **Change default keys, always.** The single most common real-world MIFARE Classic breach isn't a clever attack — it's a deployment that never rotated off the factory default key.
- **Enable mutual authentication and the originality/counter features** your card standard offers (DESFire's originality check, secure messaging, transaction counters) — don't just use the cheapest configuration mode.
- **Use random/rotating UIDs where supported**, rather than a fixed UID — some systems inadvertently rely on the UID alone as an identifier, which is exactly the kind of static value that's trivial to clone even on an otherwise-secure card.
- **Log and promptly deactivate lost/stolen cards** — cloning only matters if the clone still works; fast revocation limits the blast radius.
- **Physically shield reader wiring and panels** so an attacker can't tap the reader-to-controller wire directly (a separate, non-RFID attack that bypasses the card entirely — worth mentioning since "secure card, insecure install" is extremely common).

### Protecting your own cards/badges/fobs day-to-day

- **RFID-blocking sleeves/wallets** genuinely do block the radio field for 13.56MHz (NFC/payment-card range) and 125kHz cards — a Faraday-style sleeve stops a reader from powering the chip at all, so there's nothing to skim. Cheap and effective for the "someone brushes past me in a crowd" scenario.
- **For keyless-entry car fobs specifically, a Faraday pouch is the standard defense against relay attacks** — it blocks the fob's signal from reaching a relay device sitting outside your house. Some people also just keep the fob in a metal container (a tin, the microwave — not powered on) as a free substitute, though a purpose-made pouch is more reliable.
- **Ask your employer/building management what card standard you're actually using** — if it's MIFARE Classic or HID Prox, your badge is clonable by design; that's a decision for building security to fix, but it's worth knowing so you're not assuming protection you don't have.
- **Don't rely on "it has a chip" as a security assurance** — the chip's standard is what matters, not the fact that it's RFID at all. A MIFARE Classic badge and a DESFire EV2 badge look identical to a human; they are not remotely similar in security.
- **For payment cards specifically**, modern contactless EMV is resistant to cloning-for-replay (the dynamic cryptogram defeats that), so the realistic residual risk there is mostly relay/NFC-skimming scams that trick you into tapping your card against an attacker's reader (socially, not radio-wise) — standard card-present fraud awareness applies more than RFID-specific defenses.

---

## Part 5 — Quick reference

| Standard | Band | Crypto | Clonable in practice? |
|---|---|---|---|
| EM4100 / EM4102 | 125kHz LF | None | Yes — trivially, seconds |
| HID Prox | 125kHz LF | None | Yes — trivially |
| MIFARE Classic 1K/4K | 13.56MHz HF | Crypto1 (broken) | Yes — via default keys, darkside/nested attacks |
| MIFARE DESFire EV1 | 13.56MHz HF | AES-128 | Not practically, if configured correctly |
| MIFARE DESFire EV2/EV3 | 13.56MHz HF | AES-128 + hardening | Not practically |
| iCLASS SE / SEOS | 13.56MHz HF | AES, mutual auth | Not practically |
| FeliCa | 13.56MHz HF | Strong mutual auth | Not practically |
| Contactless EMV (bank cards) | 13.56MHz HF | Dynamic per-transaction crypto | Not clonable-for-replay; relay/skim-scam risk instead |
| UHF EPC Gen2 | 860-960MHz UHF | None (by design, for inventory use) | Yes, trivially — and from much further away |

---

## Scope

Reading, testing, and cloning cards you own, or systems you have explicit written authorization to test, is normal security auditing work. Cloning or reading someone else's card, badge, or payment card without their permission is illegal in essentially every jurisdiction (unauthorized access device fraud, computer misuse, etc.) regardless of how trivial the attack is technically.

---

<div align="center">

**Author / Gresa Hisa**

</div>
