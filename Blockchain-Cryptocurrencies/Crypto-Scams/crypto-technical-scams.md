# TECHNICAL CRYPTO SCAMS — BRIEF REFERENCE

**Scope:** Scams and attacks that rely on technology rather than mainly on persuasion. One line on what each is, one line on how to stop it. Memecoins are covered separately. Social-engineering scams are in **crypto-scams-reference.md**.

---

## Contents

1. [Signatures and Approvals](#1-signatures-and-approvals)
2. [Address Manipulation](#2-address-manipulation)
3. [Counterfeit Assets and Fake Transactions](#3-counterfeit-assets-and-fake-transactions)
4. [Token Contract Traps](#4-token-contract-traps)
5. [Dust](#5-dust)
6. [Malware](#6-malware)
7. [Supply Chain](#7-supply-chain)
8. [Web and Network Infrastructure](#8-web-and-network-infrastructure)
9. [Key Generation Weaknesses](#9-key-generation-weaknesses)
10. [Hardware Attacks](#10-hardware-attacks)
11. [Account Takeover](#11-account-takeover)
12. [Protocol and DeFi Exploits That Hit Users](#12-protocol-and-defi-exploits-that-hit-users)
13. [Trading-Level Attacks](#13-trading-level-attacks)
14. [Defence Summary](#14-defence-summary)

---

## 1. Signatures and Approvals

| Scam | What it is | Stop it |
|---|---|---|
| **Wallet drainer** | Malicious site gets you to sign transactions that hand over your tokens. Sold as ready-made kits. | No signing on sites reached via links. Separate dApp wallet. |
| **Unlimited approval** | You allow a contract to spend all of a token. It drains later. | Exact-amount approvals. Revoke old ones. |
| **Permit / Permit2 signature** | Off-chain "gasless" signature that authorises token transfers | Read every signature. Reject unknown "permits". |
| **NFT approve-all** | One approval gives access to a whole collection | Only on bookmarked marketplaces |
| **EIP-7702 delegation** | Signing a delegation that hands your account's control to a sweeper contract | Never delegate to unknown contracts |
| **Blind signing** | Device shows only a hash, so you can't see what you approve | Clear signing only. Reject unreadable requests. |
| **Interface substitution** | Website or app shows one transaction while you sign another (Bybit, 2025) | Trust only the hardware screen |
| **Malicious multicall / batch** | Several actions bundled into one signature, one of them hostile | Wallets with transaction simulation |
| **Signature reuse** | A signature given for one purpose is reused elsewhere | Don't sign messages from unknown sites |

---

## 2. Address Manipulation

| Scam | What it is | Stop it |
|---|---|---|
| **Clipboard hijacker (clipper)** | Malware swaps copied wallet addresses for the attacker's | Full address check on the hardware screen |
| **Address poisoning** | Look-alike addresses planted in your history via tiny or zero-value transfers | Never copy from history |
| **Vanity look-alike addresses** | Addresses generated to match the first and last characters of real ones | Check every character |
| **Zero-value token transfers** | Fake "transfers" from your own or contacts' look-alike addresses, made using token contract quirks | Ignore. Hide spam tokens. |
| **QR substitution** | QR code swapped or covered, decoding to the attacker's address | Check the decoded address on the device |
| **Name-service look-alikes** | Fake ENS or other names resembling trusted ones | Verify the underlying address |
| **In-page address injection** | Compromised website code rewrites displayed addresses | Hardware screen check |

---

## 3. Counterfeit Assets and Fake Transactions

| Scam | What it is | Stop it |
|---|---|---|
| **Flash coins** (flash USDT/BTC) | Claimed "temporary" coins. In reality nothing, fake tokens, malware, or unconfirmed transactions. | Temporary coins don't exist |
| **Counterfeit stablecoin** | Worthless token copying the name, symbol and logo of USDT, USDC etc. | Compare the contract address with the issuer's official site |
| **Fake price display** | Counterfeit token shown with a value via fake liquidity or a spoofed price source | Price shown in a wallet isn't proof of value |
| **Unconfirmed Bitcoin payment** | Transaction shown as sent but not yet in a block. Can be dropped or replaced. | Wait for confirmations |
| **Fake block explorer** | Cloned explorer site showing transactions that never happened | Use an explorer you open yourself, or your own node |
| **Edited proof** | Manipulated screenshots, PDFs or emails of "completed" transfers | Check only your own wallet or bank |
| **Leaked-seed honeypot** | Public seed for a wallet with funds but no gas. Account permissions (TRON) or sweeper bots take your fee deposit. | A public seed is always a trap |
| **Fake wallet balance UI** | Phishing site or fake app shows a balance that isn't on the blockchain | Check balances in your own wallet |

---

## 4. Token Contract Traps

| Scam | What it is | Stop it |
|---|---|---|
| **Honeypot token** | Contract lets you buy but blocks selling | Don't buy unknown tokens. Check with token-security scanners. |
| **Hidden mint function** | Owner can create unlimited new tokens and dilute holders to zero | Check contract permissions (scanners) |
| **Hidden fees / tax switch** | Owner can raise transfer fees to near 100% | Same |
| **Blacklist / freeze function** | Owner can block specific addresses from selling | Same |
| **Upgradeable proxy abuse** | Contract logic replaced by the owner after you invest | Prefer audited, timelocked or immutable contracts |
| **Fake liquidity lock** | Claimed "locked liquidity" that can still be withdrawn | Verify locks on-chain via known tools |
| **Airdropped bait token** | Unknown token in your wallet. Selling it requires an approval that drains you. | Never interact with unknown tokens |
| **Fake token migration contract** | "V2 migration" contract that takes your tokens | Official announcements only |

---

## 5. Dust

| Scam | What it is | Stop it |
|---|---|---|
| **Tracking dust** | Tiny amounts sent so that spending them links your addresses | Freeze dust in coin control. Never merge. |
| **Poisoning dust** | Dust from look-alike addresses for address poisoning | Never copy from history |
| **Phishing dust** | Spam tokens or NFTs with URLs in their names | Hide. Never visit. |
| **Bait dust** | Valuable-looking tokens that drain you when you try to sell | Ignore unknown tokens |

---

## 6. Malware

| Scam | What it is | Stop it |
|---|---|---|
| **Info-stealer** | Steals wallet files, browser data, passwords. Spread via cracked software, fake tools, game mods. | Official software only. Dedicated crypto device. |
| **Photo / OCR stealer** | Apps that read seed phrases from screenshots in your gallery (found in official app stores in 2025) | Never photograph seeds |
| **Remote-access trojan** | Gives the attacker live control of your computer | Clean device. Never install software on request. |
| **Fake wallet app or extension** | Clone of a real wallet that sends your seed to attackers | Official sites typed manually |
| **Malicious browser extension** | Reads pages, injects fake popups or addresses | Separate crypto browser profile |
| **Keyboard / input-method malware** | Mobile keyboards that log what you type | Default system keyboard only |
| **Fake CAPTCHA command ("ClickFix")** | Website tells you to paste a command into Run or Terminal | Never run commands from websites |
| **Fake meeting-app updates** | "Update" link during a call installs malware | Update only from official sources |
| **Malicious job test code** | "Technical interview" repository contains malware | Never run strangers' code on a crypto device |
| **Fake mining software** | Mining tools that steal wallets | Official sources only |

---

## 7. Supply Chain

| Scam | What it is | Stop it |
|---|---|---|
| **Compromised code libraries** | Popular packages hijacked to inject address-swapping code (npm, September 2025) | Hardware screen verification |
| **Typo-squatted packages** | Fake libraries with names close to real ones | Check names and maintainers |
| **Compromised wallet connector libraries** | Libraries used by many dApps altered to drain (hardware-vendor connect library, 2023) | Verify every signature on the device |
| **Malicious software updates** | Hijacked update servers or developer accounts push malicious versions | Verify signatures. Delay non-urgent updates and check announcements. |
| **Tampered hardware wallet** | Modified device sold via resellers or marketplaces | Buy direct. Authenticity check. |
| **Pre-seeded device** | Device delivered with a seed the seller knows | Always generate a new seed yourself |
| **Fake replacement device by mail** | Malicious "free replacement" wallet | You didn't order it: don't use it |

---

## 8. Web and Network Infrastructure

| Scam | What it is | Stop it |
|---|---|---|
| **Look-alike domains** | Typos, swapped letters, Unicode look-alike characters | Bookmarks only |
| **Search-ad and SEO poisoning** | Phishing clones placed at the top of search results | Never use search ads to reach crypto sites |
| **DNS / domain hijack** | A real project's domain taken over and pointed to a drainer | Device-screen verification on every signature |
| **Front-end compromise** | Real site's web code altered | Same |
| **Browser-in-the-browser** | Fake login popup drawn inside a page | Popup that can't leave the browser window is fake |
| **Malicious RPC endpoint** | Network settings from a scam site that spy or show false data | Known RPCs or your own node |
| **Rogue Wi-Fi / interception** | Public network redirects or injects content | Own connection, VPN, HTTPS, bookmarks |
| **Compromised Discord or X accounts** | Real accounts used to post drainer links | Cross-check across official channels |
| **Fake browser wallet popups** | Web page imitates a wallet extension popup | Real wallet popups appear as separate windows |

---

## 9. Key Generation Weaknesses

| Scam / flaw | What it is | Stop it |
|---|---|---|
| **Weak random number generators** | Wallet software with poor randomness creates guessable keys (for example the "Milk Sad" flaw in a command-line wallet tool, 2023) | Use well-reviewed wallets. Hardware or dice entropy. |
| **Flawed vanity-address generators** | Tools that create addresses with custom patterns but recoverable keys ("Profanity", 2022: about USD 160m lost by one firm) | Don't use vanity-address generators |
| **Brain wallets** | Keys derived from a memorable phrase, which gets guessed | Never use human-chosen seeds |
| **Online seed generators** | Websites that create (and keep) seeds | Seeds only from your device |
| **Seed split in halves** | Each half drastically weakens the remaining search space | Multisig or Shamir instead |

---

## 10. Hardware Attacks

| Attack | What it is | Stop it |
|---|---|---|
| **Physical key extraction** | Lab attacks on devices without a secure element (older models) | Strong passphrase. Modern devices. |
| **Evil maid** | Device swapped or modified while unattended | Tamper seals, safe storage, anti-phishing words (Coldcard) |
| **Malicious USB cables / chargers** | Cables or ports that can inject data | Own cables. Data blockers. |
| **Display spoofing via tampered device** | Modified device shows false information | Buy direct. Authenticity check. |
| **Firmware downgrade** | Forcing old firmware with known flaws | Keep firmware current. Don't disable authenticity checks. |

---

## 11. Account Takeover

| Attack | What it is | Stop it |
|---|---|---|
| **SIM swap** | Phone number moved to the attacker. SMS codes reset accounts. | Carrier PIN. Hardware keys. No SMS 2FA. |
| **Session-cookie theft** | Info-stealers take logged-in sessions, bypassing passwords and 2FA | Clean devices. Short sessions. Hardware keys. |
| **Email takeover** | Email access leads to exchange resets | Hardware keys on email |
| **API key theft** | Stolen exchange API keys used for trading or withdrawals | No withdrawal rights on API keys. IP allowlists. |
| **Password reuse / credential stuffing** | Leaked passwords tried on crypto sites | Unique passwords via a password manager |
| **Insider data theft** | Exchange or vendor staff leak customer data (exchange support staff, 2025) | Minimal data. Treat all contact as hostile. |

---

## 12. Protocol and DeFi Exploits That Hit Users

These target protocols, but users lose deposits.

| Exploit | What it is | Stop it |
|---|---|---|
| **Flash-loan attack** | Borrow-and-repay in one transaction to manipulate a protocol | Prefer audited, battle-tested protocols. Limit exposure. |
| **Oracle manipulation** | Price feeds manipulated to drain lending pools | Same |
| **Reentrancy and logic bugs** | Smart contract flaws exploited to withdraw funds | Audits, bug bounties, track record |
| **Bridge hacks** | Cross-chain bridges drained via key or contract compromise | Minimise bridge usage and time on bridges |
| **Admin key compromise** | Protocol's privileged keys stolen | Prefer timelocks and multisig governance |
| **Governance takeover** | Attacker gains voting power to pass malicious proposals | Watch governance. Diversify. |
| **Exit scam** | Team drains the protocol | Known teams, audits, timelocks |
| **Fake MEV / arbitrage bot contracts** | "Free bot" code that sends your deposit to the scammer | Never fund unaudited code |

---

## 13. Trading-Level Attacks

| Attack | What it is | Stop it |
|---|---|---|
| **Sandwich attack** | Bots place trades before and after yours to profit from your slippage | Low slippage. MEV-protected transaction routing. |
| **Front-running** | Others copy and jump ahead of your pending transaction | Private transaction routing |
| **Fake liquidity / wash trading** | Inflated volume and liquidity to lure buyers | Check real liquidity and holders |
| **Price-display manipulation** | Thin markets manipulated to show false prices | Use reliable price sources |

---

## 14. Defence Summary

```text
VERIFY ON DEVICE: every address, amount, contract, signature. Full address, every character.
NEVER: blind-sign, unlimited approvals, unknown tokens, links in token names, public seeds.
SOURCES: bookmarks only. Official software only. Buy hardware direct.
SEED: generated on your device only. Never typed into websites. Never photographed.
CONTRACTS: check the official contract address for every token. Use security scanners.
CONFIRMATIONS: wait for them in your own wallet. Proof from others means nothing.
DEVICES: dedicated crypto device, separate browser profile, current firmware.
ACCOUNTS: hardware keys, no SMS 2FA, carrier PIN, no withdrawal rights on API keys.
REVOKE: review and revoke approvals regularly.
```

---

<div align="center">

**Author | Gresa Hisa**

</div>
