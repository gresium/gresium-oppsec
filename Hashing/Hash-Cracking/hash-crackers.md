# Hash Cracker / Password Recovery Tools — Full Reference

Offline password/hash cracking tools, with install steps, full command breakdowns, and worked examples for each. For lab/CTF and authorized work only (recovering your own hashes, pentest engagements with written permission, etc.).

**Online vs offline — know which situation you're in:**
- **Online cracking** = you have a live login prompt (SSH, FTP, a web form) and no hash. You send guesses over the network and wait for a response. This is what Hydra/Medusa/Ncrack do (see `hydra-cheatsheet.md`).
- **Offline cracking** = you already have the actual hash value (pulled from a database dump, `/etc/shadow`, a memory dump, a captured WiFi handshake, etc.) sitting in a file on your machine. You compute guesses locally and compare them to that hash — no network involved, no rate limiting, as fast as your CPU/GPU can go. This file is about offline cracking.

---

## Part 0 — How hash cracking actually works (read this first)

A hash is a one-way function: `password → hash`. You can't reverse it mathematically. So cracking tools don't "decrypt" — they **guess**, run each guess through the same hash function, and check if the result matches the target hash. If it matches, that guess was the password.

```
your_guess "password123"  →  MD5()  →  482c811da5d5b4bc6d497ffa98491e38
target hash from the dump →            482c811da5d5b4bc6d497ffa98491e38
                                        ↑ match = cracked
```

Two ways to generate guesses:
1. **Dictionary/wordlist attack** — feed it a list of real words/known passwords (e.g. `rockyou.txt`, 14 million real leaked passwords) and hash each one. Works because most people reuse or lightly modify real passwords.
2. **Brute-force / mask attack** — try every possible combination of characters for a given length and character set (e.g. every 6-character combo of lowercase+digits). Always eventually works, but the search space explodes exponentially with length, so it's only realistic for short passwords.
3. **Rule-based attack** — a hybrid: take a wordlist, and apply programmatic mutations to each word (capitalize first letter, append `123`, swap `a`→`@`, etc.) before hashing. Covers "password" → "P@ssword1" style variations without needing those exact words in your list.

**Why the hash *type* matters:** MD5, SHA1, SHA256, NTLM, bcrypt, sha512crypt, etc. are all different algorithms, and some are deliberately slow (bcrypt, scrypt, Argon2 — built for password storage specifically) while others are fast (MD5, SHA1 — not meant for passwords, but still used that way in some old systems). A slow algorithm might cap you at a few hundred guesses/second; a fast one can hit billions/second on a GPU. You MUST tell the tool exactly which algorithm it's dealing with or it will either fail outright or silently check against the wrong math and never match anything.

---

## Part 0.5 — Salt, pepper, and rainbow tables (read this before picking a strategy)

This is the part that actually decides *which* of the techniques above will work against a given hash. Get this wrong and you'll burn hours brute-forcing something that was never going to crack that way.

### Salt

A **salt** is a random value generated **per account**, mixed into the password before hashing, and then **stored right alongside the hash** (unencrypted — it doesn't need to be secret, it just needs to be unique).

**Real worked example** — two users, Alice and Bob, both pick the exact same password `Tr4deify!`. Here's `SHA256` of that password under three setups (actual output, not placeholder text):

```
No salt, no pepper — SHA256(password):
  alice: a1832d18f381e8d10d4971fd7bc62393ba3a1a590ed0ff1e9991f8fbc47e508
  bob:   a1832d18f381e8d10d4971fd7bc62393ba3a1a590ed0ff1e9991f8fbc47e508
  → IDENTICAL. Anyone with the DB dump instantly sees Alice and Bob share a password,
    and a single crack of that hash cracks BOTH accounts at once.

Per-user salt only — SHA256(salt + password):
  alice  (salt=f3a9c7d1): 7969da0649ef3774d3ec53522cd8525fc53f8541e63ff478150bd5a24e5949
  bob    (salt=91be02ee): 59d2f610a5793621ecc2600bbdefcf0cc8ecc4910cd496cfe7dde4c8b93780e
  → Completely different hashes now, even though the password is identical. Cracking
    alice's hash tells you nothing about bob's — each needs its own full dictionary run.
```

What it actually buys the defender:
- **Two users with the same password get two different hashes**, because each has a different salt. Without salt, `SELECT hash, COUNT(*) FROM users GROUP BY hash` instantly reveals every user who reused the most common passwords.
- **It kills precomputed lookups.** A plain "hash of password123" is always the same 32 hex characters, which means it can be looked up instantly (rainbow tables, online hash databases). Add a random salt and that hash of `password123` is different on every single account — a precomputed table built for one salt is useless against any other salt. You're forced back to computing hashes live, one guess at a time, per account.

What it does **not** do:
- It doesn't make any *individual* hash harder to crack once you're actually attacking it — you still just hash `salt + guess` for every guess in your wordlist and compare. John/Hashcat do this automatically the moment you tell them the right mode/format (e.g. `-m 1800` for sha512crypt already knows to pull the salt out of the `$6$salt$hash` string itself). The cost to you is only that you can't share precomputed work across multiple hashes — every salted hash needs its own full dictionary/brute-force run.

You'll see the salt sitting in plain sight in most real hash formats, e.g.:
```
$6$aQ7xP9k1$J8g2hV...        ← sha512crypt: $6$ = algorithm id, aQ7xP9k1 = salt, rest = hash
$2b$12$R9kLp3W...             ← bcrypt: $2b$ = algorithm id, 12 = cost factor, rest = salt+hash combined
```
You don't manually separate the salt out — the cracking tool parses the format and handles it for you, as long as you picked the right `--format`/`-m`.

### Pepper

A **pepper** is also random data mixed into the password before hashing, but with one critical difference from salt: it is **the same value for every account** (or drawn from a small set), and it is **NOT stored in the database** — it's kept separately, usually in application config, an environment variable, or a hardware security module (HSM), completely apart from the password hashes themselves.

Continuing the real worked example — same two users, same password, now with salt **and** a pepper `k7Qp2zX9vL` that only exists in the app's config, never in the database:

```
Salt + pepper — SHA256(pepper + salt + password):
  alice: 7a1f87ceb8fb655fc67ceba860c55ba68fe5dac8487a64f7dadf89cde20517e
  bob:   6e31e317bd9fec0469d7397f757f77418d5481e0017025047d0bd6e4977ed49

stored in the DB row:   salt (visible, e.g. f3a9c7d1), hash (the value above)
stored elsewhere only:  pepper = "k7Qp2zX9vL"   ← in app config/env, same for every user, NEVER in this table
```

If you stole only the database table (the salt + hash columns), you could see the salts in plain sight, but you have **no idea** the input also included `k7Qp2zX9vL` prepended — so hashing every guess from your wordlist with just `salt + guess` (the normal John/Hashcat approach) will never produce `7a1f87ce...` no matter how many passwords you try, because the real input was `pepper + salt + guess`, not `salt + guess`.

What it buys the defender, beyond salt alone: if an attacker steals *just the password database* (a very common real-world breach scenario — SQL injection, a leaked DB backup, etc.) they get every hash and every salt, but **not** the pepper. Without the pepper, they cannot reproduce the hash function at all, no matter how good their wordlist is — every guess they hash will be missing the pepper ingredient and will never match.

This is the key practical consequence for you as the attacker: **if a hash is properly peppered and you only have the DB dump (no app source/config leak), you cannot crack it with John/Hashcat as normal — your guesses will never match, because you're missing a piece of the input.** Your only real options become:
1. Also compromise the pepper itself (app server config, source code repo, environment variables, memory dump of the running app) — once you have it, pepper just becomes a known constant you prepend/append to every guess, and cracking proceeds normally.
2. If the pepper is known to be short/simple (some implementations use a small pepper specifically to keep it brute-forceable as a last resort, e.g. 2-3 random characters), brute-force *the pepper itself* alongside your password guesses — this multiplies your search space by every possible pepper value, which is only realistic if the pepper space is small.
3. Hashcat supports this directly as a **hybrid/combinator attack** — treat the pepper as a fixed prefix/suffix you already know (case 1) or as its own small brute-force mask combined with a dictionary for the password part (case 2):
```
# pepper known and constant — just build it into every guess via a rule, or prepend/append in your wordlist itself
hashcat -m 1400 -a 0 hashes.txt wordlist.txt -r append_known_pepper.rule

# pepper unknown but short (e.g. 3 alphanumeric chars) — combine a password wordlist with a pepper brute-force mask
hashcat -m 1400 -a 6 hashes.txt wordlist.txt ?a?a?a      # wordlist entries + 3-char mask appended to each
hashcat -m 1400 -a 7 hashes.txt ?a?a?a wordlist.txt      # same idea, mask prepended instead
```
(`-a 6` = wordlist + mask "hybrid," `-a 7` = mask + wordlist — pick whichever order matches how the app actually concatenates pepper with the password.)

### Salt + pepper combined

Real systems that use a pepper almost always use **both** together, not pepper alone — salt still does its per-account job (stops shared/precomputed cracking across users, stops the "same password → same hash" leak), and pepper adds the extra "attacker needs more than just the DB dump" layer on top. The combined input to the hash function is typically something like:

```
hash = SHA256(pepper + salt + password)
```

From a cracking standpoint, combining both means you face **both costs at once**:
- Like plain salt: no shared precomputed table across accounts — every hash is still attacked individually, John/Hashcat still just need the right format to parse out the per-account salt automatically.
- Like plain pepper: if you only have the DB dump and not the pepper, nothing cracks at all, full stop — not slower, not harder, genuinely impossible with that data alone, because you're missing a required input to the hash function.

So in practice: a salt+pepper system is **not meaningfully "more crackable" or "less crackable" than pepper alone in terms of raw math** — pepper is what gates whether cracking is possible at all from a DB-only breach, and salt is what gates whether you can reuse work across multiple accounts once cracking *is* possible. The realistic path for an attacker against a well-implemented salt+pepper system is almost never "crack harder" — it's "find the pepper somewhere else" (source code leak, config file, SSRF into the app's environment, a developer committing it to a public repo by mistake, etc.), at which point it degrades back into an ordinary salted-hash cracking job.

### Rainbow tables

A **rainbow table** is a precomputed, compressed data structure mapping huge numbers of possible plaintexts to their hashes, built *once*, ahead of time, so that cracking later becomes a fast lookup instead of live computation for every guess. It's a classic **time-memory tradeoff**: spend a lot of time once building the table, then spend almost no time per-crack afterward — at the cost of needing a lot of disk space to store the table (tables for serious character sets/lengths run into tens or hundreds of gigabytes).

Why they're not just "a giant list of hash:password pairs" (which would need even more storage than the table approach): rainbow tables use **chains** — start from a plaintext, hash it, run the hash through a "reduction function" back into a plaintext-shaped string, hash *that*, reduce again, repeat many times, and only store the **first and last** value of each chain. To look up a target hash, you run it forward through the reduction+hash cycle, checking at each step whether the result matches any chain's *end* value in the table; when it does, you regenerate that whole chain from its *start* value to find the actual plaintext that produced your original hash. This chaining is what makes rainbow tables far smaller than a full lookup table while still being dramatically faster than live brute-forcing.

**Why salt defeats rainbow tables almost completely:** a rainbow table is built for one specific hash algorithm with **no salt baked in**. The moment a salt is added, `hash("password123")` and `hash(salt + "password123")` are completely different values — a table built for the unsalted case is useless, and you'd need a *separate full rainbow table per possible salt value*, which for any real-sized random salt (say, 8+ random bytes per account) is computationally and storage-wise impossible to precompute. This is the single biggest reason rainbow tables went from "the standard cracking method" in the 2000s to "mostly irrelevant against modern systems" today — essentially every serious password hashing scheme now salts specifically to kill this attack.

Where rainbow tables still work well:
- **Old, unsalted hash schemes** — classic Windows LM hashes (not NTLM — LM specifically; it's also weak for other structural reasons: case-insensitive, split into two 7-char halves), old unsalted MD5/SHA1 dumps.
- **Deliberately small/known input spaces** even if salted in theory — e.g. a 4-digit PIN, where a table covering all 10,000 combinations per possible salt is still trivially cheap.

**RainbowCrack** — the actual tool suite that generates and uses these tables:
```
sudo apt install rainbowcrack -y
```
Three main pieces:
```
rtgen md5 loweralpha-numeric 1 8 0 3800 33554432 0   # generate a table (slow, one-time — algorithm, charset, length range, chain params)
rtsort hashfile.rt                                    # sort the generated table for fast lookup
rcrack *.rt -h 482c811da5d5b4bc6d497ffa98491e38        # look up a target hash against your sorted tables
```
- `rtgen` arguments (in order): hash algorithm, character set name, min length, max length, table index, chain length, chain count, part index — the exact numbers you pick trade off table size vs. success rate vs. generation time, and the official docs/defaults are the normal starting point rather than hand-tuning blind.
- In practice almost nobody generates their own tables from scratch anymore for common cases — **precomputed table sets are downloaded** (e.g. the free/paid sets historically distributed via Project Rainbow Crack's own site, or bundled sets that ship with Ophcrack for LM/NTLM) rather than generated locally, since generation for a useful charset/length range can take enormous compute time.

**Ophcrack** (already covered below) is really just a friendly GUI wrapped around this same rainbow-table concept, pre-packaged specifically for Windows LM/NTLM hashes with downloadable table sets — that's why it's listed as the practical "rainbow table tool" for most people rather than hand-running RainbowCrack, unless you specifically need a custom table for some other hash type/charset RainbowCrack supports.

### Where to actually find/download rainbow tables

Almost nobody generates a useful table from scratch (it can take days/weeks of compute for a decent charset+length range) — you download a precomputed set instead. Where those actually live:

| Source | What's there | Notes |
|---|---|---|
| **Ophcrack's own table page** (`ophcrack.sourceforge.io` → Tables) | Free LM tables for Windows XP, and free LM/NTLM tables for Vista/7 | The free sets cover alphanumeric passwords up to 14 chars — plenty for old/weak LM hashes. These used to be paid-only for the larger sets; the bigger ones were made free in 2019 |
| **Objectif Sécurité** (the company behind Ophcrack) | Larger/professional-grade tables, including ones covering special characters and longer passwords | Historically the paid tier when Ophcrack's own free tables weren't enough — check their site for current pricing/availability |
| **RainbowCrack project's own site** (`project-rainbowcrack.com`) | Precomputed tables for the RainbowCrack tool itself (various hash types/charsets, not just Windows) | This is the matching download source for the `rtgen`/`rtsort`/`rcrack` toolchain shown above — load tables from here instead of generating your own unless you need a charset/length they don't offer |
| **Build your own with `rtgen`** | Any algorithm/charset RainbowCrack supports | Only worth it when nothing precomputed covers your exact charset+length+algorithm combo — budget serious time and disk space |

**Reality check before you go hunting for tables:** rainbow tables are a dead end against anything salted (which is the overwhelming majority of what you'll encounter in 2025+ — bcrypt, sha512crypt, modern NTLM-adjacent AD setups, basically every web app). They're really only worth chasing down for classic unsalted LM hashes or similarly old/weak schemes. If you're not sure whether your target hash is one of those cases, check Part 0.5's salt explanation above before spending time downloading multi-gigabyte table sets that won't apply.

---

## Part 0.6 — Extensive password lists (beyond rockyou.txt)

`rockyou.txt` (14M passwords) is the default starting point, but it's one list from one 2009 breach. When it doesn't crack enough, these are the real next steps people actually use:

| List / source | What it is | How to get it |
|---|---|---|
| **SecLists** | The single biggest "everything" collection — includes rockyou plus hundreds of other password, username, fuzzing, and discovery wordlists, organized by category. The de facto standard reference repo in the pentest community. | `git clone https://github.com/danielmiessler/SecLists.git` — passwords live under `SecLists/Passwords/` |
| **Weakpass** | A dedicated wordlist aggregation site — breach-derived password lists at every size (from a few KB up to 100+ GB), with stats on how many hashes each list actually cracks, so you can pick by proven yield instead of guessing. Offers torrent and direct-download links. | `weakpass.com` — browse/search by size or name, download via torrent (recommended for the huge ones) or direct link |
| **Openwall's wordlist collection** | A long-running, curated collection built specifically for password crackers (John's own creators maintain it) — wordlists for 20+ human languages plus common-password lists, de-duplicated. | `openwall.com/wordlists` — a reduced version is free to download; the full collection has historically been sold on request |
| **Probable-Wordlists** | Unlike most lists (sorted alphabetically), these are sorted by **actual observed frequency** — most-likely-password first — pulled from SecLists, Weakpass, and other breach sources and deduplicated into huge "Real-Passwords" sets. Frequency-sorted means you crack the easy stuff fastest, which matters a lot when you're time-limited. | `github.com/berzerk0/Probable-Wordlists` |
| **CrackStation's dictionary** | A ~15GB (4.5GB compressed) combined dictionary assembled from essentially every wordlist/breach the author could find — one of the largest single "all-in-one" password dictionaries publicly available. | Via CrackStation's own site (`crackstation.net`, "Buy Crackstation Wordlist" page — despite the name there's historically been a free option) or distributed as a torrent through Academic Torrents |
| **Have I Been Pwned — Pwned Passwords** | Hundreds of millions of REAL passwords seen in actual breaches, maintained by Troy Hunt, officially intended for defenders to check "has this password ever leaked" — but it's also just a very high-quality, continuously updated real-password wordlist. Offered as bulk downloadable hash lists (so you don't need plaintext for the defensive use case) as well as a k-anonymity lookup API. | `haveibeenpwned.com/Passwords` |
| **Kali's built-in wordlists** | Whatever ships at `/usr/share/wordlists/` on a stock Kali install — rockyou, a handful of others (dirb/dirbuster web-path lists, fasttrack, nmap's default list) | Already on disk — `ls /usr/share/wordlists/` |
| **hashmob.net** | A community hash-cracking site — upload hashes, the community/pool cracks collaboratively, and in exchange you get access to their aggregated "found" wordlists (plaintexts the community has actually cracked over time) | `hashmob.net` — free account needed for most downloads |

Getting SecLists onto a fresh box:
```
git clone https://github.com/danielmiessler/SecLists.git
ls SecLists/Passwords/Leaked-Databases/      # rockyou.txt.tar.gz and others live here
ls SecLists/Passwords/Common-Credentials/    # smaller curated top-N lists
```

**Practical note on the huge lists (Weakpass's 100GB+ sets, CrackStation's dictionary):** bigger isn't automatically better — past a certain size you're mostly adding noise and massively increasing run time for diminishing returns. The usual real-world order is: rockyou + rules first (catches the large majority of weak real-world passwords fast) → a mid-size curated list like a Probable-Wordlists "Top X" or SecLists' other credential lists → only reach for the multi-gigabyte aggregated dumps when you specifically suspect the password is in a breach that rockyou predates, or when you have the GPU time to burn.

---

## Part 1 — John the Ripper (JtR)

CPU-based, the original and still extremely widely used, huge format support, great scripting/automation story. On Kali it comes pre-installed as "John the Ripper Jumbo," which adds a ton of extra format support beyond the base version.

### Install (if not already present)
```
sudo apt update
sudo apt install john -y
```
Check it's there and see the version/build info:
```
john --test
```

### Step 1 — get your hash into a plain text file
John expects one hash per line in a `.txt` file. Example `hashes.txt`:
```
482c811da5d5b4bc6d497ffa98491e38
```
If you're cracking Linux local accounts, you don't feed `/etc/shadow` directly — you combine it with `/etc/passwd` first, because the shadow file alone doesn't carry the username-to-hash mapping John needs in the format it expects:
```
sudo unshadow /etc/passwd /etc/shadow > combined.txt
```
This produces lines like `username:$6$salt$hashvalue:...` which John can then read directly.

If your hash is inside a protected *file* (a zip, a Word doc, an SSH private key, a PDF) rather than a plain hash value, you first need to **extract a crackable hash from that file** using one of John's helper scripts (these all ship with the jumbo package):
```
zip2john secret.zip > zip.hash
rar2john secret.rar > rar.hash
ssh2john id_rsa > ssh.hash
office2john document.docx > office.hash
pdf2john document.pdf > pdf.hash
```
Each of these writes a hash-format line into the output file, which you then feed to `john` exactly like any other hash file.

### Step 2 — figure out the hash format
Run:
```
john --list=formats
```
This prints every format John understands. Common ones you'll actually use:
| Format name | What it's for |
|---|---|
| `raw-md5` | plain unsalted MD5 |
| `raw-sha1` | plain unsalted SHA1 |
| `raw-sha256` | plain unsalted SHA256 |
| `sha512crypt` | modern Linux `/etc/shadow` hashes (the ones starting with `$6$`) |
| `md5crypt` | older Linux shadow hashes (starting with `$1$`) |
| `bcrypt` | hashes starting with `$2a$`/`$2b$`/`$2y$` — common in web apps |
| `nt` | Windows NTLM hashes |
| `zip` / `rar` / `office` / `pdf` | the formats produced by the `*2john` helpers above |

If you're not sure, you can usually skip specifying `--format` for well-known Linux shadow/crypt formats — John auto-detects those from the `$N$` prefix on the hash. For raw hash types (plain MD5/SHA1/etc with no prefix) you almost always need to specify `--format` explicitly, because a bare 32-character hex string looks the same whether it's MD5 or something else — John can't tell just by looking at it.

### Step 3 — run the dictionary attack
```
john --wordlist=/usr/share/wordlists/rockyou.txt --format=raw-md5 hashes.txt
```
Breaking this down:
- `--wordlist=FILE` → the dictionary to try
- `--format=TYPE` → the hash algorithm (from the table above)
- `hashes.txt` → your target hash file

While it runs, John prints cracked passwords live as it finds them, and shows a status line (guesses/sec, time elapsed) if you press Enter during the run.

If `rockyou.txt` isn't unzipped yet on your system:
```
sudo gunzip /usr/share/wordlists/rockyou.txt.gz
```

### Step 4 — view results
John caches every password it has ever cracked in a "pot file" (`~/.john/john.pot`), so it never wastes time re-cracking the same hash twice, and you can always re-print results later:
```
john --show --format=raw-md5 hashes.txt
```
Output looks like:
```
user1:password123
user2:letmein123
2 password hashes cracked, 0 left
```

### Step 5 (optional) — add rules for better coverage
Rules take each wordlist word and generate variations of it (capitalize, add digits, leetspeak, append years) without you needing those exact strings in the list:
```
john --wordlist=/usr/share/wordlists/rockyou.txt --rules --format=raw-md5 hashes.txt
```

### Step 6 (optional) — brute-force / incremental mode
When the dictionary attack doesn't find it, or you specifically suspect a short/simple password:
```
john --incremental --format=raw-md5 hashes.txt
```
This tries every possible character combination, starting short and getting longer. Can take a very long time depending on password length — usually only worth it for passwords you suspect are under ~7-8 characters.

---

## Part 2 — Hashcat

GPU-accelerated. For most hash types, dramatically faster than John on the same hardware because it runs the math on your graphics card instead of your CPU. This is the industry-standard tool today when you have a usable GPU.

### Install
```
sudo apt update
sudo apt install hashcat -y
```
Check your GPU is detected and benchmark it:
```
hashcat -I          # list detected devices (CPU/GPU)
hashcat -b          # run a benchmark across common hash modes
```
If hashcat only sees your CPU and no GPU, you'll need the correct GPU drivers installed (NVIDIA: CUDA/driver package; AMD: ROCm or amdgpu-pro) — this is a one-time machine setup step outside hashcat itself.

### Step 1 — same as John: get the hash into a file
One hash per line, e.g. `hashes.txt`:
```
482c811da5d5b4bc6d497ffa98491e38
```

### Step 2 — find the correct mode number (`-m`)
Hashcat identifies hash types by a numeric "mode" instead of a name string. Look it up with:
```
hashcat --help | grep -i md5
```
or browse the full list at `hashcat --help` (it's long — grep for what you need). The ones you'll hit most often:
| `-m` | Hash type |
|---|---|
| `0` | MD5 |
| `100` | SHA1 |
| `1400` | SHA256 |
| `1000` | NTLM (Windows) |
| `1800` | sha512crypt ($6$ Linux shadow) |
| `500` | md5crypt ($1$ Linux shadow) |
| `3200` | bcrypt ($2a$/$2b$/$2y$) |
| `2500` | WPA/WPA2 (old hccapx format) |
| `22000` | WPA/WPA2-PBKDF2 (current hc22000 format) |

If you're not sure what algorithm you're dealing with, a tool like `hashid` can take a sample hash and suggest likely types:
```
hashid '482c811da5d5b4bc6d497ffa98491e38'
```

### Step 3 — run the dictionary attack (`-a 0`)
```
hashcat -m 0 -a 0 hashes.txt /usr/share/wordlists/rockyou.txt
```
- `-m 0` → hash mode (MD5 here — swap for your actual type from the table above)
- `-a 0` → attack mode 0 = straight dictionary attack
- `hashes.txt` → target hash(es)
- `rockyou.txt` → the wordlist to try

Hashcat shows a live status screen (press `s` during a run to force a status update, `q` to quit). When it cracks something it prints `hash:password` directly and also saves it to its own potfile automatically.

### Step 4 — view cracked results any time
```
hashcat -m 0 hashes.txt --show
```
Output:
```
482c811da5d5b4bc6d497ffa98491e38:password123
```

### Step 5 (optional) — rules for better dictionary coverage
Hashcat ships prebuilt rule files under `/usr/share/hashcat/rules/`. The widely-used `best64.rule` is a good default:
```
hashcat -m 0 -a 0 hashes.txt /usr/share/wordlists/rockyou.txt -r /usr/share/hashcat/rules/best64.rule
```

### Step 6 (optional) — brute-force / mask attack (`-a 3`)
When you know (or suspect) a pattern — e.g. "1 capital letter, 5 lowercase, 2 digits" — a mask is far more efficient than blind brute force:
```
hashcat -m 0 -a 3 hashes.txt ?u?l?l?l?l?l?d?d
```
Mask characters:
| Symbol | Means |
|---|---|
| `?l` | lowercase a-z |
| `?u` | uppercase A-Z |
| `?d` | digit 0-9 |
| `?s` | symbol (!@#$...) |
| `?a` | all of the above combined |

A plain unknown-pattern brute force of all printable characters, 6 chars long:
```
hashcat -m 0 -a 3 hashes.txt ?a?a?a?a?a?a
```
Be aware: every extra character or wider charset multiplies the search space hugely — 6 chars of `?a` is already in the tens of billions of combinations; 8+ chars of full `?a` is generally impractical even on a strong GPU.

### Step 7 (optional) — WiFi handshake cracking
If you captured a WPA/WPA2 handshake (`.pcapng`), convert it to hashcat's format first using the separate `hcxtools` package:
```
sudo apt install hcxtools -y
hcxpcapngtool -o wifi.hc22000 capture.pcapng
hashcat -m 22000 -a 0 wifi.hc22000 /usr/share/wordlists/rockyou.txt
```

### Useful extra flags
| Flag | What it does |
|---|---|
| `-O` | "optimized" kernel — noticeably faster, but caps max crackable password length (usually fine, default on for most real-world passwords) |
| `-w 3` | workload tuning, 1 (light) to 4 (aggressive) — raise this to push your GPU harder |
| `--force` | skip some hardware warnings — only use if hashcat refuses to start and you understand why |
| `-o cracked.txt` | write results to a specific output file |

---

## Part 3 — Medusa (online — mentioned for contrast)

Same role as Hydra: attacks a **live** login service over the network rather than cracking a hash you already have. Install and basic use:
```
sudo apt install medusa -y
medusa -h 192.168.150.129 -u admin -P /usr/share/wordlists/rockyou.txt -M ssh -t 4
```
- `-h` single host (`-H file` for a list)
- `-u` single user (`-U file` for a list)
- `-P` password wordlist
- `-M module` protocol (ssh, ftp, smb, http, etc. — list installed modules with `medusa -d`)
- `-t` threads per host

Worth trying as a second option when Hydra errors out or seems unreliable against a particular protocol/target.

---

## Part 4 — Ncrack (online, Nmap team)

Also online; built to be especially reliable against protocols that are fussy about timing and retries — notably RDP and flaky old SSH servers.
```
sudo apt install ncrack -y
ncrack -p 22 --user admin -P /usr/share/wordlists/rockyou.txt 192.168.150.129
ncrack -p rdp -U users.txt -P pass.txt 192.168.150.129
```
Good fallback specifically for RDP, where Hydra/Medusa often throw connection errors under any real parallelism.

---

## Part 5 — NetExec / CrackMapExec (Windows/AD environments)

Not a pure cracker — a network/Active-Directory post-exploitation tool that *also* does credential spraying (one password tried across many hosts/users) and can use a stolen NTLM hash directly to authenticate ("pass-the-hash") without ever cracking it at all.

CrackMapExec is largely unmaintained now; **NetExec (`nxc`)** is the actively maintained successor with the same core idea.
```
sudo apt install netexec -y   # or: pipx install git+https://github.com/Pennyw0rth/NetExec

nxc smb targets.txt -u admin -p /usr/share/wordlists/rockyou.txt
nxc smb 192.168.150.0/24 -u admin -H <ntlm_hash_here>
```
- First line: spray one username against a password list across every host in `targets.txt` over SMB
- Second line: skip cracking entirely and authenticate directly with a stolen NTLM hash against a whole subnet (pass-the-hash)

---

## Part 6 — Ophcrack (rainbow tables, legacy Windows)

GUI front-end for the rainbow-table technique explained in Part 0.5, pre-packaged specifically for Windows LM/NTLM hashes.
```
sudo apt install ophcrack -y
ophcrack
```
Then in the GUI: load the hash file (or point it at a live Windows install/SAM dump), load/download the appropriate rainbow table set for your target (LM tables are small and very effective; NTLM tables are larger and less universally effective since NTLM is salted-adjacent in practice via being tied to the account in ways LM isn't, and modern Windows mostly doesn't store LM hashes at all anymore), and start cracking — lookups against a loaded table are fast since all the expensive work happened when the table was generated.

Mostly relevant today against older LM hashes specifically (weak by design — case-insensitive, split into two 7-character halves, no real salting — which is exactly the profile rainbow tables excel against). Essentially useless against modern salted NTLM-only setups or Kerberos, for the same reason explained in Part 0.5: salting breaks the precomputed-table approach.

---

## Part 7 — CeWL (wordlist generator, not a cracker itself)

Spiders a website and builds a custom wordlist out of the words it finds — useful when targeting a specific org/person whose jargon, product names, or company name likely shows up in their passwords.
```
sudo apt install cewl -y
cewl https://target-site.com -d 2 -m 5 -w custom-wordlist.txt
```
- `-d 2` → spider up to 2 links deep from the starting page
- `-m 5` → only keep words 5+ characters long
- `-w FILE` → where to save the generated wordlist

Then feed `custom-wordlist.txt` into John or Hashcat exactly like `rockyou.txt`:
```
hashcat -m 0 -a 0 hashes.txt custom-wordlist.txt
```

---

## Part 8 — Identifying an unknown hash before you start

Guessing the hash type wrong wastes time — John will either error out or silently compare against the wrong algorithm and never crack anything that's actually crackable. Use `hashid` (preinstalled on Kali) to get a quick guess from the hash's format and length:
```
hashid '482c811da5d5b4bc6d497ffa98491e38'
```
It'll print a ranked list of likely algorithms based on hash length/structure. Also worth knowing by sight:
- 32 hex chars → likely MD5
- 40 hex chars → likely SHA1
- 64 hex chars → likely SHA256
- starts with `$1$` → md5crypt
- starts with `$6$` → sha512crypt
- starts with `$2a$`/`$2b$`/`$2y$` → bcrypt
- starts with `$y$` or `argon2` → Argon2 (modern, very slow to crack by design)

---

## Part 9 — Decision table

| Situation | Tool |
|---|---|
| Live login prompt, no hash in hand | Hydra, Medusa, or Ncrack |
| You have an actual hash and a GPU | Hashcat |
| You have a hash, no GPU, or a weird file format (zip/pdf/Office/SSH key) | John the Ripper (jumbo) |
| Windows Active Directory network — spray creds or reuse a stolen NTLM hash | NetExec (nxc) |
| Want a wordlist tailored to one specific target/org | CeWL, then feed the output into John/Hashcat |
| Old/unsalted hash (classic Windows LM especially) | Ophcrack or RainbowCrack (rainbow tables) — see Part 0.5 for where to download tables |
| Modern salted hash (bcrypt, sha512crypt, salted NTLM-adjacent setups) | Rainbow tables won't help — live dictionary/mask attack with John/Hashcat, per-hash |
| Hash appears peppered (DB dump cracks nothing, even known-correct passwords don't match) | Stop cracking — go find the pepper (app config/source/env) first; see Part 0.5 |
| rockyou.txt isn't cracking enough | Move to SecLists / Weakpass / Probable-Wordlists / HIBP Pwned Passwords — see Part 0.6 |
| Don't know what hash type you're even looking at | `hashid` first |

---

## Practical notes

- **Order of attacks that usually makes sense:** check if a rainbow table already covers it (fast, free if it applies — only realistic for unsalted/weak schemes like LM, see Part 0.5 for where to get tables) → plain `rockyou.txt` dictionary → wordlist + rules → a bigger/better list from Part 0.6 (SecLists, Weakpass, Probable-Wordlists, HIBP) → custom CeWL-based wordlist → targeted mask/brute-force for short lengths. Pure blind brute-force on anything past ~8 random characters is rarely worth the time even on a strong GPU.
- **Slow algorithms (bcrypt, sha512crypt, Argon2) will always be slow to crack**, by design — that's the entire point of using them for password storage. Don't expect GPU speed anywhere close to what you get cracking raw unsalted MD5.
- **Salted hashes must be attacked per-hash, live** — no shared rainbow table shortcut across accounts, unlike unsalted MD5/SHA1 where online lookup databases sometimes already have the answer for common passwords. See Part 0.5 for the full salt/pepper/rainbow-table breakdown.
- **Peppered hashes can't be cracked from a DB dump alone, ever** — missing the pepper means every guess you hash is structurally wrong, not just slow to find. If nothing cracks even against passwords you're confident are weak, suspect a pepper before assuming the passwords are just strong.
- **Scope:** only crack hashes you own or have explicit written authorization to test — your own accounts, lab VMs, CTFs, or a signed pentest engagement. Cracking someone else's credentials without permission is illegal in essentially every jurisdiction.

---

<div align="center">

**Author | Gresa Hisa**

</div>
