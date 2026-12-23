# Email Spoofing

Forging the sender of an email. SMTP doesn't verify the `From:` header, so without
SPF/DKIM/DMARC anyone can claim to be anyone. Core to phishing — and to testing
whether *your own* domain can be impersonated.

**For learning and authorised testing only — test against your own domains/accounts, or with written permission.**

Contents: how it works · check a domain · send a test · walkthrough · the three
records in depth · detection & defense · advanced (what still gets through).

---

## How it works

```text
Two "from" addresses exist:
  Envelope sender (MAIL FROM)  -> used by SPF, invisible to the reader
  Header From: (what you see)  -> what the user trusts, and what DMARC aligns against

SMTP never checks either by default. SPF/DKIM/DMARC are bolt-on layers:
  SPF    is this sending IP allowed to send for the envelope domain?
  DKIM   is the message signed by a key published in the domain's DNS?
  DMARC  does an SPF- or DKIM-passing domain ALIGN with the visible From:, and what to do if not?
```

The gap attackers live in: a mail can pass SPF for the envelope domain yet carry a
spoofed header `From:` — **alignment** is what closes that, which is why "SPF pass"
alone isn't safety.

## Check a domain's protections

```bash
dig +short txt yourdomain.com | grep -i spf          # SPF present? ends in -all (hard) or ~all (soft)?
dig +short txt _dmarc.yourdomain.com                 # DMARC policy
dig +short txt selector._domainkey.yourdomain.com    # DKIM (selector varies: google, s1, k1, default…)
```

No SPF, or DMARC `p=none` → the domain is spoofable and nothing will reject it.

## Send a test (swaks)

```bash
sudo apt install swaks -y
swaks --to you@yourdomain.com \
      --from ceo@yourdomain.com \         # forged header sender on your own domain
      --server mail.yourdomain.com \
      --header "Subject: spoof test" --body "Did this land in the inbox?"

swaks --to you@yourdomain.com --from spoof@yourdomain.com --server <mx> \
      --ehlo evil.example --tls            # exercise TLS / EHLO too
```

Open-relay test (should **fail** on a healthy server):

```bash
swaks --to outside@gmail.com --from spoof@notyours.com --server <mailserver>
# accepted = misconfigured open relay -> fix it
```

---

## Walkthrough — is my domain spoofable?

**1. Read the records:**

```bash
$ dig +short txt yourdomain.com | grep -i spf
"v=spf1 include:_spf.google.com ~all"          # ~all = SOFT fail (weak)
$ dig +short txt _dmarc.yourdomain.com
"v=DMARC1; p=none; rua=mailto:dmarc@yourdomain.com"   # p=none = monitor only, nothing rejected
```
Verdict: SPF soft-fail + DMARC `p=none` → **spoofable**.

**2. Send a forged message to yourself and read the result header** (Gmail: Show
original; Outlook: message headers):

```text
Authentication-Results: mx.google.com;
   spf=softfail (sender IP is not permitted) smtp.mailfrom=yourdomain.com;
   dkim=none;
   dmarc=fail (p=NONE) header.from=yourdomain.com      # <- would be REJECTED if p=reject
```

**3. Fix and re-test:** move SPF to `-all`, publish DKIM, set DMARC to
`p=reject`. Re-send — the spoof should now be rejected or quarantined:

```text
dmarc=fail (p=REJECT) header.from=yourdomain.com  -> message bounced / quarantined
```

Keep any phishing-style sends to an authorised assessment (GoPhish for scoped
campaigns); pretext and psychology are in **Social Engineering**.

---

## The three records in depth

```text
SPF   TXT v=spf1 ip4:203.0.113.0/24 include:_spf.google.com -all
      -all hard-fail | ~all soft-fail | ?all neutral.  Max 10 DNS lookups (flatten if you exceed).
DKIM  TXT selector._domainkey  v=DKIM1; k=rsa; p=<public key>
      Signs selected headers + body; receiver fetches the key and verifies. Rotate keys periodically.
DMARC TXT _dmarc  v=DMARC1; p=reject; sp=reject; pct=100; adkim=s; aspf=s; rua=mailto:…; ruf=mailto:…
      p policy | sp subdomain policy | pct rollout % | adkim/aspf alignment (s=strict, r=relaxed)
      Roll out: p=none (collect rua reports) -> p=quarantine pct=25.. -> p=reject.
```

Supporting: **ARC** preserves auth across forwarders; **MTA-STS** forces TLS to
your MX; **TLS-RPT** reports TLS failures; **BIMI** shows your logo once DMARC is
at enforcement.

## Detection & defense (blue team)

```text
Outbound  SPF -all, DKIM signing, DMARC p=reject with alignment; ARC; MTA-STS
Inbound   verify SPF/DKIM/DMARC on received mail; reject/quarantine fails; tag external senders
Visibility parse DMARC rua aggregate reports (who's sending as you, from where)
Users     easy "report phish" button; sandbox links/attachments
Headers   Authentication-Results + Received chain + Return-Path vs From on anything suspicious
```

---

# Advanced — what still gets through a hardened domain

Even at DMARC `p=reject`, attackers pivot to what DMARC doesn't cover:

```text
Display-name spoof   From: "CEO Name" <attacker@gmail.com>   (real address, fake name) — passes DMARC
Lookalike domains    exarnple.com, example.co, IDN/punycode xn--exmple (homograph) — register + monitor yours
Cousin/reply-to      legit-looking domain + Reply-To: attacker@…  to catch the response
Relaxed alignment    misconfigured aspf=r / adkim=r widens what passes
Subdomain gaps       no sp= policy -> spoof sub.yourdomain.com
Compromised sender   real account, real auth -> passes everything (defence is MFA + anomaly detection, not DMARC)
```

Reading alignment precisely: DMARC passes only if an SPF- **or** DKIM-authenticated
domain aligns with the visible `From:` domain. That single rule is the whole game —
everything above is a way around alignment rather than through it.

> Phishing delivery/pretext/psychology → **Social Engineering**. Lookalike/IDN
> domains also relate to the OPSEC / Darknet notes.

---

<div align="center">

**Author | Gresa Hisa**

</div>
