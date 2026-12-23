# Caller ID & SMS Sender Spoofing

Forging the number or name a call or text appears to come from. The phone network
(SS7) and VoIP (SIP) were built on implicit trust, so the "From" is often just a
field the originator sets — which is why vishing and smishing work. Covered here
to **understand and recognise** it; placing fraudulent spoofed calls/texts is
illegal (e.g. the US TRACED Act and equivalents elsewhere).

**Educational / defensive. Don't place spoofed calls or texts to deceive — that's fraud.**

Contents: how it works · why it's possible · recognising it · detection & defense.

---

## How it works

```text
PSTN / SS7   Caller ID (CLI/CNAM) is set by the originating carrier and trusted
             downstream. No end-to-end authentication -> spoofable.
VoIP / SIP   the From: / P-Asserted-Identity headers are set by the client; many
             resellers don't verify them.
SMS          the sender ID (numeric or alphanumeric) is set at the SMPP/aggregator
             layer; some routes don't validate it.
```

Legitimate uses (a business showing its single public number on calls from many
lines) are exactly why carriers allow setting the CLI — and why abuse is easy.

## Why it's possible

- **SS7 interconnect** trust between carriers, with weak origin validation.
- **Reseller SIP** routes that pass client-set headers straight through.
- No historical equivalent of SPF/DKIM for voice — until STIR/SHAKEN (below).

## Recognising a spoofed call / text (the useful part)

```text
- Your OWN number calling you, or an exact-match local number ("neighbour spoofing").
- A "bank/authority" demanding urgency + secrecy + a payment or a one-time code.
- An SMS from a brand name whose link points at a look-alike domain (see Web & Domain Spoofing).
- A call your carrier labels "Spam Likely" / unverified (failed STIR/SHAKEN attestation).
- Caller "already knows" a detail to build trust — pretext from earlier OSINT/breach data.
```

## Detection & defense

```text
STIR/SHAKEN   carriers cryptographically attest the calling number (levels A/B/C); unverified CLI gets flagged
Carrier       network spam labelling; Rich Call Data (verified name/logo)
Users         never trust CLI for identity; hang up and call the official number back;
              banks/authorities never ask for OTPs, remote access, or gift-card payment
SMS           brand sender-ID registries; report smishing to the carrier short code (7726 in many regions)
Orgs          SIP trunk ACLs; validate P-Asserted-Identity; never authenticate a caller by their CLI alone
```

> SIM swapping (taking over the number itself) is its own file. Vishing/smishing
> pretext and psychology → **Social Engineering**. Look-alike links in smishing →
> **Web & Domain Spoofing**.

---

<div align="center">

**Author | Gresa Hisa**

</div>
