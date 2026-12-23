# HASHING — COMPLETE REFERENCE

**Scope:** Every major type of hashing: how the algorithms work inside, their security levels, **collision status for every algorithm**, salted vs unsalted vs peppered password hashing in depth, keyed hashes, key derivation, non-cryptographic and specialised hashes, and where hashing is used in everyday systems.

---

## Contents

**Part I: Foundations**
0. [What a Hash Is](#0-what-a-hash-is)
1. [Security Properties and Security Levels](#1-security-properties-and-security-levels)
2. [How Hash Functions Are Built](#2-how-hash-functions-are-built)

**Part II: Cryptographic Hash Functions**
3. [Collision Status at a Glance](#3-collision-status-at-a-glance)
4. [Collision History Timeline](#4-collision-history-timeline)
5. [Algorithm Details](#5-algorithm-details)
6. [Performance Comparison](#6-performance-comparison)

**Part III: Password Hashing**
7. [Why Passwords Need Special Hashing](#7-why-passwords-need-special-hashing)
8. [Unsalted Hashing](#8-unsalted-hashing)
9. [Salted Hashing](#9-salted-hashing)
10. [Peppered Hashing](#10-peppered-hashing)
11. [Unsalted vs Salted vs Peppered Compared](#11-unsalted-vs-salted-vs-peppered-compared)
12. [Password Hashing Algorithms](#12-password-hashing-algorithms)
13. [Stored Hash Formats Explained](#13-stored-hash-formats-explained)
14. [Upgrading Old Password Hashes](#14-upgrading-old-password-hashes)
15. [Common Password-Hashing Mistakes](#15-common-password-hashing-mistakes)

**Part IV: Other Hashing Types**
16. [Keyed Hashes and MACs](#16-keyed-hashes-and-macs)
17. [Key Derivation Functions](#17-key-derivation-functions)
18. [Non-Cryptographic Hashes](#18-non-cryptographic-hashes)
19. [Specialised Hashing](#19-specialised-hashing)

**Part V: Practice**
20. [Attacks on Hashes](#20-attacks-on-hashes)
21. [Where Hashing Is Used](#21-where-hashing-is-used)
22. [Recognising Hash Formats](#22-recognising-hash-formats)
23. [Verifying Files](#23-verifying-files)
24. [Choosing the Right Hash](#24-choosing-the-right-hash)
25. [Deprecated Algorithms and Replacements](#25-deprecated-algorithms-and-replacements)
26. [Pocket Card](#26-pocket-card)

---

# PART I: FOUNDATIONS

## 0. What a Hash Is

A **hash function** takes input of any size and produces a fixed-size output: the **hash**, **digest** or **fingerprint**.

| Characteristic | Meaning |
|---|---|
| **Deterministic** | Same input, same output, every time |
| **Fixed length** | A 1-byte file and a 10 GB file both give, for example, 256 bits with SHA-256 |
| **Fast to compute** (general hashes) | Designed for speed. Password hashes are deliberately slow. |
| **Avalanche effect** | Changing one bit of input changes about half the output bits |
| **One-way** (cryptographic hashes) | You can't work backwards from the hash to the input |

### Hash vs encryption vs encoding

| | Reversible? | Needs a key? | Purpose | Example |
|---|---|---|---|---|
| **Hash** | No | No (unless keyed) | Integrity, fingerprints, passwords | SHA-256 |
| **Keyed hash / MAC** | No | Yes | Integrity plus authenticity | HMAC-SHA256 |
| **Encryption** | Yes, with the key | Yes | Confidentiality | AES |
| **Encoding** | Yes, by anyone | No | Data format only. **No security.** | Base64, hex |

**Common misunderstanding:** "We encrypt passwords with MD5." MD5 isn't encryption, and it's broken. Passwords should be **hashed** with a password-hashing algorithm, not encrypted (encryption can be reversed by anyone with the key).

---

## 1. Security Properties and Security Levels

### The three properties

| Property | Attacker's task | Generic cost for an n-bit hash | Why it matters |
|---|---|---|---|
| **Preimage resistance** | Given hash H, find any input with hash H | about 2^n | Reversing hashes |
| **Second-preimage resistance** | Given input A, find a different B with the same hash | about 2^n | Swapping a specific file or message |
| **Collision resistance** | Find **any** two inputs A ≠ B with the same hash | about 2^(n/2) (birthday bound) | Two documents or certificates with one hash or signature |

**Collisions always exist mathematically.** There are infinitely many inputs and finitely many outputs. A hash counts as **broken for collisions** when attackers can **find** them faster than 2^(n/2). It's **practically broken** once they've actually done it.

### The birthday bound
In a room of 23 people there's a 50% chance two share a birthday. The same effect means collisions in an n-bit hash appear after roughly 2^(n/2) attempts, not 2^n.

| Output size | Collision security | Preimage security | Assessment |
|---|---|---|---|
| 128 bits (MD5) | 64 bits at best (MD5 is far below that) | 128 bits | Too small for collisions even without flaws |
| 160 bits (SHA-1, RIPEMD-160) | 80 bits at best (SHA-1 practically broken) | 160 bits | Too small for new designs |
| 224 bits | 112 bits | 224 bits | Minimum acceptable |
| **256 bits** | **128 bits** | **256 bits** | **Standard** |
| 384 bits | 192 bits | 384 bits | High |
| 512 bits | 256 bits | 512 bits | Very high |

### Quantum computers
- **Grover's algorithm** roughly halves preimage security (SHA-256: about 128-bit preimage security). Still strong.
- Quantum collision algorithms exist in theory, but in practice offer little over classical attacks.
- **Conclusion:** 256-bit hashes remain secure. Use 384/512 bits for long-term margin.

---

## 2. How Hash Functions Are Built

| Construction | How it works | Used by | Weaknesses |
|---|---|---|---|
| **Merkle–Damgård** | Pads the input, splits it into blocks, and feeds each block through a **compression function** together with the running state. The final state is the hash. | MD4, MD5, SHA-1, SHA-2, RIPEMD | **Length extension**: the output **is** the internal state, so it can be continued |
| **Davies–Meyer** (inside MD) | Compression function built from a block cipher | SHA-1, SHA-2, MD5 | — |
| **Miyaguchi–Preneel** | Another block-cipher-based compression | Whirlpool, Streebog | — |
| **Sponge** | Absorbs input into a large state through a permutation, then squeezes out any amount of output. Part of the state (the **capacity**) is never output. | SHA-3, SHAKE, Keccak | No length extension. Security tied to capacity. |
| **HAIFA** | Improved Merkle–Damgård with a counter and salt input | BLAKE, BLAKE2 | Fixes several MD weaknesses |
| **Tree / Merkle tree hashing** | Hashes chunks in parallel and combines them | BLAKE3, ParallelHash | Fast on many cores |

### Padding
Inputs are padded to a full block, typically with a `1` bit, zeros, and the **message length** (MD-strengthening). That's why the same algorithm never confuses "abc" with "abc" plus zeros.

---

# PART II: CRYPTOGRAPHIC HASH FUNCTIONS

## 3. Collision Status at a Glance

| Algorithm | Output | Year | **Collision status** | Notable event | Use today |
|---|---|---|---|---|---|
| **MD2** | 128 | 1989 | **Broken** (weaknesses, preimage attacks faster than brute force) | — | None |
| **MD4** | 128 | 1990 | **BROKEN: collisions trivial** | Collisions 1995 | None (still inside the Windows NT hash) |
| **MD5** | 128 | 1992 | **BROKEN: practical collisions, including chosen-prefix** | 2004 collisions. 2008 rogue CA certificate. 2012 Flame malware. | Non-security checksums only |
| **SHA-0** | 160 | 1993 | **BROKEN: collisions found** | 2004 | None |
| **SHA-1** | 160 | 1995 | **BROKEN: practical collisions, including chosen-prefix** | 2017 SHAttered. 2020 chosen-prefix with forged PGP keys. | Legacy only. NIST retirement by 31 Dec 2030. |
| **RIPEMD** (original) | 128 | 1992 | **BROKEN: collisions found** | 2004 | None |
| **RIPEMD-128** | 128 | 1996 | **Weak** (128-bit too small; reduced-round attacks) | — | None |
| **RIPEMD-160** | 160 | 1996 | **No collisions found** (reduced-round attacks only) | — | Legacy, acceptable where required |
| **HAVAL-128** | 128 | 1992 | **BROKEN: collisions found** | 2004 | None |
| **Tiger** | 192 | 1995 | **No full collisions** (reduced-round attacks) | — | Legacy |
| **Whirlpool** | 512 | 2000 | **No practical collisions** | — | Rare |
| **SHA-224, SHA-256** | 224, 256 | 2001–04 | **No collisions found** | Reduced-round attacks only | **Standard** |
| **SHA-384, SHA-512** | 384, 512 | 2001 | **No collisions found** | — | **Standard** |
| **SHA-512/224, SHA-512/256** | 224, 256 | 2012 | **No collisions found** | — | Good choice |
| **SHA3-224/256/384/512** | 224–512 | 2015 | **No collisions found** | — | **Standard** |
| **SHAKE128, SHAKE256** | Variable | 2015 | **No collisions found** (security depends on output length) | — | Standard |
| **Keccak-256** (pre-standard) | 256 | 2012 | **No collisions found** | Different padding from SHA3-256 | Specific systems |
| **BLAKE2b, BLAKE2s** | ≤512, ≤256 | 2012 | **No collisions found** | — | Fast, modern |
| **BLAKE3** | 256+ | 2020 | **No collisions found** | — | Very fast, modern |
| **Streebog** (Russia) | 256, 512 | 2012 | **No practical collisions** | — | National standard |
| **SM3** (China) | 256 | 2010 | **No practical collisions** | — | National standard |
| **CRC, Adler, FNV, Murmur, xxHash, CityHash** | 32–128 | various | **Collisions easy BY DESIGN** | Not security hashes | Error detection, tables |
| **Perceptual hashes** | various | various | **Collisions easy BY DESIGN**, engineered collisions shown | 2021 NeuralHash | Similarity only |

### Summary
- **Practical collisions (broken):** MD4, MD5, SHA-0, SHA-1, original RIPEMD, HAVAL-128.
- **Chosen-prefix collisions (most dangerous):** **MD5, SHA-1.**
- **No known collisions:** SHA-2, SHA-3, SHAKE, Keccak, BLAKE2, BLAKE3, RIPEMD-160, Whirlpool, Streebog, SM3.
- **Collisions by design:** all non-cryptographic and perceptual hashes.

---

## 4. Collision History Timeline

| Year | Event | Algorithm |
|---|---|---|
| 1995 | Collisions found | **MD4** |
| 1996 | Collisions in MD5's compression function. Experts start recommending migration. | MD5 |
| 1998 | Theoretical collision attack | SHA-0 |
| **2004** | Collisions announced in one wave of research | **MD5, SHA-0, RIPEMD, HAVAL-128** |
| 2005 | Theoretical attack shows SHA-1 far below its designed 80-bit collision strength | SHA-1 |
| 2005 | Two different X.509 certificates with the same MD5 hash | MD5 |
| **2007** | **Chosen-prefix collisions**: two **chosen** different beginnings can be made to collide | **MD5** |
| **2008** | Researchers create a **rogue certificate authority** certificate trusted by browsers | **MD5** |
| **2012** | **Flame** espionage malware fakes Microsoft code-signing certificates using an MD5 chosen-prefix collision | **MD5** |
| 2015 | "SHAppening": freestart collision on SHA-1's compression function | SHA-1 |
| **2017** | **SHAttered** (Google + CWI Amsterdam): first public SHA-1 collision, two different PDFs, about 2^63 SHA-1 computations | **SHA-1** |
| **2020** | **"SHA-1 is a Shambles"**: practical chosen-prefix collision (reported cost about USD 45,000 in cloud computing), used to forge PGP key signatures | **SHA-1** |
| **2021** | Engineered collisions against Apple's **NeuralHash** perceptual hash, within weeks of the model being extracted | Perceptual |
| **2022** | **NIST** announces SHA-1 retirement, to be completed by **31 December 2030** | SHA-1 |

**Pattern:** "theoretical weakness" became "practical collision" within about 10–12 years for both MD5 and SHA-1. Migrate early.

---

## 5. Algorithm Details

### MD5
| Property | Value |
|---|---|
| Output | 128 bits (32 hex characters) |
| Block size | 512 bits |
| Construction | Merkle–Damgård |
| Steps | 64 (4 rounds of 16) |
| **Collisions** | **Practical, including chosen-prefix, in seconds on ordinary hardware** |
| Preimage | No practical attack, but irrelevant: **don't use for security** |
| Length extension | Vulnerable |
| Acceptable use | Detecting **accidental** corruption where no attacker is involved |

### SHA-1
| Property | Value |
|---|---|
| Output | 160 bits (40 hex) |
| Block size | 512 bits |
| Construction | Merkle–Damgård |
| Steps | 80 |
| **Collisions** | **Practical (2017), chosen-prefix (2020)** |
| Length extension | Vulnerable |
| Status | Deprecated. NIST retirement by end of 2030. Removed from TLS certificates and code signing by major platforms. |
| Note | HMAC-SHA1 (e.g., in some one-time-password systems) isn't directly broken by collisions, but new designs should use SHA-256+ |

### SHA-2 family (FIPS 180-4)
| Variant | Output | Block | Rounds | Length extension | **Collisions** |
|---|---|---|---|---|---|
| SHA-224 | 224 | 512 | 64 | Resistant (truncated) | **None found** |
| **SHA-256** | 256 | 512 | 64 | **Vulnerable** | **None found** |
| SHA-384 | 384 | 1024 | 80 | Resistant (truncated) | **None found** |
| **SHA-512** | 512 | 1024 | 80 | **Vulnerable** | **None found** |
| SHA-512/224 | 224 | 1024 | 80 | Resistant | **None found** |
| SHA-512/256 | 256 | 1024 | 80 | Resistant | **None found** |

- SHA-512-based variants are often **faster on 64-bit CPUs** than SHA-256, unless the CPU has SHA-256 hardware instructions.
- Best published attacks reach only reduced numbers of rounds.

### SHA-3 family (FIPS 202)
| Variant | Output | Rate (bits) | Capacity (bits) | **Collisions** |
|---|---|---|---|---|
| SHA3-224 | 224 | 1152 | 448 | **None found** |
| SHA3-256 | 256 | 1088 | 512 | **None found** |
| SHA3-384 | 384 | 832 | 768 | **None found** |
| SHA3-512 | 512 | 576 | 1024 | **None found** |
| SHAKE128 | Any | 1344 | 256 | **None found** (up to 128-bit security) |
| SHAKE256 | Any | 1088 | 512 | **None found** (up to 256-bit security) |

- **Sponge construction** using the Keccak-f[1600] permutation, 24 rounds.
- **No length extension.**
- A completely different design from SHA-2, so a breakthrough against one is unlikely to hit the other.
- **Keccak-256 ≠ SHA3-256:** the original Keccak submission uses different padding. Same input, different output.
- Related NIST functions: **cSHAKE**, **KMAC** (MAC), **TupleHash**, **ParallelHash** (SP 800-185).

### BLAKE family
| Algorithm | Output | Rounds | Notes | **Collisions** |
|---|---|---|---|---|
| BLAKE (SHA-3 finalist) | 224–512 | 14/16 | Predecessor | **None found** |
| **BLAKE2b** | 1–64 bytes | 12 | Optimised for 64-bit. Built-in key, salt and personalisation parameters. | **None found** |
| **BLAKE2s** | 1–32 bytes | 10 | For 32-bit and small devices | **None found** |
| BLAKE2bp / BLAKE2sp | — | — | Parallel versions | **None found** |
| **BLAKE3** | 32 bytes default, extendable | 7 | Merkle-tree hashing of 1 KiB chunks, highly parallel. Modes: hash, keyed hash, derive key. | **None found** |

- Based on the ChaCha cipher's core. **No length extension.**

### RIPEMD family
| Algorithm | Output | **Collisions** | Status |
|---|---|---|---|
| RIPEMD (original) | 128 | **Broken (2004)** | Obsolete |
| RIPEMD-128 | 128 | Weak | Obsolete |
| **RIPEMD-160** | 160 | **None found** | Legacy. Two parallel computation lines of 80 steps each. |
| RIPEMD-256 / -320 | 256 / 320 | — | Same security level as -128/-160 (not stronger), rarely used |

### Other algorithms
| Algorithm | Output | Design | **Collisions** | Notes |
|---|---|---|---|---|
| **Whirlpool** | 512 | AES-like, Miyaguchi–Preneel, 10 rounds | **No practical** | ISO standard, rarely used |
| **Streebog** | 256/512 | Russian GOST R 34.11-2012 | **No practical** | Required in Russian government use |
| **SM3** | 256 | Chinese standard, SHA-2-like | **No practical** | Required in Chinese commercial cryptography |
| **Tiger** | 192 | 64-bit optimised, 1995 | **No full** | Legacy (old file-sharing tree hashes) |
| **Skein** | 256–1024 | SHA-3 finalist, Threefish-based | **None found** | Niche (some file systems) |
| **Grøstl, JH** | 224–512 | SHA-3 finalists | **None found** | Rare |
| **HAVAL** | 128–256 | 1992 | **HAVAL-128 broken** | Obsolete |

---

## 6. Performance Comparison

Relative speeds on a modern 64-bit desktop CPU. Exact figures vary with hardware and implementation.

| Algorithm | Relative speed | Notes |
|---|---|---|
| **BLAKE3** | Fastest | Uses many cores and vector instructions |
| xxHash / XXH3 (non-crypto) | Extremely fast | **Not secure** |
| BLAKE2b | Very fast | Faster than MD5 in many software implementations |
| MD5 / SHA-1 | Fast | **Broken**, speed is no reason to use them |
| SHA-512 | Fast on 64-bit | — |
| SHA-256 | Medium in software; **very fast with SHA hardware instructions** (common in modern x86 and ARM) | — |
| SHA3-256 | Medium in software; faster with hardware support | — |
| **Password hashes** (Argon2id, bcrypt, scrypt) | **Deliberately slow** (tens to hundreds of milliseconds) | Slowness is the point |

---

# PART III: PASSWORD HASHING

## 7. Why Passwords Need Special Hashing

Passwords are **low-entropy**: people choose short, predictable passwords. An attacker who steals a database of hashes doesn't reverse the hash. They **guess**: hash each candidate password and compare.

| Hash used | Approximate guesses per second on a modern GPU (order of magnitude) |
|---|---|
| MD5, NT hash | Tens of billions |
| SHA-1, SHA-256 | Billions |
| bcrypt (cost 10–12) | Thousands to tens of thousands |
| Argon2id / scrypt (recommended settings) | Very low, and memory limits parallelism |

**Goal of password hashing:** make each guess as expensive as possible, so even a stolen database yields only the weakest passwords.

Three mechanisms make this work:
1. **Salt:** every password hashed uniquely (Section 9)
2. **Work factor and memory hardness:** every guess is slow and expensive (Section 12)
3. **Pepper:** a secret the attacker may not have (Section 10)

---

## 8. Unsalted Hashing

### What it is
The password alone is hashed:

```text
stored = HASH(password)
```

Example: storing `SHA-256("Summer2024!")` directly in the database.

### Why it fails

| Problem | Explanation |
|---|---|
| **Identical passwords, identical hashes** | Everyone with "Password123" has the same hash. One cracked hash reveals all of them, and the duplicates show which passwords are popular. |
| **Precomputed tables (rainbow tables)** | Attackers precompute hashes of billions of common passwords once and look up stolen hashes instantly. No guessing needed. |
| **Cross-site matching** | The same password gives the same hash on every site using the same scheme, so leaks can be matched across breaches |
| **Hash lookup sites** | Public databases return the password for many unsalted MD5, SHA-1 and NT hashes in seconds |
| **Fast algorithms** | Usually combined with fast hashes, so guessing is cheap too |

### Rainbow tables, briefly
A **rainbow table** is a compressed precomputed table linking hashes back to passwords. It trades storage for time: computed once, used against every unsalted database with the same algorithm. **Salts make rainbow tables useless**, because a table would have to be built for every possible salt.

### Where unsalted hashes still exist
- Old web applications (MD5 or SHA-1 of passwords)
- **Windows NT hash** (MD4 of the password, no salt), which is why Windows has its own hardening measures
- **LM hash** (very old Windows): uppercased, split into two 7-character halves, unsalted. Extremely weak.
- Some embedded devices and legacy systems

**Verdict: never acceptable for passwords.**

---

## 9. Salted Hashing

### What it is
A **salt** is a random value generated **for each password**, combined with the password before hashing, and **stored next to the hash**:

```text
salt   = random 16 bytes (unique per password)
stored = salt + PASSWORD_HASH(salt, password)
```

At login, the system reads the stored salt, hashes the entered password with it, and compares.

### What salt achieves

| Without salt | With unique salt |
|---|---|
| Same password = same hash | Same password = **different** hashes |
| Rainbow tables work | **Rainbow tables useless** |
| Crack one hash, find all identical ones | **Each hash must be attacked separately** |
| Attacker hashes each guess once for the whole database | Attacker hashes each guess **once per user** |
| Popular passwords visible from duplicates | **No visible duplicates** |

### What salt does NOT do
- **Salt isn't secret.** It's stored in plain view. Its job is uniqueness, not secrecy.
- **Salt doesn't slow down guessing a single hash.** An attacker targeting one account can still try passwords at full speed. That's why salt must be combined with a **slow** password hash.
- **Salt doesn't protect weak passwords.** "123456" with a salt is still guessed in the first attempts.

### Salt requirements

| Requirement | Detail |
|---|---|
| **Unique per password** | Every user, and every password change, gets a new salt |
| **Random** | From a cryptographically secure random generator (the operating system's CSPRNG) |
| **Length** | At least 16 bytes (128 bits) is common practice. NIST SP 800-63B requires at least 32 bits; NIST SP 800-132 (PBKDF2) recommends at least 128 bits. |
| **Stored with the hash** | Usually inside the same encoded string (Section 13) |
| **Generated by the library** | Modern libraries (Argon2, bcrypt) generate and store salts automatically |

### Salt mistakes

| Mistake | Why it's bad |
|---|---|
| **One global salt for all users** | Identical passwords produce identical hashes again. One custom table breaks everyone. |
| **Username or email as salt** | Predictable. Attackers can precompute for known usernames (e.g., "admin"), and the same user on different sites gets the same salt. |
| **Short salts** (a few bits or characters) | Few possible values, so precomputation becomes feasible |
| **Non-random salts** (timestamps, counters) | Predictable |
| **Reusing the salt after a password change** | Old and new hashes become comparable |
| **Salt + fast hash** (e.g., `SHA-256(salt + password)`) | Better than nothing, but GPUs still try billions of guesses per second per hash. **Not acceptable.** |

### Salt outside passwords
Salts are also used in key derivation (Section 17), disk encryption (deriving keys from passphrases), and protocols that hash identifiers (for example, DNSSEC NSEC3 uses salted hashes of names).

---

## 10. Peppered Hashing

### What it is
A **pepper** is a **secret** value, the same for all passwords (or per group), that is **not stored in the database**. It's kept in a separate secure place: a hardware security module (HSM), a key management service, or protected application configuration.

```text
stored = PASSWORD_HASH(salt, password, using secret pepper)
         (pepper itself is NOT in the database)
```

### What pepper achieves
- If an attacker steals **only the database** (common in SQL injection, leaked backups and misconfigured storage), they **can't test guesses at all**, because each guess needs the unknown pepper.
- It adds a layer that holds even if the password-hashing settings are weak.

NIST SP 800-63B recommends an additional keyed hashing (or encryption) step with a secret key stored separately from the hashes, ideally in a hardware security module. That's the same idea as a pepper.

### What pepper does NOT do
- **No protection if the attacker also gets the pepper** (full server compromise, application memory, configuration files). Then it's back to salted hashing.
- **Not a replacement for salt.** Pepper is the same for everyone, so without salt, identical passwords still give identical outputs.
- **Not a replacement for a slow hash.** Always combine salt + slow hash + (optional) pepper.

### How pepper is applied

| Method | How it works | Notes |
|---|---|---|
| **Keyed pre-hash (HMAC)** | `HMAC(pepper, password)` is computed first, then fed to Argon2id/bcrypt with a salt | Common. With bcrypt, **encode the HMAC output** (e.g., Base64) to avoid issues with null bytes or the 72-byte limit. |
| **Encrypt the stored hash** | Hash normally (salt + Argon2id), then **encrypt the result** with a key held in an HSM or KMS | **Easier to rotate**: decrypt and re-encrypt with a new key without the users' passwords |
| **Library secret parameter** | Some algorithms accept a secret key input (Argon2 has a "secret" parameter) | Check library support |

### Pepper management

| Topic | Practice |
|---|---|
| **Storage** | HSM or key management service, or at minimum protected configuration **separate from the database and its backups** |
| **Access** | Only the authentication service can use it |
| **Versioning** | Store a **pepper ID** with each hash so you know which pepper was used |
| **Rotation** | With a pre-hash pepper, hashes can only be moved to a new pepper when the user next logs in. With encrypted hashes, re-encrypt in bulk. |
| **Loss** | **Losing the pepper locks out every user.** Back it up securely. |
| **Never** | In source code repositories, in the same database, in logs |

---

## 11. Unsalted vs Salted vs Peppered Compared

| Scenario | Unsalted fast hash | Salted fast hash | Salted **slow** hash (Argon2id) | Salted slow hash **+ pepper** |
|---|---|---|---|---|
| Identical passwords look identical | **Yes** | No | No | No |
| Rainbow tables work | **Yes** | No | No | No |
| Database stolen, attacker guesses one account | **Instant** for common passwords | Billions of guesses/second | **Very slow** | **Impossible without the pepper** |
| Database stolen, attacker guesses all accounts | Every guess tested against all accounts at once | Each account separately, but fast | Each separately and slow | **Impossible without the pepper** |
| Database **and** server/pepper stolen | Instant | Fast | Slow | Slow (same as without pepper) |
| Weak password ("123456") | Cracked | Cracked | Cracked quickly (it's guessed first) | Safe only while the pepper stays secret |
| **Acceptable today?** | **Never** | **No** | **Yes (minimum)** | **Yes (best)** |

**The full recipe:**

```text
1. Unique random salt per password       (defeats precomputation, hides duplicates)
2. Slow, memory-hard algorithm           (makes every guess expensive)
3. Pepper / encryption with separate key (database-only leaks become useless)
4. Strong password policy + breach check (weak passwords fall regardless)
```

---

## 12. Password Hashing Algorithms

| Algorithm | Year | Type | Status | Recommended minimum settings (OWASP) | Salt handling |
|---|---|---|---|---|---|
| **Argon2id** | 2015 (RFC 9106, 2021) | Memory-hard, side-channel resistant hybrid | **First choice** | 19 MiB memory, 2 iterations, parallelism 1 (or more memory with fewer iterations) | Built in, 16-byte salt typical |
| Argon2i | 2015 | Memory-hard, data-independent | OK, prefer Argon2id | — | Built in |
| Argon2d | 2015 | Memory-hard, data-dependent | **Not for passwords** (side-channel risk) | — | Built in |
| **scrypt** | 2009 | Memory-hard | Good | N = 2^17, r = 8, p = 1 | Supplied salt |
| **yescrypt** | 2014+ | Memory-hard (scrypt-based) | Good. Default for system passwords in many modern Linux distributions. | Distribution defaults | Built in |
| **bcrypt** | 1999 | CPU-hard (Blowfish-based) | Acceptable, mainly legacy | Cost ≥ 10. **72-byte input limit.** | Built in, 128-bit salt |
| **PBKDF2** | 2000 | Iterated HMAC | Use when FIPS compliance is required | HMAC-SHA256: 600,000 iterations. HMAC-SHA512: 210,000. HMAC-SHA1: 1,300,000. | Supplied salt (≥128 bits) |
| sha512crypt / sha256crypt | 2007 | Iterated SHA-2 | Legacy acceptable | rounds ≥ 5,000 (default). Much higher is better. | Built in |
| md5crypt | 1994 | Iterated MD5 | **Replace** | — | Built in |
| Plain/salted MD5, SHA-1, SHA-256 | — | Fast hash | **Never** | — | — |
| NT hash | — | MD4, unsalted | **Weak** (Windows legacy) | — | None |
| LM hash | — | DES-based, unsalted | **Disable** | — | None |

### Tuning
- **Target time:** as slow as your servers can afford at peak login load (often 100–500 ms per hash on the server, or lower for high-volume systems).
- **Memory (Argon2id, scrypt):** more memory makes GPU and ASIC attacks much more expensive.
- **Review yearly** and raise settings as hardware improves.
- **Rate-limit logins** so attackers can't use your server to guess online.

### bcrypt-specific issues
- **72-byte limit:** input after 72 bytes is ignored. Long passphrases or combined inputs silently lose data. (In 2024, an identity provider's cache key built with bcrypt over user ID + username + password ignored the password when usernames were long.)
- **Null bytes:** some implementations stop at a null byte. Pre-hashing must use an encoded (e.g., Base64) output.
- **Versions:** `$2a$`, `$2b$`, `$2y$` reflect historical bug fixes. Modern libraries use `$2b$`.

---

## 13. Stored Hash Formats Explained

Modern password hashes are stored as **one self-describing string** containing the algorithm, settings, salt and hash. Everything needed to verify is in one field, and settings can differ per user, which makes upgrades possible.

### Argon2id
```text
$argon2id$v=19$m=19456,t=2,p=1$<salt in Base64>$<hash in Base64>
 |         |    |       |   |    |                 |
 |         |    |       |   |    salt              derived hash
 |         |    |       |   parallelism
 |         |    |       iterations (time cost)
 |         |    memory in KiB (19456 KiB = 19 MiB)
 |         version (19 = 0x13)
 algorithm
```

### bcrypt
```text
$2b$12$<22 characters salt><31 characters hash>     (60 characters total)
 |   |
 |   cost factor (2^12 iterations)
 version
```

### Unix crypt formats (`/etc/shadow`)
```text
$id$[rounds=N$]salt$hash
```

| ID | Algorithm |
|---|---|
| `$1$` | md5crypt (replace) |
| `$5$` | sha256crypt |
| `$6$` | sha512crypt (e.g., `$6$rounds=5000$...`) |
| `$2b$` | bcrypt |
| `$y$` | yescrypt |
| `$7$` | scrypt (some systems) |

### scrypt and PBKDF2
Formats differ between libraries and frameworks, for example `$scrypt$ln=17,r=8,p=1$salt$hash`, or framework formats such as `pbkdf2_sha256$600000$salt$hash`.

---

## 14. Upgrading Old Password Hashes

| Strategy | How it works | Pros | Cons |
|---|---|---|---|
| **Rehash on login** | When a user logs in successfully, hash the plain password they just entered with the new algorithm and replace the old hash | Clean result | Inactive users keep old weak hashes |
| **Wrap legacy hashes ("onion")** | Immediately compute `Argon2id(salt, old_hash)` for **every** stored hash. On login, compute the old hash first, then Argon2id. | All users protected **at once** | Slightly more complex. Combine with rehash on login to remove the layer over time. |
| **Forced reset** | Invalidate old hashes, users must set new passwords | Simple | Bad user experience. Only for severely compromised systems. |
| **Parameter upgrade** | Same algorithm, higher cost. Detect old parameters in the stored string and rehash on login. | Easy with self-describing formats | Same as rehash on login |

**Best practice:** wrap legacy hashes immediately, rehash on login, and expire accounts inactive for long periods.

---

## 15. Common Password-Hashing Mistakes

| Mistake | Consequence | Correct approach |
|---|---|---|
| Fast hash (MD5/SHA-1/SHA-256) for passwords | Billions of guesses per second | Argon2id / scrypt / bcrypt |
| No salt | Rainbow tables, duplicates visible | Unique random salt per password |
| Global or predictable salt | Precomputation possible | Random salt from a CSPRNG |
| Encrypting passwords instead of hashing | Key theft reveals every password | Hash (optionally encrypt the **hash** with a pepper key) |
| Home-made schemes (`sha256(md5(pw))`, many rounds of fast hashes) | Usually still fast, often subtly broken | Standard libraries |
| Comparing hashes with normal string comparison | Timing leaks | Constant-time comparison (library verify functions) |
| Hashing only on the client (browser) | The hash **becomes** the password: a stolen hash can log in directly | Hash on the server. Client-side hashing only as an extra layer. |
| Logging passwords (debug logs, error messages) | Plain text exposure | Never log credentials |
| Pepper stored next to the database | No benefit | Separate secure storage |
| Losing the pepper | Everyone locked out | Secure backup of the pepper |
| bcrypt with long or combined inputs | Silent truncation at 72 bytes | Argon2id, or carefully encoded pre-hash |
| Never updating parameters | Hashes get weaker every year | Yearly review, rehash on login |
| No breached-password check | Users choose leaked passwords | Check new passwords against breach lists (e.g., the Have I Been Pwned range API, which only sends the first 5 characters of the password's SHA-1 hash) |
| No login rate limiting | Online guessing | Rate limits, lockouts, MFA |

---

# PART IV: OTHER HASHING TYPES

## 16. Keyed Hashes and MACs

A **MAC** (message authentication code) proves a message came from someone holding the key and wasn't altered.

| Construction | How it works | Status |
|---|---|---|
| **HMAC** (RFC 2104) | Hash twice with the key mixed in (inner and outer padding): HMAC-SHA256, HMAC-SHA512 and others. **Immune to length extension.** | **Standard** |
| **KMAC128 / KMAC256** | MAC built on Keccak (SHA-3) | Standard |
| **BLAKE2 / BLAKE3 keyed mode** | Key is a built-in parameter | Good |
| **Poly1305** | One-time authenticator (not a hash), paired with ChaCha20 | Standard |
| **GMAC / CMAC** | MACs built on block ciphers | Standard |
| **SipHash** | Fast keyed hash for **hash tables**, preventing hash-flooding denial of service | Standard for that purpose |
| **`HASH(key + message)`** | Vulnerable to length extension with MD5, SHA-1, SHA-256, SHA-512 | **Never** |
| **`HASH(message + key)`** | Weakened by collisions in the hash | **Never** |

**HMAC with older hashes:** HMAC-MD5 and HMAC-SHA1 aren't directly broken by hash collisions, because HMAC relies on different properties. Still, use HMAC-SHA256 or better for anything new.

**Everyday examples:** API request signing, session cookies, JSON Web Tokens with `HS256` (HMAC-SHA256), one-time password codes (HOTP/TOTP use HMAC), webhook signatures.

---

## 17. Key Derivation Functions

| Function | Input type | Salt | Purpose |
|---|---|---|---|
| **HKDF** (RFC 5869) | High-entropy secret (e.g., key-exchange result) | Optional | **Extract** randomness, then **expand** into several keys. Used in modern TLS. Not for passwords. |
| **PBKDF2** | Password | Required | Password-based keys and password storage (FIPS) |
| **scrypt** | Password | Required | Memory-hard password-based keys |
| **Argon2id** | Password | Required | Modern disk encryption, password managers, storage |
| **BLAKE3 derive-key** | Key material + context string | Context | Fast derivation of subkeys |
| **SP 800-108 KDFs** | Key | — | NIST counter/feedback-mode KDFs |

**Rule:** password-based keys need **slow, salted, memory-hard** KDFs. High-entropy secrets need **HKDF**. Never derive keys from passwords with a single fast hash.

---

## 18. Non-Cryptographic Hashes

Built for **speed and good distribution**. **Collisions are easy by design**: an attacker can create matching inputs on purpose.

| Hash | Output | Typical use | Collision note |
|---|---|---|---|
| **CRC32 / CRC32C / CRC64** | 32/64 | Error detection (ZIP, PNG, Ethernet, storage) | Trivially forgeable |
| **Adler-32** | 32 | zlib | Weak even for error detection on short data |
| **Fletcher** | 16/32/64 | Checksums (some file systems) | Error detection only |
| **FNV-1a** | 32/64 | Simple hash tables | Easy collisions |
| **MurmurHash3** | 32/128 | Hash tables, partitioning | Easy collisions, hash-flooding attacks known |
| **CityHash / FarmHash** | 64/128 | Large-scale hash tables | Not secure |
| **xxHash / XXH3** | 32/64/128 | Very fast checksums, databases, compression | Not secure |
| **SipHash** (keyed) | 64/128 | Hash tables exposed to untrusted input | **Resistant** to flooding when the key is secret |

**Never use non-cryptographic hashes** for integrity against attackers, signatures, passwords, or deduplicating untrusted data.

---

## 19. Specialised Hashing

| Type | What it does | Examples | **Collisions** |
|---|---|---|---|
| **Perceptual hashes** | Visually similar images give similar hashes | aHash, dHash, pHash, PDQ, PhotoDNA, NeuralHash | **By design**, and engineered collisions are possible (NeuralHash 2021). Similarity only. |
| **Fuzzy hashes** | Similar files give comparable hashes | ssdeep (CTPH), TLSH, sdhash | Similarity scoring (malware families, document versions) |
| **Locality-sensitive hashing** | Similar items fall into the same buckets | SimHash, MinHash | Near-duplicate detection |
| **Rolling hashes** | Update the hash as a window slides over data | Rabin–Karp, Rabin fingerprints, Buzhash, Gear | Text search, content-defined chunking, sync tools |
| **Consistent hashing** | Assign keys to servers with minimal reshuffling | Hash rings, rendezvous hashing | Distributed systems |
| **Bloom / cuckoo filters** | "Probably present / definitely absent" set checks | Multiple hashes over bit arrays | False positives by design |
| **Merkle trees** | Hash of hashes. One root verifies a whole dataset and individual parts. | Git, certificate transparency logs, file systems, backup tools | Security inherits from the hash |
| **Hash chains** | Each entry includes the previous entry's hash | Tamper-evident audit logs, one-time password schemes (S/KEY) | Tamper evidence |
| **Content addressing** | Data named by its own hash | Git objects, backup deduplication, package caches | Depends on hash strength (Git moving from SHA-1 to SHA-256) |
| **Hash-based signatures** | Signatures built only from hash functions, quantum-resistant | **SLH-DSA** (SPHINCS+, FIPS 205, 2024), **XMSS**, **LMS** (NIST SP 800-208) | Security rests on the hash's preimage resistance |
| **Commitments** | Commit to a value now, reveal later | `hash(salt + value)` in protocols | Needs a random salt to hide guessable values |

---

# PART V: PRACTICE

## 20. Attacks on Hashes

| Attack | Description | **Affected (practical)** | Defence |
|---|---|---|---|
| **Collision** | Find any two inputs with the same hash | **MD4, MD5, SHA-0, SHA-1, RIPEMD, HAVAL-128** | SHA-2, SHA-3, BLAKE2/3 |
| **Chosen-prefix collision** | Two **chosen** different documents made to collide by appending crafted data | **MD5, SHA-1** | Same |
| **Preimage** | Reverse a hash | No practical attack on MD5, SHA-1 or newer (MD4 and MD2 weakened) | Modern hashes |
| **Second preimage** | Match a specific given input | No practical attack on SHA-1 or newer | Modern hashes |
| **Length extension** | Extend `HASH(secret + msg)` without knowing the secret | MD5, SHA-1, SHA-256, SHA-512 | HMAC, SHA-3, BLAKE, SHA-512/256, SHA-384 |
| **Birthday attack** | Generic collision search at 2^(n/2) | All hashes with small outputs | ≥ 256-bit outputs |
| **Rainbow tables** | Precomputed hash-to-password lookups | **Unsalted** password hashes | Unique salts |
| **Dictionary / brute-force guessing** | Hash candidate passwords and compare | Fast hashes, weak passwords | Slow memory-hard hashes, strong passwords, pepper |
| **Credential stuffing** | Reuse cracked passwords on other sites | Users who reuse passwords | Unique passwords, MFA, breach checks |
| **Pass-the-hash** | Use a stolen hash directly to authenticate (where the protocol accepts hashes) | Windows NTLM, client-side-hashing designs | Protocol hardening (disable NTLM where possible, Credential Guard), server-side hashing |
| **Timing attack** | Byte-by-byte comparison leaks how much matched | Naive comparisons | Constant-time compare |
| **Hash flooding** | Engineered collisions slow hash tables to a crawl | Unkeyed table hashes | SipHash or randomised seeds |
| **Truncation / encoding bugs** | Silent cut-offs (bcrypt 72 bytes, null bytes), ambiguous concatenation (`"ab"+"c"` = `"a"+"bc"`) | Implementations | Length-prefixed or encoded inputs. Know algorithm limits. |
| **Side channels** | Timing, cache or power analysis during hashing | Data-dependent algorithms (e.g., Argon2d) | Argon2id, constant-time implementations |

---

## 21. Where Hashing Is Used

| System | Hashing used for |
|---|---|
| **TLS / HTTPS** | Certificate signatures (SHA-256/384), handshake integrity, HKDF key derivation in TLS 1.3 |
| **SSH** | Host key fingerprints (SHA-256), HMAC-SHA2 integrity, key exchange hashing |
| **Code signing and updates** | Hashes of binaries signed by vendors |
| **Package managers** | Checksums of packages (SHA-256/512), lockfile integrity |
| **Web Subresource Integrity** | `integrity="sha384-..."` on scripts so browsers reject altered files |
| **Git** | Object IDs (SHA-1 with collision detection, SHA-256 supported) |
| **File systems** | Data integrity: ZFS (fletcher4, SHA-256, SHA-512, BLAKE3 and others), Btrfs (CRC32C, xxHash, SHA-256, BLAKE2b) |
| **Backups and deduplication** | Content IDs (e.g., SHA-256 or keyed BLAKE2 in modern backup tools) |
| **Digital forensics** | Evidence integrity, known-file hash sets (e.g., NIST NSRL), malware hash lookups |
| **Password storage** | Argon2id, bcrypt, scrypt, PBKDF2, yescrypt |
| **Authentication codes** | TOTP/HOTP (HMAC), API signatures, JWT HS256 |
| **Breach checking** | Have I Been Pwned's k-anonymity API (SHA-1 prefixes, safe because only 5 characters are sent and it's a lookup, not a security hash) |
| **DNSSEC** | NSEC3 (salted, iterated hashes of domain names) |
| **Databases and caches** | Indexes, partitioning, consistent hashing (non-cryptographic) |
| **Content moderation / image matching** | Perceptual hashes |
| **Post-quantum signatures** | SLH-DSA, XMSS, LMS |

---

## 22. Recognising Hash Formats

For auditing your own systems and checking files. **Length alone doesn't prove the algorithm.**

| Format | Bits | Possible algorithms |
|---|---|---|
| 8 hex characters | 32 | CRC32, Adler-32, FNV-32 |
| 16 hex characters | 64 | xxHash64, SipHash, CRC64 |
| 32 hex characters | 128 | **MD5**, **NT hash**, MD4, MurmurHash3-128 |
| 40 hex characters | 160 | **SHA-1**, RIPEMD-160 |
| 56 hex characters | 224 | SHA-224, SHA3-224, SHA-512/224 |
| 64 hex characters | 256 | **SHA-256**, SHA3-256, Keccak-256, BLAKE2s, BLAKE3, SHA-512/256 |
| 96 hex characters | 384 | SHA-384, SHA3-384 |
| 128 hex characters | 512 | **SHA-512**, SHA3-512, BLAKE2b, Whirlpool |
| `$1$` | — | md5crypt |
| `$2a$` / `$2b$` / `$2y$` (60 chars) | — | bcrypt |
| `$5$` / `$6$` | — | sha256crypt / sha512crypt |
| `$y$` | — | yescrypt |
| `$7$` / `$scrypt$` | — | scrypt |
| `$argon2id$` / `$argon2i$` / `$argon2d$` | — | Argon2 |
| `pbkdf2_sha256$` / `$pbkdf2-sha256$` | — | PBKDF2 (framework formats) |
| `sha256-` / `sha384-` + Base64 | — | Subresource Integrity |

---

## 23. Verifying Files

### Commands

| System | SHA-256 | Others |
|---|---|---|
| **Linux** | `sha256sum file` | `sha512sum`, `b2sum` (BLAKE2b), `b3sum` (BLAKE3), `sha3sum` (where installed) |
| **macOS** | `shasum -a 256 file` | `shasum -a 512 file` |
| **Windows PowerShell** | `Get-FileHash file -Algorithm SHA256` | `-Algorithm SHA512`, `SHA384` |
| **Windows CMD** | `certutil -hashfile file SHA256` | `SHA512` |
| **Check a list** (Linux/macOS) | `sha256sum --check SHA256SUMS` | `shasum -a 256 --check SHA256SUMS` |

### Rules
1. **Compare the entire hash**, not only the first and last characters.
2. **A hash published next to the download proves only that the download wasn't corrupted.** If the website is compromised, the attacker replaces both. For tampering protection, verify a **signature** over the hash list (GPG, minisign, signify, Sigstore, or the vendor's method).
3. Check the signing key's **fingerprint** against an independent second source.
4. Prefer **SHA-256 or stronger**. MD5 and SHA-1 checksums only detect accidental errors.
5. For evidence: hash at capture, hash again at every transfer, and record both.

---

## 24. Choosing the Right Hash

| Use case | Choose | Avoid |
|---|---|---|
| File integrity against attackers | SHA-256 / SHA-512 / SHA-3 / BLAKE3 **plus signatures** | MD5, SHA-1, CRC |
| Accidental corruption only | CRC32C, xxHash (or SHA-256) | — |
| Digital signatures, certificates | SHA-256 / SHA-384 / SHA-512 | MD5, SHA-1 |
| **Password storage** | **Argon2id** + salt + optional pepper. scrypt / yescrypt. bcrypt (72-byte limit). PBKDF2 for FIPS. | Any fast hash, unsalted anything, encryption |
| Message authentication | HMAC-SHA256 / HMAC-SHA512, KMAC, BLAKE2/3 keyed | `HASH(key + message)` |
| Keys from secrets | HKDF | Plain hashes |
| Keys from passwords | Argon2id, scrypt, PBKDF2 (high iterations) | One-round hashes |
| Hash tables with untrusted input | SipHash | Unkeyed fast hashes |
| Similar images | Perceptual hashes | Never for security |
| Similar files / malware families | ssdeep, TLSH | — |
| Dedup of trusted data | xxHash, BLAKE3 | — |
| Dedup of untrusted data | SHA-256, BLAKE3 | MD5, SHA-1, non-crypto |
| Content IDs | SHA-256, BLAKE3 | MD5, SHA-1 |
| Long-term (decades) integrity | SHA-384 / SHA-512 / SHA3-512 | 160-bit and smaller |
| Post-quantum signatures | SLH-DSA, XMSS, LMS | — |

---

## 25. Deprecated Algorithms and Replacements

| Deprecated | Reason | Replace with |
|---|---|---|
| **MD2, MD4** | Broken (MD4 collisions trivial) | SHA-256 / BLAKE3 |
| **MD5** | **Practical chosen-prefix collisions** | SHA-256 / BLAKE3 |
| **SHA-0** | **Collisions** | SHA-256 |
| **SHA-1** | **Practical chosen-prefix collisions**. NIST retirement by end of 2030. | SHA-256 / SHA-3 |
| **RIPEMD (original), RIPEMD-128, HAVAL-128** | **Collisions** / too small | SHA-256 |
| **Unsalted password hashes** | Rainbow tables, duplicates | Argon2id + salt |
| **Salted fast hashes for passwords** | GPU guessing | Argon2id |
| **LM hash** | Trivially weak | Disable |
| **NT hash dependence** (NTLM) | Unsalted MD4, pass-the-hash | Kerberos, disable NTLM where possible, Credential Guard |
| **md5crypt** | Too fast | yescrypt / Argon2id |
| **Argon2d for passwords** | Side channels | Argon2id |
| **`HASH(key + message)`** | Length extension | HMAC |
| **Non-crypto hashes for security** | Collisions by design | SHA-256 / HMAC |

---

## 26. Pocket Card

```text
HASHING - POCKET CARD

COLLISIONS PRACTICAL (BROKEN): MD4, MD5, SHA-0, SHA-1, RIPEMD (orig), HAVAL-128
CHOSEN-PREFIX (worst):         MD5, SHA-1
NO KNOWN COLLISIONS:           SHA-2, SHA-3/SHAKE, Keccak, BLAKE2, BLAKE3, RIPEMD-160
COLLISIONS BY DESIGN:          CRC, Adler, FNV, Murmur, xxHash, perceptual hashes

SECURITY LEVEL: collisions ~2^(n/2), preimage ~2^n. Use >= 256-bit outputs.
LENGTH EXTENSION: MD5, SHA-1, SHA-256, SHA-512 vulnerable -> use HMAC.

PASSWORDS:
  UNSALTED  = never (rainbow tables, duplicates visible)
  SALTED    = unique, random, >=16 bytes, stored with hash, NOT secret
  PEPPERED  = secret, stored SEPARATELY (HSM/KMS), protects DB-only leaks
  ALGORITHM = Argon2id (19 MiB, t=2, p=1) > scrypt/yescrypt > bcrypt (72-byte limit) > PBKDF2 (600k)
  RECIPE    = salt + slow hash + pepper + breach check + rate limits
  UPGRADE   = wrap old hashes now, rehash on login

FILES: SHA-256+ AND a verified signature. Compare the whole hash.
MAC: HMAC / KMAC / keyed BLAKE. KDF: HKDF for secrets, Argon2/scrypt/PBKDF2 for passwords.
```

---

Sources for dated events: [NIST — SHA-1 retirement (Dec 2022)](https://www.nist.gov/news-events/news/2022/12/nist-retires-sha-1-cryptographic-algorithm); password-hashing settings follow the [OWASP Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html).

---

<div align="center">

**Author | Gresa Hisa**

</div>
