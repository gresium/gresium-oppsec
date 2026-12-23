# Cryptography Tools: Install & Use (Secure Only)

Author: Gresa Hisa

## Overview

Use **age** or **GPG** for almost everything: both are current, simple, and use only secure algorithms by default. All commands below are for Kali Linux (Debian-based, `apt`).

- **Symmetric** = one shared password or key encrypts and decrypts. Fast, good for your own files.
- **Asymmetric** = a key pair. The public key encrypts or verifies, the private key decrypts or signs. Good for sending files to someone else and for signatures.

| Purpose | Use these (secure today) |
| --- | --- |
| Symmetric cipher | AES-256 (GCM mode best), ChaCha20-Poly1305 |
| Asymmetric keys | Ed25519 / X25519 (Curve25519), RSA 3072 or 4096 bit |
| Password → key | scrypt, Argon2, PBKDF2 with many iterations |
| Hash | SHA-256, SHA-512, SHA-3, BLAKE2 |

Set up a test file once for all examples:

```bash
echo "This is a secret message." > demo.txt
```

## All encryption algorithms and their bits

**Key size** = length of the secret key in bits. **Security bits** = how hard it is to break: 128-bit security means about 2^128 guesses, which no computer can do. For symmetric ciphers both numbers are the same; for asymmetric ones the key must be much longer for the same security.

### Symmetric ciphers

| Cipher | Key (bits) | Block (bits) | Status | Used in |
| --- | --- | --- | --- | --- |
| AES-128 | 128 | 128 | Secure (US standard FIPS 197) | All tools |
| AES-192 | 192 | 128 | Secure | GPG, OpenSSL |
| AES-256 | 256 | 128 | Secure, best default | GPG, OpenSSL, 7-Zip, scrypt, LUKS, VeraCrypt, gocryptfs, KeePassXC |
| ChaCha20-Poly1305 | 256 | Stream cipher | Secure, fast without AES hardware | age, SSH, TLS 1.3, WireGuard, KeePassXC, OpenSSL |
| XChaCha20-Poly1305 | 256 | Stream cipher | Secure, longer 192-bit nonce | libsodium, many apps |
| Salsa20 | 256 | Stream cipher | Secure, older version of ChaCha20 | NaCl, libsodium |
| Serpent | 128 / 192 / 256 | 128 | Secure, AES finalist, slower but very conservative | VeraCrypt, LUKS |
| Twofish | 128 / 192 / 256 | 128 | Secure, AES finalist | VeraCrypt, GPG (256), LUKS |
| Camellia | 128 / 192 / 256 | 128 | Secure, Japanese and EU (ISO) standard | GPG, OpenSSL, VeraCrypt |
| ARIA | 128 / 192 / 256 | 128 | Secure, South Korean standard | OpenSSL |
| SM4 | 128 | 128 | Secure, Chinese standard | OpenSSL |
| Kuznyechik | 256 | 128 | Not broken, Russian GOST standard; its S-box has an unexplained hidden structure, so prefer AES | VeraCrypt |
| Rijndael-256 | 256 | 256 | Not broken, but not the AES standard (AES uses 128-bit blocks) | ccrypt |

256-bit keys also stay safe against future quantum computers: Grover's algorithm only halves the security, to 128 bits. VeraCrypt can also chain ciphers (for example AES-Twofish-Serpent); one good cipher is enough.

### Cipher modes (how the cipher is applied)

A block cipher like AES needs a mode. Modes marked "+ tamper check" (authenticated encryption) are best: they detect if someone changed the ciphertext.

| Mode | What you get | Nonce / IV (bits) | Tag (bits) | Status |
| --- | --- | --- | --- | --- |
| GCM | Encryption + tamper check | 96 | 128 | Secure, best for AES; never reuse a nonce |
| ChaCha20-Poly1305 | Encryption + tamper check | 96 (XChaCha: 192) | 128 | Secure |
| OCB | Encryption + tamper check, very fast | 96 | 128 | Secure |
| GCM-SIV / SIV | Like GCM, survives an accidental nonce reuse | 96 | 128 | Secure |
| CCM | Encryption + tamper check (WPA2 Wi-Fi, Bluetooth) | 56–104 | 32–128 | Secure, slower |
| XTS | Disk encryption; key is doubled (AES-256-XTS = 512-bit key) | 128 (sector number) | none | Secure for disks only |
| CBC | Encryption only | 128 | none | OK with HMAC; padding-oracle attacks if misused |
| CTR | Encryption only (turns a block cipher into a stream) | 128 | none | OK with HMAC |
| CFB | Encryption only (GPG, ccrypt) | block size | none | OK; GPG adds its own integrity check |
| ECB | Nothing really hidden | none | none | Broken, avoid |

### Pick a different cipher in each tool

```bash
# GPG: AES, AES192, AES256, TWOFISH, CAMELLIA128/192/256
gpg -c --cipher-algo TWOFISH demo.txt
gpg -c --cipher-algo CAMELLIA256 demo.txt
gpg --version                                    # lists supported ciphers

# OpenSSL: camellia, aria, sm4, chacha20, aes-ctr ...
openssl enc -camellia-256-cbc -pbkdf2 -iter 600000 -in demo.txt -out demo.enc
openssl enc -aria-256-cbc     -pbkdf2 -iter 600000 -in demo.txt -out demo.enc
openssl enc -chacha20         -pbkdf2 -iter 600000 -in demo.txt -out demo.enc
openssl list -cipher-algorithms                  # full list

# LUKS: serpent or twofish instead of AES (512 = 2 x 256 for XTS)
sudo cryptsetup luksFormat --type luks2 --cipher serpent-xts-plain64 --key-size 512 /dev/sdX
sudo cryptsetup benchmark                        # speed of every cipher on your PC

# VeraCrypt: AES, Serpent, Twofish, Camellia, Kuznyechik, or chains
veracrypt --text --create c.hc --size=200M --encryption=AES-Twofish-Serpent --hash=SHA-512 \
  --filesystem=FAT --volume-type=normal --pim=0 --keyfiles="" --random-source=/dev/urandom
```

GPG and OpenSSL lines were tested. The LUKS Serpent line and VeraCrypt need a real Kali machine to test.

### Asymmetric algorithms

Asymmetric keys must be much longer than symmetric keys for the same security: RSA 3072 bits = only 128-bit security, the same as AES-128.

| Algorithm | Key size (bits) | Security (bits) | Used for | Status | Used in |
| --- | --- | --- | --- | --- | --- |
| RSA-2048 | 2048 | 112 | Encrypt + sign | Minimum today; NIST deprecates after 2030 | Everywhere |
| RSA-3072 | 3072 | 128 | Encrypt + sign | Secure | GPG, OpenSSL, SSH |
| RSA-4096 | 4096 | ≈ 140–150 | Encrypt + sign | Secure, common choice | GPG, OpenSSL, SSH |
| RSA-7680 / 15360 | 7680 / 15360 | 192 / 256 | Encrypt + sign | Secure but very slow, rarely used | OpenSSL |
| DH / ElGamal | 2048 / 3072 / 4096 | 112 / 128 / ≈ 140 | Key exchange / old GPG keys | Same strength as RSA, legacy | TLS, GPG |
| ECDH / ECDSA P-256 | 256 | 128 | Key exchange + sign | Secure (NIST curve) | TLS, GPG, SSH, OpenSSL |
| ECDH / ECDSA P-384 | 384 | 192 | Key exchange + sign | Secure | TLS, GPG, SSH, OpenSSL |
| ECDH / ECDSA P-521 | 521 | 256 | Key exchange + sign | Secure | GPG, SSH, OpenSSL |
| X25519 / Ed25519 | 256 (Curve25519) | ≈ 128 | Key exchange / sign | Secure, best default | age, GPG, SSH, WireGuard, TLS 1.3, minisign |
| X448 / Ed448 | 448 (Curve448) | ≈ 224 | Key exchange / sign | Secure | GPG, OpenSSL |
| Brainpool P256r1 / P384r1 / P512r1 | 256 / 384 / 512 | 128 / 192 / 256 | Key exchange + sign | Secure, recommended by German BSI | GPG, OpenSSL |
| secp256k1 | 256 | 128 | Sign | Secure, used by Bitcoin and Ethereum | OpenSSL |

### Post-quantum algorithms (safe against quantum computers)

Standardized by NIST in August 2024 (FIPS 203, 204, 205). Used today together with X25519 ("hybrid") to be safe either way.

| Algorithm | Type | Security level | Public key size | Used in |
| --- | --- | --- | --- | --- |
| ML-KEM-512 / 768 / 1024 (Kyber) | Key exchange | ≈ AES-128 / 192 / 256 | 800 / 1184 / 1568 bytes | age `-pq`, OpenSSH 10 (default), OpenSSL 3.5+, browsers |
| ML-DSA-44 / 65 / 87 (Dilithium) | Signature | ≈ AES-128 / 192 / 256 | 1312 / 1952 / 2592 bytes | OpenSSL 3.5+ |
| SLH-DSA (SPHINCS+) | Signature (hash-based) | 128 / 192 / 256 | 32 / 48 / 64 bytes (large signatures) | OpenSSL 3.5+ |
| FN-DSA (Falcon-512 / 1024) | Signature | ≈ AES-128 / 256 | 897 / 1793 bytes | Standard FIPS 206 not published yet |
| HQC | Key exchange (backup for ML-KEM) | 128 / 192 / 256 | — | Picked by NIST in 2025, standard not final |

### Pick a key type in each tool

```bash
# GPG
gpg --quick-gen-key "Name <me@example.com>" rsa4096 default 2y
gpg --quick-gen-key "Name <me@example.com>" nistp384 default 2y
gpg --quick-gen-key "Name <me@example.com>" brainpoolP384r1 default 2y
gpg --quick-gen-key "Name <me@example.com>" ed448 sign,cert 2y     # then add an encryption subkey:
gpg --quick-add-key FINGERPRINT cv448 encr 2y

# OpenSSL
openssl genpkey -algorithm RSA -pkeyopt rsa_keygen_bits:3072 -out rsa.pem
openssl genpkey -algorithm EC -pkeyopt ec_paramgen_curve:P-384 -out p384.pem
openssl genpkey -algorithm X448 -out x448.pem
openssl genpkey -algorithm ED448 -out ed448.pem
openssl ecparam -list_curves                     # all curves

# OpenSSL 3.5+ only (check: openssl version) - post-quantum
openssl genpkey -algorithm ML-KEM-768 -out mlkem.pem
openssl genpkey -algorithm ML-DSA-65 -out mldsa.pem

# SSH
ssh-keygen -t ed25519
ssh-keygen -t ecdsa -b 384
ssh-keygen -t rsa -b 4096
```

All GPG, classic OpenSSL and SSH lines were tested; the post-quantum OpenSSL lines are from the [OpenSSL 3.5 genpkey docs](https://docs.openssl.org/3.5/man1/openssl-genpkey).

### Hashes (fingerprints)

Collision security is half the output size: SHA-256 gives 128-bit security.

| Hash | Output (bits) | Security (bits) | Status | Command |
| --- | --- | --- | --- | --- |
| SHA-224 / SHA-256 | 224 / 256 | 112 / 128 | Secure | `sha224sum`, `sha256sum` |
| SHA-384 / SHA-512 | 384 / 512 | 192 / 256 | Secure | `sha384sum`, `sha512sum` |
| SHA-512/256 | 256 | 128 | Secure, fast on 64-bit CPUs | `openssl dgst -sha512-256 f` |
| SHA3-256 / SHA3-512 | 256 / 512 | 128 / 256 | Secure (Keccak, newest NIST hash) | `openssl dgst -sha3-256 f` |
| SHAKE128 / SHAKE256 | Any length | up to 128 / 256 | Secure | `openssl dgst -shake256 f` |
| BLAKE2s / BLAKE2b | up to 256 / 512 | 128 / 256 | Secure, very fast | `b2sum` (BLAKE2b) |
| BLAKE3 | 256 (extendable) | 128 | Secure, fastest | `b3sum` |
| HMAC-SHA256 | 256 tag | 256 key | Hash with a secret key (tamper check) | `openssl dgst -sha256 -hmac KEY f` |

### Password → key functions

These turn a password into a key slowly on purpose, so brute-forcing takes years instead of minutes. All output keys of any size (usually 256 bits).

| Function | Settings | Status | Used in |
| --- | --- | --- | --- |
| Argon2id | Memory (e.g. 64 MiB–1 GiB), time, threads | Best choice, won the Password Hashing Competition | LUKS2, KeePassXC |
| scrypt | N = 2^17 or more, memory-hard | Secure | age, scrypt tool |
| yescrypt | Based on scrypt | Secure | Kali/Debian login passwords (`/etc/shadow`, starts with `$y$`) |
| bcrypt | Cost 12+, max 72-byte password | OK for website passwords | Web apps |
| PBKDF2-HMAC-SHA256 | 600,000+ iterations | OK, not memory-hard | OpenSSL enc, LUKS1, GPG-style tools |

```bash
sudo apt install argon2
echo -n "MyPassword" | argon2 somesaltsalt -id -t 3 -m 16 -p 4 -l 32   # -m 16 = 2^16 KiB = 64 MiB
openssl kdf -keylen 32 -kdfopt digest:SHA256 -kdfopt pass:MyPassword -kdfopt salt:somesalt -kdfopt iter:600000 PBKDF2
```

## Symmetric: encrypt files with a password

Best picks: **age** (simplest) or **GPG** (most common). Every command below was tested; each asks for the password unless noted.

### 1. age (ChaCha20-Poly1305, scrypt)

```bash
sudo apt install age
age -p -o demo.txt.age demo.txt        # encrypt (empty password = auto-generates a strong one)
age -d -o demo.txt demo.txt.age        # decrypt
```

### 2. GnuPG symmetric (AES-256)

```bash
sudo apt install gnupg
gpg --symmetric --cipher-algo AES256 demo.txt      # creates demo.txt.gpg
gpg -o demo.txt -d demo.txt.gpg                    # decrypt
```

Stronger password hashing: add `--s2k-digest-algo SHA512 --s2k-count 65011712` when encrypting.

### 3. 7-Zip archive (AES-256)

```bash
sudo apt install 7zip
7z a -p -mhe=on secret.7z demo.txt     # -mhe=on also hides the file names
7z x secret.7z                         # extract
```

### 4. scrypt (AES-256 + HMAC-SHA256, scrypt key)

```bash
sudo apt install scrypt
scrypt enc demo.txt demo.txt.scrypt
scrypt dec demo.txt.scrypt demo.txt
```

### 5. OpenSSL enc (AES-256-CBC)

```bash
sudo apt install openssl
openssl enc -aes-256-cbc -salt -pbkdf2 -iter 600000 -in demo.txt -out demo.txt.enc
openssl enc -d -aes-256-cbc -pbkdf2 -iter 600000 -in demo.txt.enc -out demo.txt
```

Always use `-pbkdf2 -iter`; without it OpenSSL turns the password into a key with a single fast hash round. `openssl enc` has no integrity check and refuses GCM ("AEAD ciphers not supported"), so prefer age or GPG when tampering matters.

### 6. ccrypt (Rijndael-256, CFB mode) — from your lab file

```bash
sudo apt install ccrypt
ccrypt -e demo.txt                     # becomes demo.txt.cpt
ccrypt -d demo.txt.cpt                 # back to demo.txt
ccat demo.txt.cpt                      # show contents without decrypting to disk
```

OK for learning. Its man page says it "does not attempt to provide data integrity", so a modified file is not detected. Never use `ccrypt -u` (old Unix crypt, broken) or `-K password` (password ends up in your shell history).

## Symmetric: encrypt disks, containers and folders

Use **LUKS** for whole drives and USB sticks on Linux, **VeraCrypt** when the drive must also open on Windows or macOS, and **gocryptfs** for one folder (for example, inside cloud sync).

### 1. LUKS2 with cryptsetup (AES-256-XTS, Argon2id)

This erases the target. Check the device name with `lsblk` first.

```bash
sudo apt install cryptsetup
sudo cryptsetup luksFormat --type luks2 /dev/sdX      # set the password
sudo cryptsetup open /dev/sdX secretvol                # unlock
sudo mkfs.ext4 /dev/mapper/secretvol                   # first time only
sudo mount /dev/mapper/secretvol /mnt
sudo umount /mnt && sudo cryptsetup close secretvol    # lock again
```

Practice without a spare drive: make a file with `dd if=/dev/zero of=container.img bs=1M count=100` and use `container.img` instead of `/dev/sdX`. `sudo cryptsetup luksDump container.img` shows the cipher (aes-xts-plain64, 512-bit key) and Argon2id.

### 2. VeraCrypt (AES, Serpent, Twofish; works on Windows, macOS, Linux)

Not in the Kali repos. Download the Debian 13 package from [veracrypt.io](https://veracrypt.io/en/Downloads.html) (1.26.31 as of today), then:

```bash
sudo apt install ./veracrypt-*-Debian-13-amd64.deb
veracrypt --text --create container.hc --size=200M --volume-type=normal \
  --encryption=AES --hash=SHA-512 --filesystem=FAT --pim=0 --keyfiles="" --random-source=/dev/urandom
sudo mkdir -p /mnt/vc
veracrypt --text container.hc /mnt/vc                  # mount
veracrypt -d container.hc                              # dismount
```

Or just run `veracrypt` for the GUI.

### 3. gocryptfs (one folder, AES-256-GCM)

```bash
sudo apt install gocryptfs
mkdir vault.enc vault
gocryptfs -init vault.enc          # set password, SAVE the master key it prints
gocryptfs vault.enc vault          # files you put in vault/ are stored encrypted in vault.enc/
fusermount -u vault                # lock
```

## Asymmetric: encrypt with a key pair

You share the **public** key; only the **private** key can decrypt. Never send the private key to anyone.

### 1. GnuPG / OpenPGP (Ed25519 + Cv25519, or RSA 4096)

```bash
sudo apt install gnupg

# create a key pair (future-default = Ed25519 signing + Cv25519 encryption)
gpg --quick-gen-key "Gresa Hisa <you@example.com>" future-default default 2y
# or RSA:  gpg --quick-gen-key "Gresa Hisa <you@example.com>" rsa4096 default 2y
# or guided menu:  gpg --full-generate-key

gpg --list-keys --keyid-format long                 # show keys
gpg --armor --export you@example.com > public.asc   # share this file
gpg --import friend.asc                             # import someone's public key
gpg --fingerprint friend@example.com                # compare with them by phone/in person

gpg --encrypt --recipient friend@example.com demo.txt        # -> demo.txt.gpg
gpg -o demo.txt -d demo.txt.gpg                              # decrypt with your private key
gpg --encrypt --sign -r friend@example.com demo.txt          # encrypt + sign in one step
```

GPG saves a revocation certificate in `~/.gnupg/openpgp-revocs.d/`. Back it up in case the key is lost or stolen. GUI: `sudo apt install kleopatra`.

### 2. age key pairs (X25519)

```bash
age-keygen -o key.txt                  # prints your public key (age1...)
age-keygen -y key.txt                  # show the public key again
age -r age1PUBLICKEY... -o demo.txt.age demo.txt     # encrypt for someone
age -d -i key.txt -o demo.txt demo.txt.age           # decrypt

# use existing SSH keys instead
age -R ~/.ssh/id_ed25519.pub -o demo.txt.age demo.txt
age -d -i ~/.ssh/id_ed25519 demo.txt.age
```

Post-quantum: age 1.3 or newer has `age-keygen -pq` (hybrid ML-KEM-768 + X25519, keys start with `age1pq1`). Check your version with `age --version`.

### 3. OpenSSL (RSA 4096, Ed25519, CMS)

```bash
# RSA key pair (private key protected with a password)
openssl genpkey -algorithm RSA -pkeyopt rsa_keygen_bits:4096 -aes-256-cbc -out rsa_private.pem
openssl pkey -in rsa_private.pem -pubout -out rsa_public.pem

# RSA-OAEP: only for small data (max ~470 bytes with a 4096-bit key)
openssl pkeyutl -encrypt -pubin -inkey rsa_public.pem -pkeyopt rsa_padding_mode:oaep -pkeyopt rsa_oaep_md:sha256 -in demo.txt -out demo.txt.rsa
openssl pkeyutl -decrypt -inkey rsa_private.pem -pkeyopt rsa_padding_mode:oaep -pkeyopt rsa_oaep_md:sha256 -in demo.txt.rsa

# big files: CMS = RSA protects a random AES-256-GCM key (hybrid encryption)
openssl req -x509 -newkey rsa:4096 -nodes -keyout cms_key.pem -out cms_cert.pem -days 365 -subj "/CN=Gresa"
openssl cms -encrypt -aes-256-gcm -binary -in demo.txt -outform DER -out demo.txt.cms cms_cert.pem
openssl cms -decrypt -binary -inform DER -in demo.txt.cms -inkey cms_key.pem -recip cms_cert.pem
```

Raw RSA can't encrypt large files. Real tools (GPG, age, CMS) always combine asymmetric + symmetric this way.

### 4. SSH keys (Ed25519) — login without passwords

```bash
ssh-keygen -t ed25519 -C "gresa@kali"        # set a passphrase when asked
ssh-copy-id user@server                      # copy public key to a server
ssh user@server
```

If a system can't use Ed25519: `ssh-keygen -t rsa -b 4096`.

## Asymmetric: digital signatures (prove who made a file)

A signature does not hide the file. It proves the file came from the private-key owner and was not changed. You sign with the private key; anyone verifies with the public key.

### 1. GPG

```bash
gpg --detach-sign --armor demo.txt          # -> demo.txt.asc
gpg --verify demo.txt.asc demo.txt          # "Good signature from ..."
```

### 2. minisign (Ed25519)

```bash
sudo apt install minisign
minisign -G                                 # creates minisign.pub + ~/.minisign/minisign.key
minisign -S -m demo.txt                     # -> demo.txt.minisig
minisign -V -p minisign.pub -m demo.txt     # "Signature and comment signature verified"
```

### 3. SSH keys (Ed25519)

```bash
ssh-keygen -Y sign -f ~/.ssh/id_ed25519 -n file demo.txt          # -> demo.txt.sig
echo "gresa@kali $(cat ~/.ssh/id_ed25519.pub)" > allowed_signers
ssh-keygen -Y verify -f allowed_signers -I gresa@kali -n file -s demo.txt.sig < demo.txt
```

### 4. OpenSSL (Ed25519 or RSA-PSS)

```bash
openssl genpkey -algorithm ED25519 -out ed_private.pem
openssl pkey -in ed_private.pem -pubout -out ed_public.pem
openssl pkeyutl -sign -inkey ed_private.pem -rawin -in demo.txt -out demo.sig
openssl pkeyutl -verify -pubin -inkey ed_public.pem -rawin -in demo.txt -sigfile demo.sig

# RSA-PSS with SHA-256 (uses the RSA keys from above)
openssl dgst -sha256 -sign rsa_private.pem -sigopt rsa_padding_mode:pss -out demo.sig demo.txt
openssl dgst -sha256 -verify rsa_public.pem -sigopt rsa_padding_mode:pss -signature demo.sig demo.txt
```

## Hashing: check a file was not changed

A hash is a one-way fingerprint, not encryption: you can't get the file back from it. Same file = same hash; one changed byte = a completely different hash. Built into Kali (coreutils), except BLAKE3.

```bash
sha256sum demo.txt                       # SHA-256
sha512sum demo.txt                       # SHA-512
b2sum demo.txt                           # BLAKE2b
openssl dgst -sha3-256 demo.txt          # SHA-3
sudo apt install b3sum && b3sum demo.txt # BLAKE3 (very fast)

# save and check later (e.g. after a download)
sha256sum demo.txt > demo.txt.sha256
sha256sum -c demo.txt.sha256             # "demo.txt: OK"
```

A hash alone only catches accidents. Against an attacker, also check a signature (previous section), since they can replace both file and hash.

## In code and GUI tools

### Python: cryptography library (AES-256-GCM + Ed25519)

```bash
sudo apt install python3-cryptography
```

```python
import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

# Symmetric: AES-256-GCM (encrypts + detects tampering)
key = AESGCM.generate_key(bit_length=256)
aes = AESGCM(key)
nonce = os.urandom(12)                      # new nonce for EVERY message
ct = aes.encrypt(nonce, b"This is a secret message.", None)
print(aes.decrypt(nonce, ct, None))

# Asymmetric: Ed25519 signature
priv = Ed25519PrivateKey.generate()
sig = priv.sign(b"hello")
priv.public_key().verify(sig, b"hello")     # raises InvalidSignature if wrong
print("signature OK")
```

Never reuse a nonce with the same key in GCM: it breaks the encryption.

### GUI tools

| Tool | Install | What it does |
| --- | --- | --- |
| Kleopatra | `sudo apt install kleopatra` | GPG keys, encrypt, sign, verify with clicks |
| KeePassXC | `sudo apt install keepassxc` | Password manager, encrypted database (AES-256 or ChaCha20, Argon2) |
| VeraCrypt | `.deb` from veracrypt.io | Encrypted containers and drives |
| CyberChef | [gchq.github.io/CyberChef](https://gchq.github.io/CyberChef/) | Learn AES, hashes, encodings in the browser; don't paste real secrets into online tools |

## Avoid: broken or weak (left out above)

| Avoid | Bits | Problem | Use instead |
| --- | --- | --- | --- |
| DES | 56 key, 64 block | Brute-forced in hours | AES-256 |
| 3DES | 168 key (112 effective), 64 block | 64-bit block (Sweet32), NIST disallowed it after 2023 | AES-256 |
| RC4 | 40–2048 key, stream | Biased keystream, banned in TLS and Wi-Fi (WEP) | ChaCha20-Poly1305, AES-GCM |
| Blowfish, `bcrypt` file tool | 32–448 key, 64 block | 64-bit block size | AES-256 |
| CAST5 | 40–128 key, 64 block | 64-bit block (old GPG default) | AES-256 |
| IDEA | 128 key, 64 block | 64-bit block (old PGP) | AES-256 |
| ECB mode (`-aes-256-ecb`) | any | Same input block = same output block, patterns stay visible | GCM, or age/GPG |
| MD5 | 128 output | Collisions in seconds; MD5 password hashes are looked up online (md5decrypt.net) | SHA-256/512, SHA-3, BLAKE2 |
| SHA-1 | 160 output | Real collision shown in 2017 (SHAttered) | SHA-256/512, SHA-3, BLAKE2 |
| RSA 1024 or less | ≤ 1024 key (≈ 80 security) | Too short | Ed25519, RSA 3072/4096 |
| DSA | 1024 key | Too short; disabled in OpenSSH | Ed25519 |
| `openssl enc` without `-pbkdf2` | — | One fast hash round turns password into key, easy to brute-force | add `-pbkdf2 -iter 600000` |
| `zip -e` (ZipCrypto) | 96 internal key | Known-plaintext attacks (bkcrack) | `7z a -p -mhe=on` |
| mcrypt | — | Abandoned since 2007 | age, GPG |
| EncFS | — | 2014 security audit found weaknesses | gocryptfs |
| TrueCrypt | — | Discontinued in 2014 | VeraCrypt |
| `ccrypt -u` | — | Old Unix crypt(1), broken | ccrypt `-e` or age |
| Caesar, ROT13, Vigenère, short-key XOR | tiny | Classical ciphers, broken by hand or in seconds | any tool above |

**Decodify, Base64, Hex, URL encoding, Binary, Brainfuck are not encryption.** Encoding only changes the format; there is no key, so anyone can reverse it. That's exactly what Decodify, dcode.fr and cryptii do. Use them for CTFs and analysis, never to protect data.

Keep an eye on the future: RSA and elliptic curves (incl. Ed25519/X25519) are safe today, but large quantum computers would break them. NIST IR 8547 plans to deprecate them after 2030 and disallow them after 2035 ([summary](https://postquantum.com/security-pqc/nist-ir-8547-final/)). Hybrid post-quantum options already exist, such as `age-keygen -pq`.

## Quick reference

| Tool | Type | Algorithm | Install (apt) | Main command |
| --- | --- | --- | --- | --- |
| age | Symmetric | ChaCha20-Poly1305 + scrypt | `age` | `age -p -o f.age f` |
| GnuPG | Symmetric | AES-256 | `gnupg` | `gpg -c --cipher-algo AES256 f` |
| 7-Zip | Symmetric | AES-256 | `7zip` | `7z a -p -mhe=on x.7z f` |
| scrypt | Symmetric | AES-256 + HMAC | `scrypt` | `scrypt enc f f.enc` |
| OpenSSL enc | Symmetric | AES-256-CBC + PBKDF2 | `openssl` | `openssl enc -aes-256-cbc -pbkdf2 -iter 600000 -in f -out f.enc` |
| ccrypt | Symmetric | Rijndael-256 CFB | `ccrypt` | `ccrypt -e f` |
| LUKS2 | Symmetric (disk) | AES-256-XTS + Argon2id | `cryptsetup` | `cryptsetup luksFormat /dev/sdX` |
| VeraCrypt | Symmetric (container) | AES / Serpent / Twofish | `.deb` download | `veracrypt` |
| gocryptfs | Symmetric (folder) | AES-256-GCM | `gocryptfs` | `gocryptfs -init dir.enc` |
| GnuPG | Asymmetric | Ed25519/Cv25519 or RSA 4096 | `gnupg` | `gpg -e -r name f` |
| age | Asymmetric | X25519 (or ML-KEM hybrid) | `age` | `age -r age1... -o f.age f` |
| OpenSSL | Asymmetric | RSA-OAEP, CMS, Ed25519 | `openssl` | `openssl cms -encrypt -aes-256-gcm ...` |
| OpenSSH | Asymmetric | Ed25519 | `openssh-client` | `ssh-keygen -t ed25519` |
| minisign | Signature | Ed25519 | `minisign` | `minisign -S -m f` |
| sha256sum | Hash | SHA-256 | built in | `sha256sum -c f.sha256` |

## Sources

- [ccrypt man page](https://manpages.opensuse.org/Leap-15.6/ccrypt/ccrypt.1.en.html) (cipher, no integrity, `-u` broken)
- [age-keygen man page, Debian](https://manpages.debian.org/unstable/age/age-keygen.1.en.html) (`-pq` option)
- [VeraCrypt downloads](https://veracrypt.io/en/Downloads.html)
- [NIST IR 8547 final, summary](https://postquantum.com/security-pqc/nist-ir-8547-final/)
- [OpenSSL 3.5 genpkey docs](https://docs.openssl.org/3.5/man1/openssl-genpkey) (ML-KEM, ML-DSA)
- [NIST PQC forum: FIPS 206 status](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/1HXzjlMUU6Y/m/KNSPqC02BgAJ) (FN-DSA still in approval, April 2026)
- Commands tested on Linux with GnuPG 2.4, OpenSSL 3.0, age 1.1, 7-Zip 23.01, scrypt, ccrypt 1.11, gocryptfs, minisign 0.11 and cryptsetup (LUKS format only). Not tested here: VeraCrypt, LUKS open/mount, `age-keygen -pq`

---

<div align="center">

**Author | Gresa Hisa**

</div>
