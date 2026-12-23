# MEMECOIN SCAMS — DETAILED REFERENCE

**Scope:** How memecoin scams work, what they look like on-chain, and how to check before you buy. Written for recognising and avoiding them.

Companion documents: **crypto-technical-scams.md**, **crypto-social-engineering-scams.md**, **crypto-self-custody-and-privacy.md**.

> **Baseline:** most memecoins are not investments. Even "honest" ones are mostly a zero-sum game where early holders sell to later buyers. Scams sit on top of an already unfavourable structure.

---

## Contents

0. [Situation](#0-situation)
1. [How Memecoin Launches Work](#1-how-memecoin-launches-work)
2. [Why the Odds Are Against Buyers](#2-why-the-odds-are-against-buyers)
3. [Rug Pulls](#3-rug-pulls)
4. [Contract Traps on EVM Chains](#4-contract-traps-on-evm-chains)
5. [Contract Traps on Solana](#5-contract-traps-on-solana)
6. [Insider Schemes: Snipers, Bundles, Hidden Dev Wallets](#6-insider-schemes-snipers-bundles-hidden-dev-wallets)
7. [Promotion Schemes](#7-promotion-schemes)
8. [Celebrity, Political and Impersonation Tokens](#8-celebrity-political-and-impersonation-tokens)
9. [Fake Contract Addresses and Copycats](#9-fake-contract-addresses-and-copycats)
10. [Market Manipulation](#10-market-manipulation)
11. [Presales and Launchpad Scams](#11-presales-and-launchpad-scams)
12. [Trading-Tool Risks](#12-trading-tool-risks)
13. [After-the-Rug Scams](#13-after-the-rug-scams)
14. [Real Cases](#14-real-cases)
15. [Pre-Buy Checklist](#15-pre-buy-checklist)
16. [Wallet Hygiene for Memecoin Trading](#16-wallet-hygiene-for-memecoin-trading)
17. [Legal Position and Recourse](#17-legal-position-and-recourse)
18. [Pocket Card](#18-pocket-card)

---

## 0. Situation

- **Most launches are fraudulent.** A Solidus Labs report (May 2025) linked **98.6%** of tokens launched on pump.fun to rug pulls or pump-and-dumps. Of over **7 million** tokens launched there, only about **97,000** kept at least USD 1,000 in liquidity. On Raydium, **93% of 388,000** liquidity pools showed rug-pull characteristics ([ForkLog](https://forklog.com/en/report-98-of-pump-funs-memecoins-deemed-scams/)).
- **US securities protection doesn't apply.** In February 2025, SEC staff said memecoins generally aren't securities, so securities-law protections such as disclosure rules don't apply. Fraud remains illegal under other laws.
- **Political tokens.** In February 2025, Argentina's president promoted the **LIBRA** token. It spiked, then collapsed within hours. Insiders profited, thousands of buyers lost., investigators were examining an alleged USD 5 million arrangement tied to the promotion, which is alleged, not proven ([MercoPress](https://en.mercopress.com/2026/03/16/argentine-court-probe-finds-alleged-us-5-million-deal-tied-to-milei-s-promotion-of-libra)).
- **Bundled sniping is the 2026 pattern.** In May 2026, Bubblemaps flagged the MYSTERY token: **90 fresh wallets funded from one source bought 90% of supply at launch**. The price fell about 75% from its peak ([Cointelegraph](https://cointelegraph.com/news/bubblemaps-flags-mystery-over-90-wallet-launch-sniping-cluster?rand=6792)).

---

## 1. How Memecoin Launches Work

### Key terms

| Term | Meaning |
|---|---|
| **Contract address (CA)** | The token's unique on-chain address. Names and tickers can be copied. **The CA can't.** |
| **Liquidity pool (LP)** | Pool of token + SOL/ETH on a DEX that makes trading possible |
| **LP tokens** | Receipt for the liquidity. Whoever holds them can withdraw the pool. |
| **LP locked / burned** | Locked for a period (can be withdrawn after) or burned (permanent) |
| **Bonding curve** | Launchpad mechanism (e.g., pump.fun) where price rises automatically with each buy until the token "graduates" to a DEX |
| **Graduation / migration** | Moving from the bonding curve to a normal DEX pool |
| **Market cap (MC)** | Price × circulating supply. Easy to inflate on thin liquidity. |
| **FDV** | Fully diluted value: price × total supply |
| **Dev wallet** | The creator's wallet |
| **Sniper** | Wallet (often a bot) that buys in the first block(s) of a launch |
| **Bundle** | Several buys packed into the same block, often from many wallets controlled by one party |
| **KOL** | "Key opinion leader": influencer who promotes ("calls") tokens |
| **Mint / freeze authority** (Solana) | Rights to create new tokens or freeze holders' tokens |
| **Owner functions** (EVM) | Special contract functions the owner can call: fees, blacklist, pause, mint |
| **Renounced** | Owner gave up control. Must be verified on-chain, not taken on trust. |
| **Exit liquidity** | Later buyers whose purchases let earlier holders sell at a profit |

### Typical lifecycle

```text
Creation -> Snipers/bundles buy in first blocks -> Promotion (KOLs, groups, X)
-> Retail buys, price spikes -> Insiders sell into the demand
-> Price collapses (rug, dump or slow bleed) -> Follow-up scams on holders
```

---

## 2. Why the Odds Are Against Buyers

- **Insiders buy first, retail buys last.** Snipers, bundles and the dev get tokens at the lowest prices, often seconds after creation.
- **Promotion happens after insiders are positioned.** By the time you see a token trending, early wallets usually hold a large share at a far lower price.
- **Thin liquidity inflates numbers.** A few thousand dollars can push the market cap into the millions. That "market cap" can't actually be sold.
- **Every seller needs a buyer.** Without real use, profits for some are losses for others, minus fees and bot extraction.
- **Information asymmetry.** Insiders know their plans. You see charts and posts.

---

## 3. Rug Pulls

| Type | What happens | On-chain signs | How to check before buying |
|---|---|---|---|
| **Hard rug (liquidity pull)** | Creator removes the liquidity pool. Price goes to near zero instantly. Holders can't sell. | LP tokens held by dev, LP unlocked or lock expiring soon | LP **burned** (or locked long-term, verified on-chain) |
| **Soft rug (dump)** | Dev or insiders sell their large holdings into buyers. The pool stays but the price collapses. | Dev or cluster holds large %, sells start after promotion | Low dev and top-holder concentration. No large clusters. |
| **Slow rug** | Insiders sell gradually over days or weeks while the community is kept busy with "updates" | Steady sells from linked wallets, price bleeding | Watch holder changes over time. Bubblemaps clusters. |
| **Abandonment** | Team disappears after raising funds. Socials deleted. | Socials inactive, dev wallet emptied | Team history, long-lived socials |
| **Rug via contract** | Owner functions used to trap or tax holders (Sections 4–5) | Fees changed, trading paused, blacklists | Contract scan, ownership checks |

---

## 4. Contract Traps on EVM Chains

(Ethereum, Base, BNB Chain, Arbitrum and others.)

| Trap | What it does | Check |
|---|---|---|
| **Honeypot** | You can buy, but selling fails or is blocked | Honeypot simulators and token scanners (simulated sell) |
| **Sell-tax switch** | Owner can raise sell tax up to ~100% at any time | Look for adjustable tax functions. Current buy and sell taxes. |
| **Blacklist** | Owner can block specific addresses from selling | Blacklist functions in the contract |
| **Trading pause** | Owner can stop all trading ("trading enabled" toggle) | Pause or trading-enabled functions |
| **Max transaction / max wallet** | Limits that can be lowered to stop you from selling meaningful amounts | Adjustable limits |
| **Hidden mint** | Owner can create new tokens and dump them | Mint functions. Total supply changes. |
| **Upgradeable proxy** | Contract logic can be replaced after launch | Proxy pattern. Who controls the upgrade. |
| **Fake renounce** | Ownership "renounced" but another admin role or proxy keeps control | Check all privileged roles, not only "owner" |
| **Unverified source code** | Code isn't published, so nobody can check it | Explorer shows "verified" source. Unverified = avoid. |
| **Cooldowns and anti-bot rules** | Sold as anti-bot, but can be used to block selling | Adjustable cooldown functions |
| **Fee to external wallet** | Taxes routed to a dev wallet that dumps them | Where fees go |

**Tools:** token-security scanners (for example GoPlus, Token Sniffer, De.Fi Scanner, honeypot simulators), the block explorer's contract tab (verified code, read/write functions).

---

## 5. Contract Traps on Solana

| Trap | What it does | Check |
|---|---|---|
| **Mint authority not revoked** | Creator can mint unlimited new tokens and dump them | Mint authority = revoked/none |
| **Freeze authority not revoked** | Creator can freeze your tokens so you can't sell (a Solana honeypot) | Freeze authority = revoked/none |
| **Token-2022: transfer fee** | Fee taken on every transfer, possibly changeable | Extensions on the token |
| **Token-2022: permanent delegate** | A designated address can move or burn tokens **from any holder's wallet** | Permanent delegate = none |
| **Token-2022: transfer hook** | Custom code runs on every transfer and can block sells | Transfer hook = none or known program |
| **Mutable metadata** | Name, ticker and image can be changed later (impersonation, bait-and-switch) | Metadata immutable |
| **LP not burned after migration** | Liquidity can be withdrawn | LP burned |
| **Launchpad defaults** | Major launchpads typically create tokens with mint and freeze authority revoked, but tokens created elsewhere may not | Always check, whatever the platform |

**Tools:** RugCheck, Solscan / Solana Explorer (token authorities and extensions), analytics terminals that show dev, sniper, bundle and insider percentages (for example GMGN and similar).

---

## 6. Insider Schemes: Snipers, Bundles, Hidden Dev Wallets

| Scheme | What happens | Signs | Check |
|---|---|---|---|
| **Sniping** | Bots or insiders buy in the first block(s), before anyone else can react | Large buys within seconds of creation | Sniper % in analytics tools |
| **Bundled launch** | Dev buys a big share across many fresh wallets in the same block, so the holder list looks spread out | Many wallets with similar size buys in block 0–1, funded from one source | **Bundle %** in analytics. Bubblemaps clusters. |
| **Hidden dev wallets** | Dev's holdings split across wallets that look unrelated | Wallets funded from the same source shortly before launch | Funding-source tracing (Bubblemaps, explorer) |
| **Insider cabals** | A group coordinates: buy early, promote, sell in turn | Same wallets appear early in many tokens | Wallet history across launches |
| **Fresh-wallet clusters** | Dozens of brand-new wallets buy together (MYSTERY, 2026: 90 wallets, 90% of supply) | Wallets with no history | Fresh-wallet % metric |
| **Team / marketing allocations** | Large "marketing" or "team" wallets that get sold | Large non-LP wallets labelled as team | Allocation size and lock status |
| **Dev sells after graduation** | Creator sells right after the token moves to a DEX | Dev wallet activity at migration | Dev holding % and history of their previous tokens |

**Rule of thumb:** if a handful of linked wallets control a large share of supply, they decide when the price collapses. You don't.

---

## 7. Promotion Schemes

| Scheme | What happens | Signs |
|---|---|---|
| **Paid KOL calls** | Influencer is paid in tokens or cash, often buys before posting, then sells into followers | Many influencers posting the same token at the same time, no disclosure |
| **Front-run call groups** | Group owners buy before "calling" the token to members | The "call" price is already far above the first buys |
| **Pump-and-dump groups** | Telegram or Discord groups coordinate a buy at a set time. Organisers sell into the rush. | Countdown to a "pump" |
| **Bot shilling** | Bot accounts flood X replies, Telegram and Discord with hype | Repetitive comments, new accounts, identical phrasing |
| **Fake engagement** | Bought followers, likes and members make a project look popular | High followers, low real interaction |
| **Paid trending and boosts** | Paid placement on token-tracking sites and "trending" lists | Paid boosts are advertising, not endorsement |
| **Fake listing rumours** | "Major exchange listing confirmed" | No announcement from the exchange itself |
| **Fake partnerships** | Claimed partnerships with known brands or projects | No confirmation from the partner |
| **"Dev is doxxed / based"** | Trust signals that can't be verified | Claims without checkable identity or history |
| **Livestream / spaces hype** | Live events build FOMO while insiders sell | Urgency during the stream |

---

## 8. Celebrity, Political and Impersonation Tokens

| Scheme | What happens | Signs |
|---|---|---|
| **Hacked celebrity accounts** | A real celebrity's or brand's account is hijacked to post a contract address. Attackers dump on buyers. | Sudden token post out of character, deleted later |
| **Impersonation tokens** | Tokens named after public figures, governments or brands without their involvement (e.g., fake tokens using a head of state's name) | No official confirmation |
| **Real celebrity launches with insider extraction** | Genuine endorsement, but insiders or snipers hold most of the supply and sell into fans (patterns seen in LIBRA 2025 and other celebrity launches) | Massive early concentration, collapse within hours |
| **News-driven copycats** | Tokens launched minutes after a news event, riding the headline | Name matches today's news, no substance |
| **Fake "official" tokens of companies or countries** | Claims of being an official coin | Check the organisation's official site |

---

## 9. Fake Contract Addresses and Copycats

| Scheme | What happens | Defence |
|---|---|---|
| **Copycat tickers** | Dozens of tokens with the same name and ticker as a popular one | Use only the CA from the official source |
| **Fake CA in replies** | Bot replies under real posts with a fake contract address | Never copy a CA from replies |
| **Fake official accounts** | Clone X, Telegram or Discord accounts post a different CA | Verify across several official channels |
| **Look-alike images and names** | Visual copies in token lists | Compare the CA, not the logo |
| **"Migration" to a new CA** | Fake announcement of a new contract | Confirm via original official channels |
| **Fake DEX pages** | Clone trading pages show the right name with a different CA | Bookmarks, verified CA |

**Rule:** the contract address is the only identity. Names, tickers, logos and websites can all be copied.

---

## 10. Market Manipulation

| Tactic | What happens | Signs |
|---|---|---|
| **Volume bots / wash trading** | Bots trade back and forth to fake activity and reach "trending" | High volume, few unique traders, repetitive trade sizes |
| **Fake holder counts** | Tiny amounts sent to thousands of wallets to inflate "holders" | Many holders with dust amounts |
| **Thin-liquidity market cap** | Small buys create a big "market cap" that can't be sold | Market cap far larger than liquidity |
| **Price painting** | Small trades at key moments to draw chart patterns that attract buyers | Pattern-perfect charts on thin volume |
| **Fake buy walls / buy pressure** | Large visible buys from insiders to trigger FOMO, followed by bigger sells | Big buys right before big sells from linked wallets |
| **Sandwich attacks on your trade** | Bots trade around your purchase when your slippage is high | You paid far more than the quoted price |

---

## 11. Presales and Launchpad Scams

| Scam | What happens | Defence |
|---|---|---|
| **Presale exit** | Buyers send SOL/ETH to a "presale wallet". No token, or the team disappears. | Avoid presales to plain wallet addresses |
| **Fake launchpad** | Clone or invented launchpad collects deposits | Only known platforms, by bookmark |
| **Whitelist scams** | Pay or connect your wallet to "get whitelisted" | No payment or connection for whitelists |
| **"Stealth / fair launch" claims** | Marketing claims of fairness hide insider bundles | Check bundles and snipers on-chain |
| **Vesting promises** | "Team tokens are vested" without an on-chain lock | Verify locks on-chain |

---

## 12. Trading-Tool Risks

| Risk | What happens | Defence |
|---|---|---|
| **Telegram trading bots holding your keys** | Many bots create or import a wallet inside the bot, so the bot or its operator controls your funds | Fund bot wallets only with amounts you can lose. Never import your main wallet. |
| **Bot exploits** | Several popular trading bots have been exploited (2023–2024), draining user wallets | Small balances. Withdraw profits regularly. |
| **Fake bot clones** | Copies of popular bots with near-identical names steal keys | Official links only |
| **Copy-trading traps** | Wallets that look highly profitable get tracked and copied, then used to dump on copiers | Don't blindly copy wallets |
| **High slippage settings** | Bots sandwich your trade | Low slippage. MEV-protected routing where available. |
| **Malicious "sniper" tools and scripts** | Free tools or scripts that contain wallet stealers | Don't run unknown code on your devices |
| **Fake trading terminals** | Clone web terminals that drain on connect | Bookmarks only |

---

## 13. After-the-Rug Scams

| Scam | What happens | Defence |
|---|---|---|
| **"Community takeover" (CTO) contributions** | Strangers ask holders to send funds to "revive" a dead token | Don't send funds to revive tokens |
| **Relaunch / V2 migration** | "Send your old tokens or connect to claim V2" leads to a drainer | Ignore |
| **Holder airdrops** | "All holders get compensation, claim here" leads to a drainer | Ignore |
| **OTC buyback offers** | "Dev wants to buy your bag, send first" | Ignore |
| **Recovery scams** | "We can recover your rug losses" for a fee | Ignore |
| **Same team, new token** | The team relaunches under a new name | Check dev wallet history |

---

## 14. Real Cases

| Case | What happened | Lesson |
|---|---|---|
| **pump.fun statistics (Solidus Labs, 2025)** | 98.6% of tokens linked to fraud. Only ~97,000 of over 7 million kept USD 1,000+ liquidity. | The base rate is almost total failure |
| **Raydium pools (same report)** | 93% of 388,000 pools showed rug characteristics | Graduation to a DEX isn't a safety signal |
| **LIBRA (Feb 2025)** | Head-of-state endorsement, spike, collapse within hours, insiders profited. Investigation ongoing; an alleged USD 5m deal is unproven. | Endorsements, even from leaders, don't protect buyers |
| **Celebrity token launches (2024–2025)** | Several influencer launches collapsed by over 90% within hours, with snipers holding large early shares and lawsuits following | Fame attracts snipers and exit liquidity |
| **MYSTERY (May 2026)** | 90 fresh wallets from one funding source bought 90% of supply at launch. Price fell about 75%. | Check funding clusters before buying |
| **Hacked celebrity accounts** | Real accounts posted token addresses. Attackers sold into the rush. | Out-of-character token posts are red flags |
| **Trading-bot exploits (2023–2024)** | Bot vulnerabilities drained user wallets | Never keep large balances in bot wallets |

---

## 15. Pre-Buy Checklist

These are warning signs, not guarantees. A token can pass every check and still collapse.

### Identity
- [ ] Contract address from the **official source**, confirmed across at least two channels
- [ ] Not a copycat: same name, different CA tokens exist?
- [ ] Socials older than the token, with real interaction

### Contract (EVM)
- [ ] Source code **verified** on the explorer
- [ ] **Sell simulation passes** (honeypot check)
- [ ] Buy and sell taxes low and **not adjustable**
- [ ] No blacklist, pause, mint or adjustable limits, **or** ownership truly renounced with no other admin roles
- [ ] Not an upgradeable proxy controlled by the team

### Token (Solana)
- [ ] **Mint authority revoked**
- [ ] **Freeze authority revoked**
- [ ] No permanent delegate, no unknown transfer hook, no adjustable transfer fee
- [ ] Metadata immutable

### Liquidity
- [ ] LP **burned** or locked long-term (verified on-chain, check the expiry)
- [ ] Liquidity reasonable relative to market cap

### Holders
- [ ] Dev holding low, and dev's **previous tokens** didn't rug
- [ ] Top 10 holders (excluding LP and burn addresses) not concentrated
- [ ] **Bundle %, sniper %, insider %, fresh-wallet %** low (analytics tools)
- [ ] No large wallet clusters with a common funding source (Bubblemaps)

### Activity
- [ ] Volume from many unique traders, not repeated identical trades
- [ ] Holder count not inflated by dust
- [ ] Promotion disclosed, not coordinated paid calls

### Your position
- [ ] Amount you can lose **completely**
- [ ] Bought with a **burner wallet** (Section 16)
- [ ] Low slippage, MEV-protected routing
- [ ] Exit plan decided before buying

---

## 16. Wallet Hygiene for Memecoin Trading

| Rule | Why |
|---|---|
| **Separate burner hot wallet** for memecoins, funded with small amounts | Drainers and exploits hit only that wallet |
| **Never connect your savings wallet** to memecoin sites, bots or terminals | Your main holdings stay out of reach |
| **No unlimited approvals.** Revoke after trading. | Old approvals get exploited |
| **Bot wallets: small balances, withdraw profits often** | Bot exploits and custody risk |
| **Bookmarks for DEXs, terminals and scanners** | Clone sites are everywhere |
| **Ignore airdropped tokens and links in token names** | Bait (see crypto-technical-scams.md) |
| **Separate browser profile** for trading | Limits extension and session risk |
| **Track trades for tax** | Gains and income may be taxable depending on your country and status |

---

## 17. Legal Position and Recourse

- **United States:** SEC staff (February 2025) consider memecoins generally not securities, so no securities-law protections. Fraud and market manipulation can still be prosecuted under other laws.
- **Switzerland / EU:** fraud and market manipulation laws apply in principle, but anonymous creators and cross-border structures make recovery rare.
- **Reality:** money lost in rugs is almost never recovered. **Recovery offers after a rug are scams.**
- **Report anyway:** police (Switzerland: cantonal police and the Federal Office for Cyber Security reporting form), the platform involved, and scam-address databases. Reports help investigations and warn others.

---

## 18. Pocket Card

```text
MEMECOINS - POCKET CARD

BASE RATE: ~98% of launches on major launchpads linked to rugs or pump-and-dumps.
CA IS THE ONLY IDENTITY. Names, tickers, logos, sites can be copied.
CA from official source, confirmed twice. Never from replies or DMs.

EVM: verified code, sell simulation passes, no adjustable tax/blacklist/pause/mint.
SOLANA: mint + freeze authority revoked, no permanent delegate, immutable metadata.
LP: burned or long-locked (check expiry).
HOLDERS: low dev %, low top-10, low bundles/snipers/insiders/fresh wallets, no clusters.

PROMOTION = insiders already positioned. Paid trending is advertising.
BURNER WALLET only. Small amounts. Low slippage. Revoke approvals.
AFTER A RUG: no CTO donations, no V2 claims, no recovery services.
Only use money you can lose completely.
```

---

<div align="center">

**Author | Gresa Hisa**

</div>
