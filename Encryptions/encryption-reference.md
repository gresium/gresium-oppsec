# ENCRYPTION — COMPLETE REFERENCE

**Scope:** How encryption works, every major type, the algorithms and their status, the modes, protocols and systems that use them, the attacks, and how to choose. Companion to **hashing-reference.md**.

---

## Contents

**Part I: Foundations**
0. [What Encryption Is](#0-what-encryption-is)
1. [Terminology](#1-terminology)
2. [Kerckhoffs's Principle and Security Goals](#2-kerckhoffss-principle-and-security-goals)
3. [What Changed 2024-2026](#3-what-changed-2024-2026)

**Part II: Symmetric Encryption**
4. [Symmetric Ciphers](#4-symmetric-ciphers)
5. [Block Cipher Modes](#5-block-cipher-modes)
6. [Authenticated Encryption (AEAD)](#6-authenticated-encryption-aead)
7. [Stream Ciphers](#7-stream-ciphers)

**Part III: Asymmetric Encryption**
8. [Public-Key Cryptography](#8-public-key-cryptography)
9. [RSA](#9-rsa)
10. [Elliptic Curve Cryptography](#10-elliptic-curve-cryptography)
11. [Key Exchange](#11-key-exchange)
12. [Hybrid Encryption](#12-hybrid-encryption)

**Part IV: Integrity and Identity**
13. [Digital Signatures](#13-digital-signatures)
14. [Certificates and PKI](#14-certificates-and-pki)

**Part V: Post-Quantum**
15. [Post-Quantum Cryptography](#15-post-quantum-cryptography)

**Part VI: Systems**
16. [Transport Encryption: TLS](#16-transport-encryption-tls)
17. [Disk and File Encryption](#17-disk-and-file-encryption)
18. [End-to-End Encrypted Messaging](#18-end-to-end-encrypted-messaging)
19. [Where Keys Come From](#19-where-keys-come-from)

**Part VII: Practice**
20. [Attacks on Encryption](#20-attacks-on-encryption)
21. [Common Mistakes](#21-common-mistakes)
22. [Choosing Encryption](#22-choosing-encryption)
23. [Deprecated and Replacements](#23-deprecated-and-replacements)
24. [Pocket Card](#24-pocket-card)

---

# PART I: FOUNDATIONS

## 0. What Encryption Is

Encryption transforms readable data (**plaintext**) into unreadable data (**ciphertext**) using an algorithm (**cipher**) and a **key**. Only someone with the right key can reverse it (**decrypt**).

| | Reversible? | Needs a key? | Purpose |
|---|---|---|---|
| **Encryption** | Yes, with the key | Yes | Confidentiality (keep data secret) |
| **Hashing** | No | No (unless keyed) | Integrity, fingerprints |
| **Encoding** (Base64, hex) | Yes, by anyone | No | Format only. **No security.** |

**Two families:**
- **Symmetric:** the same key encrypts and decrypts. Fast. The challenge is sharing the key.
- **Asymmetric (public-key):** a **public key** encrypts (or verifies), a **private key** decrypts (or signs). Slow, but solves key sharing.

Real systems combine both (**hybrid**, Section 12): asymmetric to agree on a key, symmetric to move the data.

---

## 1. Terminology

| Term | Meaning |
|---|---|
| **Plaintext** | The original readable data |
| **Ciphertext** | The encrypted, unreadable data |
| **Cipher** | The algorithm |
| **Key** | The secret that controls the cipher |
| **Key size** | Length of the key in bits (128, 256, 2048, 4096...) |
| **Block cipher** | Encrypts fixed-size blocks (e.g., 128 bits) |
| **Stream cipher** | Encrypts a continuous stream, bit or byte at a time |
| **Mode of operation** | How a block cipher is applied to data longer than one block (Section 5) |
| **IV / nonce** | Initialization vector / number used once: makes identical plaintexts encrypt differently |
| **Tag / MAC** | Authentication tag proving the ciphertext wasn't altered |
| **AEAD** | Authenticated Encryption with Associated Data: confidentiality **and** integrity together |
| **KEM** | Key Encapsulation Mechanism: a modern way to agree a shared key |
| **KDF** | Key Derivation Function: turns a secret or password into keys |
| **Ephemeral key** | A temporary key, used once then discarded (enables forward secrecy) |
| **Forward secrecy (PFS)** | Stealing today's long-term key doesn't decrypt past sessions |
| **Entropy** | Randomness. Keys must come from a strong random source. |

---

## 2. Kerckhoffs's Principle and Security Goals

**Kerckhoffs's principle:** a system must stay secure even if everything about it except the key is public. **Secrecy of the algorithm is not security.** "Custom" or "secret" encryption is a red flag; trust comes from public, peer-reviewed algorithms.

### The security goals

| Goal | Meaning | Provided by |
|---|---|---|
| **Confidentiality** | Outsiders can't read the data | Encryption |
| **Integrity** | Data wasn't altered | MAC / AEAD tag / signature |
| **Authenticity** | It came from who you think | MAC / signature / certificate |
| **Non-repudiation** | The sender can't deny sending it | Digital signature (not symmetric MACs) |
| **Forward secrecy** | Past traffic stays safe if keys leak later | Ephemeral key exchange |

**Encryption alone does not give integrity.** Unauthenticated ciphertext can be altered by an attacker in meaningful ways. Always use authenticated encryption (Section 6).

---

## 3. What Changed 2024-2026

- **Post-quantum standards are finalized.** In August 2024 NIST published **FIPS 203 (ML-KEM**, from Kyber, for key exchange), **FIPS 204 (ML-DSA**, from Dilithium, signatures), and **FIPS 205 (SLH-DSA**, from SPHINCS+, hash-based signatures) ([Ampcus Cyber summary](https://www.ampcuscyber.com/knowledge-hub/what-are-nists-finalized-post-quantum-cryptography-standards/)). Verify against NIST's own publications before relying on details.
- **More to come.** NIST selected **HQC** in March 2025 as a second key-encapsulation mechanism (different math as a backup), still being drafted. **FN-DSA** (Falcon) is expected as FIPS 206 around late 2026 or 2027.
- **Deprecation roadmap.** NIST draft guidance (IR 8547) describes quantum-vulnerable algorithms (RSA, ECC) as **deprecated after 2030 and disallowed after 2035**. Treat as draft direction.
- **"Harvest now, decrypt later"** is the live threat: adversaries record encrypted traffic today to decrypt once quantum computers mature. Data that must stay secret for a decade needs post-quantum protection now.
- **Hybrid deployment** is standard practice in the meantime: classical + post-quantum together, so a break in either leaves the other protecting the data (used in modern TLS and some messengers).

---

# PART II: SYMMETRIC ENCRYPTION

## 4. Symmetric Ciphers

The same key encrypts and decrypts. Fast enough for bulk data.

| Cipher | Type | Key sizes | Status |
|---|---|---|---|
| **AES** (Rijndael) | Block, 128-bit blocks | 128, 192, 256 | **Standard.** Hardware acceleration (AES-NI) on most CPUs. No practical break. |
| **ChaCha20** | Stream | 256 | **Standard.** Fast in software, used where AES hardware is absent. Paired with Poly1305. |
| **Salsa20** | Stream | 256 | Predecessor of ChaCha20. Sound, less used. |
| **Camellia** | Block | 128, 192, 256 | Secure. Used in some TLS, common in Japan. |
| **Serpent, Twofish** | Block | up to 256 | AES finalists. Secure, niche (e.g., VeraCrypt options). |
| **3DES (Triple DES)** | Block, 64-bit blocks | 112/168 effective | **Deprecated** (small block, Sweet32 attack). Retired by NIST end of 2023. |
| **DES** | Block | 56 | **Broken** (key too small, brute-forced in the 1990s) |
| **RC4** | Stream | variable | **Broken** (biases, removed from TLS) |
| **Blowfish** | Block, 64-bit blocks | up to 448 | Legacy, small block. Use successors. |

### AES in brief
- Operates on 128-bit blocks through 10/12/14 rounds (for 128/192/256-bit keys) of substitution, permutation and key mixing.
- **AES-128 vs AES-256:** both are unbroken. AES-256 gives more margin, including against quantum brute force (Grover's algorithm roughly halves effective key strength, so AES-256 keeps ~128-bit security).
- **The cipher is not the hard part. The mode is** (Section 5). "AES" alone doesn't describe a secure system; "AES-256-GCM" does.

---

## 5. Block Cipher Modes

A block cipher encrypts one fixed block. A **mode** extends it to real data. The mode choice matters more than most people realize.

| Mode | Full name | Integrity? | Notes | Status |
|---|---|---|---|---|
| **ECB** | Electronic Codebook | No | Each block encrypted independently. **Identical plaintext blocks give identical ciphertext**, so patterns leak (the infamous "ECB penguin"). | **Never use** |
| **CBC** | Cipher Block Chaining | No | Each block XORed with the previous ciphertext. Needs a random IV. Vulnerable to padding-oracle attacks if integrity isn't added separately. | Legacy, only with a separate MAC |
| **CTR** | Counter | No | Turns the block cipher into a stream cipher. Parallelizable. **Nonce must never repeat.** | Good, as part of AEAD |
| **GCM** | Galois/Counter Mode | **Yes (AEAD)** | CTR plus an authentication tag. **Industry standard.** Nonce reuse is catastrophic. | **Standard** |
| **CCM** | Counter with CBC-MAC | **Yes (AEAD)** | Common in constrained devices and Wi-Fi (WPA2) | Standard |
| **XTS** | XEX Tweakable Stolen-ciphertext | No (by design) | For **disk encryption**: encrypts sectors, no space for a tag | Standard for disks |
| **OCB** | Offset Codebook | **Yes (AEAD)** | Fast, formerly patent-encumbered | Sound, less common |
| **OFB, CFB** | Output/Cipher Feedback | No | Older streaming modes | Legacy |

### The key rules
- **ECB leaks structure. Never use it.**
- **CTR and GCM reuse of a nonce breaks everything:** with GCM, repeating a nonce under the same key can reveal the authentication key and expose plaintext.
- **Unauthenticated modes (CBC, CTR alone) let attackers tamper with ciphertext.** Use AEAD.

---

## 6. Authenticated Encryption (AEAD)

**AEAD** gives confidentiality **and** integrity in one step, and can also authenticate **associated data** (headers that are sent in the clear but must not be altered). This is what you should use for almost everything.

| AEAD construction | Built from | Notes |
|---|---|---|
| **AES-GCM** | AES-CTR + GHASH | The default where AES hardware exists. 96-bit nonce recommended. |
| **ChaCha20-Poly1305** | ChaCha20 + Poly1305 | The default in software / on devices without AES acceleration. Used widely in TLS 1.3, SSH, WireGuard. |
| **AES-GCM-SIV** | Nonce-misuse-resistant GCM | Safer if nonces might repeat. Good for systems that can't guarantee unique nonces. |
| **XChaCha20-Poly1305** | ChaCha20 with a 192-bit nonce | Large nonce means random nonces are safe (no coordination needed). Common in libsodium. |
| **AES-CCM** | AES-CTR + CBC-MAC | Constrained environments, WPA2 |

### Why AEAD matters
Before AEAD, developers combined a cipher and a MAC by hand and often got it wrong (encrypt-then-MAC vs MAC-then-encrypt vs encrypt-and-MAC). The wrong order enabled padding-oracle and other attacks. **Encrypt-then-MAC** is the correct manual order, but AEAD removes the choice. Use it.

### Nonce discipline
- A nonce must be **unique per key**. It does not need to be secret.
- Options: a **counter** (simple, but must persist across restarts), or **random** with a large enough nonce (XChaCha20's 192-bit nonce makes random safe).
- **Standard 96-bit GCM nonces are too small for random generation at high volume**, hence counters or GCM-SIV.

---

## 7. Stream Ciphers

Encrypt data as a continuous keystream XORed with the plaintext.

| Cipher | Status |
|---|---|
| **ChaCha20** | Standard, fast, secure (use with Poly1305) |
| **Salsa20** | Sound predecessor |
| **RC4** | **Broken.** Biases in the keystream, removed from TLS and WPA. |
| **A5/1, A5/2** (old GSM) | **Broken** |
| **E0** (old Bluetooth) | **Weak** |

**Stream cipher rule:** **never reuse a keystream** (same key + nonce). XOR of two messages encrypted with the same keystream cancels the keystream and leaks both. This is the single most common fatal mistake with stream ciphers (and CTR mode).

---

# PART III: ASYMMETRIC ENCRYPTION

## 8. Public-Key Cryptography

Each party has a **key pair**:
- **Public key:** shared with anyone. Used to encrypt **to** you, or to verify your signatures.
- **Private key:** kept secret. Used to decrypt messages sent to you, or to sign.

| Operation | Uses | Gives |
|---|---|---|
| Encrypt with recipient's **public** key | Only the recipient's private key decrypts | Confidentiality |
| Sign with your **private** key | Anyone with your public key verifies | Authenticity, integrity, non-repudiation |

Public-key operations are **slow and size-limited**, so they're used to move small things (a symmetric key, a hash) rather than bulk data. Security rests on hard math problems: **factoring** (RSA) or the **discrete logarithm** (Diffie-Hellman, ECC).

---

## 9. RSA

| Property | Detail |
|---|---|
| Based on | Difficulty of factoring the product of two large primes |
| Key sizes | **2048 minimum**, 3072 for longer-term, 4096 for high margin. 1024 is **broken/deprecated**. |
| Uses | Encryption (key transport) and signatures |
| Speed | Slow, especially key generation and large keys |

### Padding matters enormously
- **Encryption:** use **RSA-OAEP**. The old **PKCS#1 v1.5** padding is vulnerable to padding-oracle attacks (Bleichenbacher), which keep resurfacing (ROBOT attack, 2017).
- **Signatures:** use **RSA-PSS**. PKCS#1 v1.5 signatures are still widely deployed but PSS is preferred for new systems.
- **Textbook RSA (no padding) is completely insecure.** Never encrypt raw data with RSA directly.

### Status
Secure at adequate key sizes today, but **quantum-vulnerable** (Shor's algorithm breaks it) and slower and larger than elliptic curves. New systems increasingly prefer ECC or post-quantum.

---

## 10. Elliptic Curve Cryptography

ECC achieves the same security as RSA with **much smaller keys**, because the underlying problem (elliptic-curve discrete logarithm) is harder per bit.

| Security level | RSA key | ECC key |
|---|---|---|
| 128-bit | 3072 | 256 |
| 192-bit | 7680 | 384 |
| 256-bit | 15360 | 521 |

### Curves

| Curve | Use | Notes |
|---|---|---|
| **Curve25519 / X25519** | Key exchange (ECDH) | Modern default. Fast, safe by design, hard to misuse. |
| **Ed25519** | Signatures (EdDSA) | Modern default. Deterministic, fast. Used in SSH, Signal, TLS, many systems. |
| **Curve448 / X448, Ed448** | Higher security margin | Less common |
| **NIST P-256 (secp256r1)** | Key exchange, signatures (ECDSA) | Very widely deployed (TLS, smart cards). Some distrust of NIST curve origins. |
| **P-384, P-521** | Higher margins | Government and high-security use |
| **secp256k1** | Signatures (ECDSA) | Known from certain financial systems; otherwise niche |

### ECDSA vs EdDSA
- **ECDSA** needs a unique random nonce per signature. **Nonce reuse or bias leaks the private key** (this has broken real systems, e.g., a games console in 2010).
- **EdDSA (Ed25519)** derives the nonce deterministically from the key and message, removing that failure mode. Prefer it for new work.

### Status
Secure today at adequate sizes, but **quantum-vulnerable** (Shor's algorithm). Prefer Curve25519/Ed25519 over older curves; migrate toward post-quantum for long-lived secrets.

---

## 11. Key Exchange

How two parties agree a shared secret over a public channel.

| Method | Notes | Forward secrecy |
|---|---|---|
| **Diffie-Hellman (DH)** | Classic finite-field DH. Use ≥ 2048-bit groups, known safe parameters. | Only if ephemeral (DHE) |
| **ECDH** | Elliptic-curve DH. Smaller, faster. **X25519** is the modern default. | Only if ephemeral (ECDHE) |
| **ECDHE / DHE** | **Ephemeral** versions: new key pair per session | **Yes** |
| **RSA key transport** | Client encrypts a secret to the server's RSA key | **No** (removed from TLS 1.3 for this reason) |
| **ML-KEM (Kyber)** | Post-quantum KEM (Section 15) | Yes, used ephemerally |

### Forward secrecy
With **ephemeral** key exchange (ECDHE), each session uses throwaway keys. If the server's long-term key is stolen later, **past recorded sessions stay secret**. This is why TLS 1.3 mandates ephemeral exchange and dropped RSA key transport. Essential against "harvest now, decrypt later".

### Man-in-the-middle
Raw key exchange is vulnerable to a middleman who swaps keys. It must be **authenticated**, by signatures and certificates (TLS), pre-shared keys (WireGuard), or verified fingerprints (Signal safety numbers).

---

## 12. Hybrid Encryption

Nearly all real systems combine both families:

```text
1. Asymmetric step: agree on / transport a random symmetric key
   (ECDHE, RSA-OAEP, or ML-KEM)
2. Symmetric step: encrypt the actual data with AES-GCM or ChaCha20-Poly1305
```

Why: asymmetric is slow and size-limited; symmetric is fast and handles any size. Hybrid gets the key-sharing benefit of public keys with the speed of symmetric ciphers. TLS, PGP, Signal, age, and encrypted email all work this way.

**Post-quantum hybrids** combine a classical exchange (X25519) with a post-quantum KEM (ML-KEM) so the session is safe if either one holds.

---

# PART IV: INTEGRITY AND IDENTITY

## 13. Digital Signatures

A signature proves a message came from the holder of a private key and wasn't altered. Verified with the public key.

```text
Sign:   signature = SIGN(private_key, HASH(message))
Verify: VERIFY(public_key, message, signature) -> true / false
```

Signatures hash the message first, so hash strength matters (see hashing-reference.md: MD5 and SHA-1 signatures are forgeable).

| Scheme | Based on | Notes |
|---|---|---|
| **Ed25519 (EdDSA)** | Curve25519 | Modern default. Fast, deterministic nonce, hard to misuse. |
| **ECDSA** | Elliptic curves (P-256, etc.) | Widely deployed. **Needs a safe unique nonce.** |
| **RSA-PSS** | Factoring | Preferred RSA signature padding |
| **RSA PKCS#1 v1.5** | Factoring | Legacy, still common |
| **DSA** | Discrete log | **Deprecated** (small sizes, nonce fragility) |
| **ML-DSA (Dilithium)** | Lattices | Post-quantum standard (FIPS 204) |
| **SLH-DSA (SPHINCS+)** | Hashes only | Post-quantum, conservative, large signatures (FIPS 205) |

**Signature vs MAC:**
- **MAC** (HMAC): both parties share a secret key. Fast, but either party could have produced it, so **no non-repudiation**.
- **Signature:** only the private-key holder could sign, so it proves origin to third parties.

---

## 14. Certificates and PKI

A **certificate** binds a public key to an identity (a domain, a person, an organization), signed by a **Certificate Authority (CA)** that others trust.

| Concept | Meaning |
|---|---|
| **X.509** | The certificate format used by TLS |
| **Chain of trust** | Your browser trusts root CAs; roots sign intermediates; intermediates sign site certificates |
| **CA** | Authority that verifies identity and signs certificates |
| **CSR** | Certificate Signing Request: a public key plus identity, sent to a CA |
| **Revocation** | Cancelling a compromised certificate (CRL, OCSP) |
| **Certificate Transparency** | Public append-only logs of issued certificates, so rogue issuance is detectable |
| **Pinning** | An app accepts only specific certificates/keys, resisting rogue CAs |
| **Let's Encrypt / ACME** | Free automated certificates, which drove near-universal HTTPS |

### Trust problems
- A compromised or coerced CA can issue a certificate for a domain it shouldn't. Certificate Transparency and pinning exist to catch this.
- **Self-signed certificates** aren't vouched for by anyone, so they give encryption but not verified identity (fine internally, a warning on the public web).

---

# PART V: POST-QUANTUM

## 15. Post-Quantum Cryptography

### The threat
A large quantum computer running **Shor's algorithm** would break RSA, Diffie-Hellman and ECC (factoring and discrete-log fall). **Grover's algorithm** weakens symmetric crypto and hashes by roughly half, which AES-256 and SHA-384/512 already survive. So:

| Type | Quantum impact | Response |
|---|---|---|
| RSA, DH, ECC (public-key) | **Broken** by Shor | Replace with post-quantum algorithms |
| AES-128 | Weakened to ~64-bit | Move to AES-256 |
| AES-256 | ~128-bit, still safe | Keep |
| SHA-256 | ~128-bit preimage, still safe | Keep (SHA-384/512 for margin) |

### The standards (NIST, finalized August 2024)

| Standard | Name | From | Role | Trade-off |
|---|---|---|---|---|
| **FIPS 203** | **ML-KEM** | CRYSTALS-Kyber | Key exchange / encapsulation | Larger keys and ciphertexts than ECC |
| **FIPS 204** | **ML-DSA** | CRYSTALS-Dilithium | Signatures (primary) | Larger signatures |
| **FIPS 205** | **SLH-DSA** | SPHINCS+ | Signatures (hash-based backup) | Large, slow, but minimal assumptions |
| (drafting) | **HQC** | — | Second KEM, different math (selected March 2025) | Backup in case lattices weaken |
| (expected FIPS 206) | **FN-DSA** | Falcon | Compact lattice signatures | Harder to implement safely |

Verify specifics against NIST's own publications before relying on them.

### Migration reality
- **Hybrid first:** combine X25519 + ML-KEM so a weakness in either leaves the other protecting data. Already shipping in modern TLS and some messengers.
- **"Harvest now, decrypt later":** encrypt long-lived secrets with post-quantum protection **today**, because recorded traffic can be decrypted once quantum computers arrive.
- **Crypto-agility:** build systems that can swap algorithms without a redesign. Draft NIST guidance points to deprecating RSA/ECC after 2030 and disallowing after 2035.

---

# PART VI: SYSTEMS

## 16. Transport Encryption: TLS

TLS secures HTTPS, email transport, VPNs and more.

| Version | Status |
|---|---|
| SSL 2.0 / 3.0 | **Broken** (POODLE). Disabled. |
| TLS 1.0 / 1.1 | **Deprecated** (2021). Disable. |
| **TLS 1.2** | Secure if configured well (AEAD ciphers, ECDHE). Still widespread. |
| **TLS 1.3** | **Current best.** Only AEAD ciphers, only forward-secret exchange, faster handshake, encrypted handshake. |

### What a TLS 1.3 handshake does
1. **Key exchange:** ECDHE (X25519 or P-256), increasingly with ML-KEM in hybrid.
2. **Authentication:** the server proves identity with a certificate and a signature.
3. **Session keys:** derived via HKDF.
4. **Bulk data:** AES-GCM or ChaCha20-Poly1305.

### Good configuration
- TLS 1.3 (and 1.2 for compatibility), AEAD ciphers only, ECDHE only, modern certificates (ECDSA or RSA-2048+), HSTS, OCSP stapling. Test with SSL Labs or testssl.sh (see system-hardening.md).

---

## 17. Disk and File Encryption

| System | Platform | Notes |
|---|---|---|
| **LUKS / dm-crypt** | Linux | Standard. AES-XTS. Argon2 for the passphrase (LUKS2). |
| **BitLocker** | Windows | AES-XTS. Best with a TPM plus PIN. |
| **FileVault** | macOS | AES-XTS, tied to hardware. |
| **VeraCrypt** | Cross-platform | Containers and full disk. Multiple cipher options, hidden volumes. Successor to TrueCrypt. |
| **age** | Files | Modern, simple file encryption (X25519 + ChaCha20-Poly1305). |
| **GnuPG (OpenPGP)** | Files, email | Long-standing, flexible, complex. Hybrid RSA/ECC + symmetric. |
| **Cryptomator** | Cloud files | Transparent per-file encryption for cloud storage. |

### Key points
- **Full-disk encryption protects data at rest** (lost or stolen device). It does **nothing** once the device is unlocked and running, which is why powered-off beats sleeping (see crypto-self-custody-and-privacy.md).
- **XTS mode** is used for disks because it needs no extra space for tags and handles random sector access. It provides confidentiality, not integrity, which is a deliberate disk trade-off.
- **Passphrase strength and the KDF** (Argon2, PBKDF2) decide how hard the passphrase is to attack. A weak passphrase defeats strong encryption.
- **TPM / Secure Enclave** can protect keys and bind them to the device, ideally combined with a PIN so a stolen powered-off device isn't enough.

---

## 18. End-to-End Encrypted Messaging

**End-to-end (E2EE)** means only the endpoints hold the keys; the server relays ciphertext it can't read.

| Concept | Meaning |
|---|---|
| **Signal Protocol** | The standard for secure messaging (used by Signal, WhatsApp, others). Combines X3DH key agreement with the Double Ratchet. |
| **X3DH** | Extended Triple Diffie-Hellman: initial key agreement, even if the other party is offline |
| **Double Ratchet** | Derives a new key for every message, giving **forward secrecy** and **post-compromise security** (healing after a key leak) |
| **Forward secrecy** | Past messages stay safe if a key leaks |
| **Post-compromise security** | Future messages recover security after a compromise ends |
| **Safety numbers / fingerprints** | Let users verify there's no man-in-the-middle |
| **Sealed sender** | Hides who sent a message from the server |
| **MLS** | Messaging Layer Security: a newer standard for efficient large-group E2EE |

### What E2EE does and doesn't protect
- **Protects:** message **content** from the server and network.
- **Doesn't hide:** **metadata** (who talks to whom, when, how often) unless the system is specifically designed to minimize it.
- **Doesn't protect** a compromised endpoint: malware or someone reading your unlocked screen bypasses all of it.
- **Backups** can break E2EE if stored unencrypted in the cloud. Use encrypted backups.

---

## 19. Where Keys Come From

Encryption is only as strong as its keys and the randomness behind them.

| Source | Use |
|---|---|
| **CSPRNG** (OS random generator: `/dev/urandom`, `getrandom`, `BCryptGenRandom`) | Generating keys, nonces, salts. **Always use the OS generator**, never language `rand()`. |
| **KDF from a password** | Argon2id, scrypt, PBKDF2 (slow, salted) for passphrase-based keys |
| **KDF from a shared secret** | HKDF after key exchange |
| **Hardware RNG / TPM / HSM / Secure Enclave** | High-quality entropy and key storage that resists extraction |
| **Key wrapping** | Encrypting keys with other keys (AES-KW) for storage and transport |

### Key management rules
- **Generate** with a CSPRNG. Weak randomness has broken real systems (predictable keys from low entropy at boot).
- **Store** private keys in hardware (HSM, TPM, secure element) or encrypted at rest, never in source code or logs.
- **Rotate** keys periodically and after any suspected compromise.
- **Separate** keys by purpose (don't reuse one key for encryption and signing).
- **Destroy** old keys securely.
- **Forward secrecy** limits the damage when a long-term key is eventually exposed.

---

# PART VII: PRACTICE

## 20. Attacks on Encryption

| Attack | What it does | Defence |
|---|---|---|
| **Brute force** | Try every key | Large keys (AES-256, RSA-3072+) |
| **Cryptanalysis** | Exploit math weaknesses | Use vetted standard algorithms only |
| **Known/chosen plaintext** | Deduce the key from plaintext-ciphertext pairs | Modern ciphers are designed to resist this |
| **Padding oracle** | Learn plaintext from how a server reacts to bad padding | AEAD; don't reveal padding errors (fixed RSA-OAEP, authenticated modes) |
| **Nonce/IV reuse** | Reusing a nonce (GCM, CTR, stream ciphers) leaks plaintext or keys | Unique nonces, counters, or misuse-resistant modes (GCM-SIV, XChaCha20) |
| **Side channels** | Timing, power, cache, electromagnetic leakage reveals keys | Constant-time implementations, hardware countermeasures |
| **Man-in-the-middle** | Intercept and swap keys during exchange | Authenticated key exchange (certificates, fingerprints) |
| **Downgrade** | Force a weaker protocol/cipher | Disable old versions, enforce minimums (TLS 1.2+) |
| **Weak randomness** | Predictable keys or nonces | OS CSPRNG, hardware RNG |
| **Harvest now, decrypt later** | Record now, decrypt with future quantum computers | Post-quantum / hybrid for long-lived secrets |
| **Key theft / endpoint compromise** | Steal the key instead of breaking the math | HSM, secure storage, endpoint security |
| **Implementation bugs** | Heartbleed, etc.: flaws in the code, not the algorithm | Audited libraries, updates |
| **Rubber-hose / coercion** | Force someone to reveal the key | Outside cryptography's scope (see physical-security.md) |

**The pattern:** modern algorithms are rarely broken mathematically. **Attacks target implementation, keys, nonces, protocols and endpoints.**

---

## 21. Common Mistakes

| Mistake | Consequence | Correct approach |
|---|---|---|
| Rolling your own cipher | Almost always broken | Use vetted standards |
| Encryption without authentication | Ciphertext can be tampered with | AEAD (AES-GCM, ChaCha20-Poly1305) |
| ECB mode | Patterns leak | GCM or another AEAD |
| Nonce/IV reuse | Catastrophic (GCM, CTR, stream) | Unique nonces, GCM-SIV, XChaCha20 |
| Hardcoded keys in code | Key leaks with the source | Secrets manager, HSM, env config |
| Weak randomness (`rand()`, time-seeded) | Predictable keys | OS CSPRNG |
| Textbook RSA (no padding) | Insecure | RSA-OAEP / RSA-PSS |
| PKCS#1 v1.5 encryption | Padding oracle | RSA-OAEP |
| Same key for encryption and signing | Cross-protocol attacks | Separate keys per purpose |
| MD5/SHA-1 in signatures | Forgeable | SHA-256+ |
| No forward secrecy | One key theft decrypts all past traffic | Ephemeral key exchange (ECDHE) |
| Encrypting passwords instead of hashing | Key theft reveals them | Hash with Argon2id (see hashing-reference.md) |
| Trusting self-signed certs on the public web | No identity verification | Proper CA-issued certificates |
| Ignoring quantum for long-lived data | Future decryption | Post-quantum / hybrid now |
| Unencrypted cloud backups of E2EE apps | Defeats E2EE | Encrypted backups |

---

## 22. Choosing Encryption

| Use case | Choose |
|---|---|
| Encrypt bulk data (symmetric) | **AES-256-GCM** (with AES hardware) or **ChaCha20-Poly1305** (software/mobile) |
| Nonces might repeat | AES-GCM-SIV or XChaCha20-Poly1305 |
| Encrypt a file simply | **age**, or GnuPG where PGP is required |
| Full-disk encryption | LUKS (Linux), BitLocker+TPM+PIN (Windows), FileVault (macOS), VeraCrypt (cross-platform) |
| Key exchange | **X25519** (ECDHE), hybrid with **ML-KEM** for long-term secrets |
| Signatures | **Ed25519**, or RSA-PSS where RSA is required; **ML-DSA** for post-quantum |
| Transport security | **TLS 1.3** |
| Secure messaging | **Signal Protocol** apps |
| Password-based key | **Argon2id** (see hashing-reference.md) |
| Long-term confidentiality (10+ years) | AES-256 + post-quantum key exchange |
| Authentication code (shared key) | HMAC-SHA256 (see hashing-reference.md) |

**Default stack for new systems:** TLS 1.3, X25519 (hybrid with ML-KEM for long-lived data), Ed25519 signatures, AES-256-GCM or ChaCha20-Poly1305, Argon2id for passwords, keys from the OS CSPRNG stored in hardware where possible.

---

## 23. Deprecated and Replacements

| Deprecated | Reason | Replace with |
|---|---|---|
| **DES, 3DES** | Small key/block, Sweet32 | AES-256 |
| **RC4** | Keystream biases | ChaCha20-Poly1305 / AES-GCM |
| **ECB mode** | Leaks patterns | AES-GCM (AEAD) |
| **CBC without a MAC** | Padding oracles | AEAD |
| **RSA-1024** | Factorable | RSA-3072+ or ECC |
| **RSA PKCS#1 v1.5 encryption** | Padding oracle | RSA-OAEP |
| **MD5/SHA-1 signatures** | Forgeable | SHA-256+ with RSA-PSS or Ed25519 |
| **SSL 2/3, TLS 1.0/1.1** | Multiple breaks | TLS 1.3 (1.2 minimum) |
| **DSA** | Weak sizes, nonce fragility | Ed25519 |
| **RSA key transport (TLS)** | No forward secrecy | ECDHE |
| **Static (non-ephemeral) DH/ECDH** | No forward secrecy | ECDHE |
| **Classical-only public key for long-term data** | Harvest now, decrypt later | Hybrid + post-quantum |

---

## 24. Pocket Card

```text
ENCRYPTION - POCKET CARD

SYMMETRIC (bulk data): AES-256-GCM or ChaCha20-Poly1305. ALWAYS authenticated (AEAD).
  Never ECB. Never reuse a nonce/IV. Nonce-reuse risk -> GCM-SIV / XChaCha20.
ASYMMETRIC (key sharing, signing): X25519 (exchange), Ed25519 (sign), RSA-3072+ if RSA.
  RSA encryption = OAEP. RSA signing = PSS. Never textbook RSA.
HYBRID: public key to agree a key, symmetric cipher for the data. (TLS, PGP, Signal.)

INTEGRITY: encryption alone is NOT integrity. Use AEAD or sign.
FORWARD SECRECY: ephemeral exchange (ECDHE) so key theft can't decrypt past traffic.
KEYS: from the OS CSPRNG. Store in hardware. Separate keys per purpose. Rotate.

TRANSPORT: TLS 1.3. DISK: LUKS / BitLocker+TPM+PIN / FileVault / VeraCrypt (AES-XTS).
MESSAGING: Signal Protocol (content, not metadata; endpoint compromise bypasses it).
QUANTUM: breaks RSA/ECC (Shor); AES-256 and SHA-384/512 survive. Use ML-KEM/ML-DSA
  (FIPS 203/204, Aug 2024), hybrid now for long-lived secrets. Harvest-now-decrypt-later.

DON'T roll your own. DON'T encrypt passwords (hash them). Kerckhoffs: only the KEY is secret.
```

---

Sources for dated facts: NIST finalized FIPS 203/204/205 in August 2024 and selected HQC in March 2025 ([summary](https://www.ampcuscyber.com/knowledge-hub/what-are-nists-finalized-post-quantum-cryptography-standards/)); verify against NIST's own publications.

---

<div align="center">

**Author | Gresa Hisa**

</div>
