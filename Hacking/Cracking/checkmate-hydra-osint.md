# Credential Discovery with hydra + OSINT — "Checkmate"

**Platform:** TryHackMe (Checkmate) · **Topic:** multi-level login brute-forcing

## hydra against web login forms
```bash
hydra -l USER -P wordlist.txt TARGET http-post-form \
  "/login:username=^USER^&password=^PASS^:Invalid credentials."
```
- Level 1 (`firewall.thm:5001`): default creds failed → hydra found `admin:12345`.
- Level 2 (`jobs.thm:5002`): keyword wordlist → `marco:excellence`.
- Level 3 (`social.thm:5003`): mutated/CeWL wordlist + `cupp -i` personal details.

## Confirming a hit vs false positive
App returned **302 for both** success and failure → distinguish by the
`Location` header (`/?err=1` = fail vs a success path), or by response **byte size**
(e.g. 3101 bytes fail vs 189 bytes success). Submit answers in the left THM field.

## Filename-as-hash trick (Level 4)
Profile pic renamed to `SHA256(original_filename)`. Stored value was **63 hex chars**
(one short of 64) because the platform strips a leading zero → pad back to `0d34a...`
before cracking. Standard hashcat brute-force chokes on the non-standard length.

## SSH reuse (Level 5)
Pattern `CapitalKeyword + Year + !` (e.g. `Excellence2024!`), hydra straight at SSH.

---

<div align="center">

**Author | Gresa Hisa**

</div>
