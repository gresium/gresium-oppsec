# CRYPTO SCAM PROTECTION — PLAYBOOK

**Purpose:** One system that protects against technical, social-engineering and memecoin scams. Set it up once, then follow the checklists every time.

Companion documents: **crypto-technical-scams.md**, **crypto-social-engineering-scams.md**, **memecoin-scams.md**, **crypto-scams-reference.md**, **crypto-self-custody-and-privacy.md**.

---

## Contents

1. [The Protection Model](#1-the-protection-model)
2. [Golden Rules](#2-golden-rules)
3. [One-Time Setup](#3-one-time-setup)
4. [Before Every Transaction](#4-before-every-transaction)
5. [Before Every Signature](#5-before-every-signature)
6. [Before Connecting Your Wallet Anywhere](#6-before-connecting-your-wallet-anywhere)
7. [Before Buying Any Token](#7-before-buying-any-token)
8. [When Someone Contacts You](#8-when-someone-contacts-you)
9. [Personal Rules Against Manipulation](#9-personal-rules-against-manipulation)
10. [Device Protection](#10-device-protection)
11. [Account Protection](#11-account-protection)
12. [Information Hygiene](#12-information-hygiene)
13. [Protecting Family and Older Relatives](#13-protecting-family-and-older-relatives)
14. [Defensive Tools](#14-defensive-tools)
15. [Routines](#15-routines)
16. [Practice Drills](#16-practice-drills)
17. [Incident Response](#17-incident-response)
18. [Pocket Card](#18-pocket-card)

---

## 1. The Protection Model

Scams succeed when one layer fails and nothing behind it catches the mistake. Build every layer.

| Layer | Protects against | Core measure |
|---|---|---|
| **1. Information** | Targeting, phishing that knows you, physical threats | Don't reveal holdings. Aliases. Assume leaks. |
| **2. Accounts** | SIM swaps, email and exchange takeover | Hardware keys, no SMS 2FA, carrier PIN |
| **3. Devices** | Malware, clippers, stealers | Dedicated crypto device, official software only |
| **4. Wallet architecture** | Drainers, losses from one mistake | Tiers: burner, hot, cold, vault |
| **5. Verification** | Fake addresses, fake tokens, fake transactions | Hardware screen, contract addresses, confirmations |
| **6. Behaviour** | Social engineering, FOMO, fear | Pause rule, own-channel verification, no pay-to-receive |
| **7. Recovery** | Damage after a mistake | Backups, incident plan, revocation |

**Key idea:** one wallet for risky activity, one for savings. A mistake in the risky wallet must never reach the savings.

---

## 2. Golden Rules

1. **Your seed phrase never leaves you.** Nobody legitimate ever needs it.
2. **Pay-to-receive means stop.** Fees, taxes or deposits to unlock money are always scams.
3. **Trust only the hardware wallet's screen.**
4. **Never blind-sign.** Unreadable means reject.
5. **The contract address is the only identity of a token.**
6. **Never copy addresses from transaction history.**
7. **Bookmarks only** for wallets, exchanges, DEXs and tools.
8. **Real support never contacts you first.**
9. **Urgency plus secrecy means scam.** Pause for 24 hours.
10. **No money to people you haven't met in person.**
11. **Never install software or run commands on request.**
12. **Savings never touch dApps, bots or memecoins.**
13. **If it sounds too good, it's a trap.** Doubling, guaranteed returns, free airdrops in your wallet.
14. **Confirmations in your own wallet, not proof from others.**
15. **Tell a trusted person before any unusual transaction.**

---

## 3. One-Time Setup

### Wallet architecture
| Wallet | Purpose | Holds | Connects to |
|---|---|---|---|
| **Burner** | Memecoins, new dApps, airdrops, mints | Only what you'd accept losing | Anything risky |
| **Hot** | Everyday spending, trusted dApps | Small amounts | Known, bookmarked sites only |
| **Cold** | Savings | Medium | Never to dApps. Only to your coordinator. |
| **Vault** | Long-term, large amounts | Large | Never to anything except signing (multisig) |

- [ ] Hardware wallet bought **directly from the manufacturer**. Seed generated on the device.
- [ ] Metal seed backup, two locations. Passphrase for the cold tier.
- [ ] Recovery tested with a small amount before funding.
- [ ] Separate burner wallet created **from a different seed** than your savings.

### Browser and bookmarks
- [ ] **Separate browser profile** only for crypto, with only the wallet extension.
- [ ] **Bookmarks** for every exchange, wallet site, DEX, block explorer, scanner and revoke tool. Never reach them via search or links.
- [ ] Wallet that **simulates transactions** before signing (for EVM chains).

### Accounts
- [ ] Password manager. Unique password for every service.
- [ ] **Hardware security keys** on email, exchanges and the password manager. **No SMS 2FA.**
- [ ] **Carrier port-out PIN / SIM lock.**
- [ ] **Email aliases** per crypto service.
- [ ] Exchange **withdrawal address allowlist** and **anti-phishing code** turned on.
- [ ] Exchange **API keys without withdrawal rights**, with IP restrictions.

### Devices
- [ ] Dedicated crypto computer or phone, or at least a clean system with no cracked software, no games or mods, no random downloads.
- [ ] OS and firmware updates on.
- [ ] **No seed photos** anywhere. Check your gallery and cloud backups.

### Personal
- [ ] **Family code word** for urgent calls and messages.
- [ ] **One trusted person** you agree to call before any unusual transaction.
- [ ] Holdings never mentioned publicly.

---

## 4. Before Every Transaction

```text
[ ] Where did the address come from? (Trusted channel I chose - NOT history, NOT their link)
[ ] Full address compared on the HARDWARE SCREEN - every character
[ ] Correct network / chain?
[ ] Correct amount and fee?
[ ] New recipient or large amount? -> test transaction first, confirm receipt separately
[ ] Anyone pressuring me right now? -> stop, 24-hour pause
[ ] Would I explain this payment to a trusted person without embarrassment?
```

### Receiving
```text
[ ] Fresh receive address, verified on the hardware screen
[ ] Payment counts only when CONFIRMED in MY wallet (not screenshots, not their explorer link)
[ ] Token received = correct contract address? (counterfeit tokens copy names)
```

---

## 5. Before Every Signature

```text
[ ] Do I know exactly what this does? (transfer / approve / permit / approve-all / delegation / login message)
[ ] Is it readable on the device? Unreadable = REJECT
[ ] Does the simulation show what leaves my wallet? Anything unexpected = REJECT
[ ] Approval amount exact, not unlimited?
[ ] Am I on a bookmarked site, not a link?
[ ] Is this the burner wallet if the site is new or risky?
[ ] Does a "login" or "verify" request actually ask for an approval or transfer? = REJECT
```

| Request type | Risk | Default answer |
|---|---|---|
| Plain message signature (login) | Low, if it really is just text | OK on known sites |
| Token approval (exact amount) | Medium | OK on known sites, revoke later |
| **Unlimited approval** | High | Change to the exact amount |
| **Permit / Permit2** (gasless) | High | Only on known sites, read the details |
| **Approve-all (NFTs)** | Very high | Only on verified marketplaces |
| **Account delegation** (EIP-7702) | Very high | Only to contracts you know and trust |
| **Blind signature (hash only)** | Unknown | **Always reject** |

---

## 6. Before Connecting Your Wallet Anywhere

```text
[ ] How did I get here? Bookmark = OK. Link from DM / reply / email / ad / QR = LEAVE
[ ] Is the domain exactly right? (look-alikes, extra letters, unusual endings)
[ ] Why does this site need my wallet at all?
[ ] Am I using the BURNER for anything new, unknown or "free"?
[ ] Is it asking for my seed or private key? = LEAVE IMMEDIATELY
[ ] After use: disconnect the site, revoke approvals I no longer need
```

---

## 7. Before Buying Any Token

Full details are in **memecoin-scams.md**, Section 15.

```text
[ ] Contract address from the official source, confirmed in two places
[ ] Scanner: can I sell? (honeypot) Taxes fixed and low?
[ ] Solana: mint + freeze authority revoked, no permanent delegate
[ ] Liquidity burned or long-locked
[ ] Holders: low dev %, low top-10 concentration, low bundles/snipers, no clusters
[ ] Burner wallet, low slippage, amount I can lose completely
```

---

## 8. When Someone Contacts You

**Assume every unexpected contact is hostile until you've verified it yourself**, however much they know about you.

### Verification protocol
1. **Pause.** Don't act during the call, chat or email.
2. **Don't use anything they provide:** no links, numbers, QR codes, apps or "official" addresses.
3. **Look up the official contact yourself** (bookmark or typed website).
4. **Contact the organisation through that channel** and ask whether the request is real.
5. **Talk to your trusted person** if money, keys or software are involved.
6. **Never, under any circumstances:**
   - give your seed or private key
   - move funds to a "safe wallet"
   - install remote-access software
   - run code or commands
   - pay to receive

### Quick responses

| Situation | What to say or do |
|---|---|
| "Support" DMs you | "I'll contact support through the official site." Block. |
| Call from "exchange security" | "I'll call back through the official number." Hang up. |
| "Bank" or "police" mention crypto or an ATM | Hang up. Call your bank's number from your card. |
| Urgent message from "family" | Ask for the code word. Call back on the known number. |
| Online contact suggests investing | "I don't invest through online contacts." End it. |
| "Pay the fee to release your funds" | Stop. Report. Block. |
| Recruiter wants you to run code or install an app | Decline. Never on a crypto device. |
| Someone offers to recover lost funds | Ignore. It's always a scam. |

---

## 9. Personal Rules Against Manipulation

| Rule | Defeats |
|---|---|
| **24-hour rule** for any unusual money decision | Urgency, FOMO, panic |
| **Talk to a trusted person first** | Isolation and secrecy |
| **No investing via people met online** | Pig butchering, romance, mentors |
| **No money to people never met in person** | Romance and emergency scams |
| **Pay-to-receive = stop** | Fake platforms, prizes, release fees |
| **Guaranteed returns = scam** | Ponzi, AI bots, cloud mining |
| **Secrecy request = stop** | Nearly all social engineering |
| **Moving off the platform = stop** | P2P and marketplace scams |
| **They know my data, so what?** | Leak-based impersonation |
| **Sunk cost doesn't count** | "Just one more payment" |
| **Free money in my wallet = bait** | Dust, airdrops, leaked seeds |

**Notice your own state.** You're most vulnerable when stressed, tired, lonely, euphoric after gains, or desperate after losses. On those days, make no crypto decisions.

---

## 10. Device Protection

| Measure | Why |
|---|---|
| **Dedicated crypto device** (or clean system) | Stealers and clippers come with other software |
| **Official software only**, typed URLs, verified downloads | Fake apps, malicious installers |
| **No cracked software, mods, "free tools"** | The main malware source |
| **Never run code, scripts or commands from strangers** | Fake jobs, fake CAPTCHAs, fake bots |
| **Never install remote-access tools on request** | "Support" takeovers |
| **Minimal browser extensions**, separate crypto profile | Malicious extensions |
| **Updates promptly** (OS, browser, wallet, firmware) | Known exploits |
| **Phone: official stores only, no sideloading**, high-security mode for high risk | Fake apps, spyware |
| **No seeds in photos, notes, cloud, messengers** | Photo-scanning malware, cloud leaks |
| **Assume the clipboard is hostile** | Verify on the hardware screen |
| **Use your own cables, data blockers in public** | Malicious chargers |

---

## 11. Account Protection

| Account | Must have |
|---|---|
| **Email** (the master key) | Hardware keys, unique password, no SMS recovery, alias forwarding |
| **Exchanges** | Hardware keys, withdrawal allowlist with time lock, anti-phishing code, no SMS 2FA |
| **Mobile carrier** | Port-out PIN / SIM lock, no SMS recovery for important accounts |
| **Password manager** | Hardware key, strong master passphrase |
| **Social media** | Hardware keys or app 2FA. Hijacked accounts get used to scam your contacts. |
| **API keys** | Trade-only, no withdrawals, IP-restricted, rotated |

Check your email addresses on **Have I Been Pwned** and set up alerts.

---

## 12. Information Hygiene

| Rule | Why |
|---|---|
| **Never post holdings, gains or wallet screenshots** | Targets you for scams and violence |
| **No public wallet addresses linked to your name** | Everything on-chain becomes visible |
| **Aliases** for every crypto service | Leaks can't be combined |
| **Delivery to pickup points** for hardware wallets | Vendor databases have leaked |
| **Assume your KYC data will leak** | Expect convincing phishing |
| **Don't discuss crypto with new acquaintances, dates, tradespeople** | Social targeting |
| **Be careful with tax and portfolio tools** | They hold your full portfolio linked to your name |
| **Ignore and don't reply to scam messages** | Replying marks you as active |

---

## 13. Protecting Family and Older Relatives

Many scams target people who don't hold crypto at all: they're told to buy it and send it.

- [ ] **Explain the three big ones:** "bank or police says move money into crypto or an ATM", "family member in trouble needs crypto", "online friend shows a great investment".
- [ ] **Agree a family code word** for urgent requests.
- [ ] **One rule for everyone:** *"Before any crypto purchase or transfer, call me."*
- [ ] Tell them: **no bank, police force or tax office ever asks for crypto.**
- [ ] Watch for signs: secrecy about a new online friend, sudden interest in crypto ATMs, unusual withdrawals.
- [ ] Teenagers: crypto task jobs, money-mule offers, gaming-skin scams, sextortion. Tell them they can always come to you, without punishment.

---

## 14. Defensive Tools

| Purpose | Examples |
|---|---|
| Hardware wallets | Trezor, Ledger, Coldcard, BitBox02, others (see crypto-self-custody-and-privacy.md) |
| Transaction simulation and warnings | Wallets with built-in simulation (e.g., Rabby), security extensions from known vendors |
| Approval review and revocation | revoke.cash, wallet built-in tools, block-explorer approval checkers |
| Token contract checks (EVM) | GoPlus, Token Sniffer, De.Fi Scanner, honeypot simulators |
| Token checks (Solana) | RugCheck, Solscan / Solana Explorer |
| Holder clusters | Bubblemaps |
| Scam address reports | Chainabuse |
| Breach monitoring | Have I Been Pwned |
| Regulator licence check | FINMA (Switzerland), your national regulator |

Reach every tool **by bookmark**. Scam clones of security tools exist.

---

## 15. Routines

| When | Routine |
|---|---|
| **Every transaction** | Section 4 checklist |
| **Every signature** | Section 5 checklist |
| **Every unexpected contact** | Section 8 protocol |
| **Weekly** | Disconnect sites from wallets. Hide spam tokens. Freeze dust. Move burner profits to cold storage. |
| **Monthly** | **Revoke unused approvals.** Update firmware and wallets. Check exchange security settings and allowlists. Review browser extensions. |
| **Quarterly** | Breach check (HIBP). Review who knows about your holdings. Talk to family about current scams. |
| **Yearly** | Recovery drill. Backup inspection. Update inheritance instructions. |

---

## 16. Practice Drills

| Drill | How |
|---|---|
| **Address check** | Send a small test amount and compare all characters on the device. Make it automatic. |
| **Phishing spotting** | When you receive a scam message, find every red flag before deleting it |
| **Signature reading** | On a testnet or with a burner, read what each signature type looks like on your device |
| **Recovery** | Restore a wallet from backup on a spare device (yearly) |
| **"What would I do?"** | With your trusted person, walk through: fake support call, family emergency, "release fee", fake letter |
| **Revocation** | Practise revoking an approval so you can do it fast in an emergency |

---

## 17. Incident Response

### First 15 minutes
1. **Stop all contact.** No more payments, no more replies.
2. **Seed exposed?** New wallet on a clean device. **Move everything that's left now**, at a high fee.
3. **Approval or signature?** Revoke immediately, then move funds to a new wallet.
4. **Software installed or command run?** Disconnect that device from the internet. Use a different, clean device for everything else.
5. **Exchange account at risk?** Lock it via the official site or app. Change email and exchange passwords from a clean device.

### First 24 hours
6. **Document:** transaction IDs, addresses, amounts, times, chats, profiles, phone numbers, URLs.
7. **Report:**
   - police (Switzerland: cantonal police; Federal Office for Cyber Security reporting form)
   - the exchange or platform involved (ask them to freeze receiving accounts)
   - scam-address databases (Chainabuse)
   - the wallet manufacturer (fake letters, apps, devices)
8. **SIM swap suspected?** Call your carrier from another phone.
9. **Warn contacts** if your accounts were used to message them.

### Afterwards
10. **Ignore every recovery offer.** Recovery scams target victims.
11. **Find the root cause** (which layer failed?) and fix it before using crypto again.
12. **Talk to someone.** Being scammed is common and isn't a personal failure.

---

## 18. Pocket Card

```text
CRYPTO PROTECTION - POCKET CARD

SEED: never shared, never typed into websites, never photographed.
WALLETS: burner (risky) | hot (small) | cold (savings) | vault (large). Never mix.
VERIFY: full address ON THE DEVICE. Never copy from history.
SIGN: readable only. No blind signing. Exact approvals. Revoke monthly.
CONNECT: bookmarks only. New/free/unknown site = burner wallet.
TOKENS: contract address is the only identity. Check before buying.

CONTACT: support never DMs first. Use only channels YOU look up.
NEVER: pay to receive | move to a "safe wallet" | remote access | run code.
URGENCY + SECRECY = SCAM. 24-hour pause. Tell a trusted person.

ACCOUNTS: hardware keys, no SMS 2FA, carrier PIN, withdrawal allowlist.
INFO: never post holdings. Aliases. Assume your data leaked.
HIT? Revoke + move funds now -> document -> report -> ignore "recovery" offers.
```

---

<div align="center">

**Author | Gresa Hisa**

</div>
