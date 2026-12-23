# Hydra Cheat Sheet (with explanations)

`hydra` is a login brute-forcer: it takes a username (or list of usernames), a password list, and a target service, and it tries combination after combination until something logs in successfully (or the list runs out). It does this in parallel ("parallelized"), meaning it fires off many attempts at once instead of one at a time, which is why it's fast compared to doing it by hand.

This file explains not just *what* each flag does, but *why* it's there and what's actually happening on the wire when you use it. For lab/CTF and authorized pentest use only (DVWA, Metasploitable, HTB, THM, etc.) — see the Scope note at the bottom.

---

## The core idea, in plain terms

A login form (web, SSH, FTP, whatever) takes two things: a username and a password. It responds with either "yes, you're in" or "no, try again." Hydra automates the "try again" loop:

1. Pick a username (from `-l`/`-L`).
2. Pick a password (from `-p`/`-P`).
3. Send that pair to the target using the right protocol (`ssh`, `ftp`, `http-post-form`, etc. — each protocol talks to the target differently, which is why hydra has a separate "module" for each one).
4. Look at the response and decide: did that work or not?
5. If not, repeat with the next password. If the password list runs out, move to the next username.

Everything below is really just: how do you tell hydra *which* usernames, *which* passwords, *how fast* to try them, *which* protocol to speak, and *how* to recognize success vs. failure.

---

## Basic Syntax

```
hydra [LOGIN OPTIONS] [PASSWORD OPTIONS] [-options] <target> <service>://<path> [MODULE-OPTIONS]
```

Broken down:
- **LOGIN OPTIONS** — tells hydra which username(s) to try
- **PASSWORD OPTIONS** — tells hydra which password(s) to try
- **-options** — general behavior flags (speed, output, stop conditions, etc.)
- **target** — the IP address or hostname of the machine you're attacking
- **service** — which protocol module to use (ssh, ftp, http-post-form, etc.) — this tells hydra *how to talk* to the target
- **MODULE-OPTIONS** — extra settings specific to that protocol (mainly used by the HTTP form modules, explained in detail below)

You'll also see the combined URL form, which is just the service and target glued together:
```
hydra [options] <service>://<target>[:port]/<module-opts>
```
Both forms do the same thing — pick whichever is easier to read for the command you're writing.

---

## Login & Password Options — choosing what to guess

| Flag | What it does | Why you'd use it |
|------|---------------|-------------------|
| `-l LOGIN` | Try exactly one username | You already know the username (e.g. `admin`, `msfadmin`) and only need to crack the password |
| `-L FILE` | Try every username in a file, one per line | You don't know the username either, or want to try several common ones |
| `-p PASS` | Try exactly one password | Rare — usually used for testing that your command syntax works |
| `-P FILE` | Try every password in a file, one per line | The normal case — point this at a wordlist like `rockyou.txt` |
| `-C FILE` | Use a file of `login:pass` pairs instead of separate lists | When you have *specific combinations* to try (e.g. leaked credential pairs) rather than every username × every password. Note: `-C` overrides and disables `-l/-L/-p/-P` entirely |
| `-e nsr` | Also automatically try: `n` = blank/empty password, `s` = password same as the username, `r` = username reversed as the password | Cheap "freebie" guesses — lots of real accounts use these lazy patterns, so it's worth 3 extra tries per account for almost no cost |
| `-u` | Loop through all usernames first for each password, instead of the default (all passwords first for each username) | Useful against systems that lock an account after N failed attempts — spreading attempts across many usernames avoids tripping one account's lockout |
| `-x MIN:MAX:CHARS` | Generate passwords on the fly from a character set and length range, instead of reading a wordlist (e.g. `-x 4:6:aA1` = all combinations from 4 to 6 characters using lowercase, uppercase, and digits) | Only when you have no useful wordlist and want brute-force by pattern — this gets huge very fast, so only use it for short lengths |

**Why `-P` matters so much:** the quality of your password list is usually what makes or breaks the attack — Hydra itself is just the delivery mechanism. `rockyou.txt` is a famous list of ~14 million real passwords leaked from a 2009 breach, which is why it's the default go-to for labs.

It's often compressed on Kali, so you have to unzip it before `-P` can read it:
```
sudo gunzip /usr/share/wordlists/rockyou.txt.gz
```
(`gunzip` removes the `.gz` and leaves you a plain `rockyou.txt` in the same folder.)

---

## Performance & Control — how hard and how fast to hit the target

| Flag | What it does | Why / caution |
|------|---------------|----------------|
| `-t N` | Number of parallel connections ("tasks"/threads). Default is 16 | More threads = more guesses per second, but also more load on the target and more likely to trigger lockouts or get dropped. **Use `-t 4` for SSH/FTP** — these protocols often rate-limit or ban you if you hammer them, and SSH in particular is slow to negotiate per-connection so high thread counts often just cause errors, not speed |
| `-T N` | Same idea as `-t`, but across multiple *targets* at once (used with `-M`) | Only relevant when attacking a list of hosts, not one |
| `-w N` | How many seconds to wait for a response before giving up on that attempt | Raise this if the target is slow and you're seeing false "no response" failures |
| `-W N` | Seconds to wait between establishing new connections per thread | A gentler, slower pace — use if the target is rate-limiting you |
| `-f` | Stop the whole run the instant ONE valid login is found (for a single target) | Saves time when you just need proof-of-concept, not every valid account |
| `-F` | Same as `-f` but for multi-target (`-M`) runs — stop everything, everywhere, on the first hit | Used when you're scanning many hosts and just need one win |
| `-s PORT` | Use a non-standard port (e.g. SSH running on 2222 instead of 22) | Services aren't always on their default port |
| `-S` | Force the connection over SSL/TLS | Needed for HTTPS targets or SSL-wrapped services |
| `-V` | "Verbose" — print every single login:password pair as it's tried | Good for watching progress and confirming your syntax is actually sending what you think it is |
| `-vV` | Even more verbose output | For deep debugging |
| `-d` | Debug mode — shows internal protocol-level detail | For when something's silently failing and you need to see exactly what's being sent/received |
| `-o FILE` | Write any found credentials to this file | So you don't lose a hit buried in scrollback |
| `-b FORMAT` | Output format for `-o`: `text`, `json`, or `jsonv1` | `json` is easier to parse programmatically later |
| `-M FILE` | Attack a list of targets (one IP/host per line) instead of one | For scanning a whole subnet with the same creds |
| `-R` | Resume a previous run that got interrupted (reads `./hydra.restore`) | If you Ctrl-C'd or the terminal died mid-run, this picks up roughly where it left off instead of starting over |
| `-I` | Ignore any existing restore file and start completely fresh | Use when you want a clean run and an old restore file is lying around |
| `-O` | Use old/legacy SSL compatibility mode | For ancient services that don't speak modern TLS properly |
| `-4` / `-6` | Force IPv4 or IPv6 | Mostly only matters if the target resolves to both and you need to pick one |

**Rule of thumb on speed:** web login forms (`http-post-form` etc.) can usually tolerate much higher `-t` (16-64) because each HTTP request is cheap and independent. Stateful protocols like SSH and FTP (which do a real handshake/login session per attempt) get unhappy fast — keep those at `-t 4` or lower, especially against old/fragile lab VMs like Metasploitable.

---

## Service / Module Names — "how do I talk to this thing"

Each of these tells hydra which protocol handler to use. Think of it as "hydra, speak FTP to this target" vs. "hydra, speak SSH to this target" — the actual network conversation (handshake, login packet format, how a failure looks) is completely different between them, so hydra needs to know which one to use.

```
ssh          ftp          ftps         telnet       telnets
http-get     http-post    http-head
http-get-form http-post-form
https-get    https-post   https-get-form https-post-form
http-proxy   http-proxy-urlenum
smb          smb2         rdp          vnc
mysql        postgres     mssql        oracle       mongodb       redis
smtp         smtp-enum    pop3         imap         nntp
snmp         ldap2        ldap3        rlogin       rsh          rexec
sip          cisco        cisco-enable  vmauthd     xmpp
teamspeak    svn          icq          irc          pcanywhere
```

You don't need to memorize all of these — just know the ones relevant to what you're attacking. The two you'll use constantly in web-app labs (like DVWA) are `http-post-form` and `http-get-form`, covered in detail below.

See what your installed hydra supports, and get per-module help:
```
hydra -h                    # full flag reference
hydra -U http-post-form     # usage/help specific to the http-post-form module
```
(`-U` = "usage" for that module — every module has its own quirks and this prints them.)

---

## Service Examples — explained

### SSH
```
hydra -l admin -P rockyou.txt ssh://192.168.150.129 -t 4
hydra -L users.txt -P pass.txt 192.168.150.129 ssh -t 4 -V
```
First line: try username `admin` against every password in `rockyou.txt`, over SSH, at 192.168.150.129, with only 4 parallel attempts (because SSH is sensitive to load). Second line: same idea but trying every combination of usernames in `users.txt` against passwords in `pass.txt`, and showing each attempt live with `-V`.

### FTP
```
hydra -L users.txt -P pass.txt ftp://192.168.150.165 -t 4
hydra -l msfadmin -p msfadmin 192.168.150.129 ftp
```
FTP (File Transfer Protocol) has its own username/password login, separate from SSH. The second example tries a *single* known pair (`msfadmin:msfadmin` — the default Metasploitable creds) just to confirm the connection logic works, rather than brute-forcing.

Your earlier command used the **same file** for both `-L` and `-P`:
```
sudo hydra -L username.txt -P username.txt ftp://192.168.150.165 -t 4 -O
```
This tries every entry in `username.txt` as a username AND every entry as a password — effectively a full cross-product of that one list against itself. That's a valid technique if the list is a set of *plausible usernames that might also be reused as passwords*, but if you specifically wanted "password equals username" (not every combination), `-e s` is the precise way to say that — it's one extra attempt per username instead of N×N attempts.

### Telnet
```
hydra -l admin -P pass.txt telnet://192.168.150.129 -t 4
```
Telnet is an old, unencrypted remote-login protocol (think: SSH's insecure ancestor). Still found on legacy/lab boxes.

### SMB
```
hydra -l administrator -P pass.txt smb://192.168.150.129
```
SMB is the Windows file-sharing / network-login protocol. `administrator` is the default built-in Windows admin account name — a natural first guess.

### RDP
```
hydra -l administrator -P pass.txt rdp://192.168.150.129 -t 1
```
RDP = Remote Desktop Protocol (Windows remote GUI login). Notice `-t 1` — RDP is extremely sensitive to concurrent attempts and will often lock out or just break under any real parallelism, so it's kept to one thread.

### MySQL / Postgres / MSSQL
```
hydra -l root -P pass.txt mysql://192.168.150.129
hydra -l postgres -P pass.txt postgres://192.168.150.129
hydra -l sa -P pass.txt mssql://192.168.150.129
```
These attack the database server's own login directly (not a web app sitting in front of it). `root`, `postgres`, and `sa` are each database engine's default admin account name — MySQL's root, PostgreSQL's postgres superuser, and MSSQL's `sa` ("system administrator").

### VNC (no username)
```
hydra -P pass.txt vnc://192.168.150.129
```
VNC (remote screen-sharing) traditionally has *no username at all* — just a password — so there's no `-l`/`-L` here at all, only `-P`.

### SMTP / POP3 / IMAP
```
hydra -l user@site -P pass.txt smtp://mail.target -S
hydra -l user -P pass.txt pop3://192.168.150.129
hydra -l user -P pass.txt imap://192.168.150.129
```
These are email protocols: SMTP (sending mail — the `-S` here forces SSL since most mail servers require encrypted auth), POP3 and IMAP (retrieving mail).

### SNMP
```
hydra -P community.txt snmp://192.168.150.129
```
SNMP (used to monitor/manage network devices) doesn't use a username/password pair — it uses a "community string" that acts like a shared password, which is why this only needs `-P`, pointed at a wordlist of common community strings (`public`, `private`, etc.).

---

## HTTP Form Attacks — the one you'll use most against web apps

Web login forms don't have a built-in "login protocol" the way SSH or FTP do — they're just a web page that happens to POST (or GET) a username and password to a URL and then show you either a logged-in page or an error message. Hydra's `http-post-form`/`http-get-form` modules work by literally mimicking that HTTP request and then inspecting the response text to guess whether it worked.

### `http-post-form` structure

The module option string has **three parts separated by colons**:

```
"<path>:<POST body with ^USER^ and ^PASS^>:<condition>"
```

1. **path** — the URL the form submits to (e.g. `/dvwa/login.php`)
2. **body** — the exact POST data the form sends, with hydra's placeholders `^USER^` and `^PASS^` dropped in wherever the username/password normally go. Hydra substitutes the real guesses into these two tokens on every attempt.
3. **condition** — how hydra decides pass/fail by inspecting the response:
   - `F=string` → this is a **failure** indicator. If the response contains this string, hydra marks the attempt as failed. (So a *hit* is when the response does **NOT** contain it.)
   - `S=string` → this is a **success** indicator. A hit is when the response **DOES** contain this string.
   - `S=H:Location:...` → instead of body text, match against a response *header* — useful when a successful login causes an HTTP redirect (a `Location:` header) rather than changed page text.

You only need one of `F=` or `S=` — pick whichever string is more reliable (a word that appears *only* on failure, or *only* on success).

### DVWA example (your command)
```
hydra -l admin -P rockyou.txt 192.168.150.129 http-post-form \
"/dvwa/login.php:username=^USER^&password=^PASS^&Login=Login:F=incorrect"
```
Walking through it: hydra POSTs to `/dvwa/login.php` with a body of `username=admin&password=<guess>&Login=Login` (that's the exact form data DVWA's login page sends when you click Login), and checks each response for the word "incorrect" (DVWA shows "Username and/or password incorrect" on a failed login). No "incorrect" in the response = hydra thinks you're in.

### DVWA with CSRF token + session cookie
DVWA's login form also includes a hidden `user_token` field (anti-CSRF protection) and ties the login attempt to a `PHPSESSID` session cookie. If the app checks that token, a plain brute-force POST without it will fail every single time — not because the password is wrong, but because the request itself is rejected. So you add the cookie and a token to the body, plus a `H=Cookie:` segment to send the matching cookie header:
```
hydra -l admin -P rockyou.txt 192.168.150.129 http-post-form \
"/dvwa/login.php:username=^USER^&password=^PASS^&Login=Login&user_token=TOKEN:F=incorrect:H=Cookie: PHPSESSID=YOURSESSID; security=low"
```
Here `TOKEN` and `YOURSESSID` are placeholders you'd replace with values pulled from a real browser request to that page (see "Finding the POST parameters" below).

**The catch:** DVWA (and most real apps) rotates the CSRF token on every page load, so a token you grabbed once goes stale almost immediately — meaning this static approach only really works if DVWA's "Security Level" is set to **Low** (which relaxes or removes token checking). For apps where the token genuinely changes per request, Hydra isn't really the right tool — you'd want Burp Suite's Intruder (which can fetch a fresh token before each attempt) or a small custom script.

### `http-get-form` (GET params)
```
hydra -l admin -P pass.txt 192.168.150.129 http-get-form \
"/login:user=^USER^&pass=^PASS^:F=Invalid"
```
Same idea as `http-post-form`, but for login forms that send credentials as URL query parameters via GET instead of POST — same three-colon-part structure (path:params:condition).

### HTTPS form
```
hydra -l admin -P pass.txt target.com https-post-form \
"/login:username=^USER^&password=^PASS^:S=Logout"
```
Identical syntax, just the `https-` prefix module (or add `-S` to force SSL on the http module). This example uses `S=Logout` instead of `F=`: it treats seeing the word "Logout" in the response as proof you're logged in (since a logout link/button normally only appears once authenticated).

### HTTP Basic Auth
```
hydra -l admin -P pass.txt 192.168.150.129 http-get /admin/
hydra -l admin -P pass.txt "http-get://192.168.150.129/admin/"
```
This is different from the form attacks above — "HTTP Basic Auth" is the browser's native username/password popup (no custom form, no HTML page), used by some admin panels. Both lines do the same thing in the two syntax styles hydra accepts.

### Extra form module options

You can tack more colon-separated segments onto the module string:

| Opt | What it does |
|-----|---------------|
| `H=Header: value` | Add or override a request header — most commonly used to send a `Cookie:` header (session ID, security-level cookie) or a custom `User-Agent:` |
| `C=/path` | Tell hydra to first GET this page (to pick up a cookie or token) before sending each login attempt |
| `S=` / `F=` | Success / failure condition, same meaning as above |

---

## Finding the POST parameters (don't guess — capture the real request)

Before you can write an accurate `http-post-form` string, you need to know exactly what the real login form sends. Guessing field names wrong is the #1 reason these commands silently fail (every attempt looks like "failure" because the request itself is malformed).

- **Browser DevTools → Network tab**: open it, submit the login form once (with a wrong password is fine), and look at the request that gets sent — copy the exact field names (`username`, `password`, `Login`, etc.) and note the exact error text that comes back.
- **Burp Suite**: proxy your browser through Burp, submit the login, and inspect the captured request/response in detail — this also shows you cookies and any hidden token fields.

Whatever failure (or success) text you pick for `F=`/`S=` must be **exact and case-sensitive**, and it must appear **only** in that one outcome — if the same word shows up on both success and failure pages, your condition won't work and hydra will report either everything or nothing as a hit.

---

## Legacy SSH Algorithms (for old lab boxes like Metasploitable)

This isn't a hydra flag — it's a normal `ssh` client flag, used *after* hydra finds a working password, to manually log in and confirm it. Old boxes like Metasploitable run ancient SSH servers that only offer outdated algorithms (like `ssh-rsa`) that modern SSH clients disable by default for security. Forcing them back on lets you connect at all:
```
ssh -o HostKeyAlgorithms=+ssh-rsa -o PubkeyAcceptedAlgorithms=+ssh-rsa msfadmin@192.168.150.129
```
- `-o HostKeyAlgorithms=+ssh-rsa` → allow the old `ssh-rsa` algorithm for verifying the server's identity
- `-o PubkeyAcceptedAlgorithms=+ssh-rsa` → allow it for key-based auth too
- The `+` means "add this to the allowed list" rather than replacing it entirely

If a hydra SSH module itself errors against such an old target, try `-O` (legacy SSL compatibility) or fall back to another tool like `ncrack` or `medusa`, which sometimes handle ancient protocol versions more gracefully.

---

## Output, Resume & Housekeeping

```
hydra -l admin -P rockyou.txt ssh://target -o found.txt -b json   # save any hits to found.txt as JSON
hydra -R                                                          # resume a run that got interrupted
cat hydra.restore                                                 # the restore-state file hydra writes, in the current directory
```
If you Ctrl-C a long-running hydra attack, it leaves a `hydra.restore` file behind so you can pick up roughly where it left off with `-R`, instead of re-trying everything from the start.

---

## Practical Tips (the "why things go wrong" section)

- **Threads:** web form attacks can usually run fast (`-t 16-64`) because each HTTP request is cheap and stateless. SSH/FTP/RDP keep slow and low (`-t 4` or even `-t 1`) because they're stateful handshakes and old lab VMs especially will choke, drop connections, or ban you under load.
- **`-f`** stops the whole attack the moment one valid credential is found — use it when you just need proof a password works, not a full list of every valid account.
- **`-V`** shows you every pair being tried live, which is the easiest way to sanity-check your command is actually doing what you think.
- **`-e nsr`** is nearly free (3 extra guesses per account) and catches surprisingly common lazy setups: blank passwords, password==username, and username spelled backwards.
- **Combo lists (`-C user:pass`)** beat brute-forcing every username against every password when you already have specific leaked or likely pairs — it's N attempts instead of N×M.
- **Always validate your condition string first**: try your form command once with a password you *know* is correct, confirm hydra reports it as a success, before letting it run against the whole wordlist. Otherwise you might burn hours on a `F=`/`S=` string that was wrong from the start.
- **Watch for false positives/negatives from rate-limiting**: if a web app starts throwing up a CAPTCHA, a WAF block page, or an account lockout message after too many attempts, that text can accidentally match (or stop matching) your `F=`/`S=` condition — making every subsequent attempt look like a false "success" or false "failure." If results look too good (or too bad) to be true, check the raw response with `-d`.
- **Scope:** only ever run this against systems you own, or that you have explicit written authorization to test (your own lab VMs, DVWA, Metasploitable, HTB/THM boxes). Running this against anything else is illegal in essentially every jurisdiction.

---

<div align="center">

**Author | Gresa Hisa**

</div>
