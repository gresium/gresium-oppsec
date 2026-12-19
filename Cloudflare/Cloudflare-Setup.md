# README: domain, website and mail on Cloudflare

Last updated 10.12.2026.

This README explains the whole setup, step by step, from an empty Cloudflare account to a live website on its own domain that is hardened, has secure mail, and is watched by alerts. For every step it says what the thing is, why it's there, where to find it in the dashboard, how to set it exactly, and how to check that it worked.

All values are placeholders. Never put real IPs, addresses, account IDs, tokens or the private mailbox in here.

| Placeholder | Stands for |
|---|---|
| `your-domain.com` | the domain |
| `www.your-domain.com`, `mta-sts.your-domain.com` | the two subdomains in use |
| `your-site-worker` | the Worker that serves the website |
| `mta-sts` | the small Worker that serves the mail policy |
| `contact@your-domain.com`, `info@your-domain.com` | public addresses (they only forward) |
| `your-address@proton.me` | private Proton mailbox, never published |
| `203.0.113.10`, `2001:db8::1` | example server addresses (documentation ranges, not real) |
| `YYYYMMDD` | a date used as an ID |

Plan: Free. Everything here works on it.

How to read the menu paths:
- "Account ->" means the account home after login. The left sidebar there has Workers & Pages (under Compute), Domain Registration, Alerts (older name: Notifications), Zero Trust, Manage Account.
- "Domain ->" means: in the account home, click the domain first. The left sidebar then has Overview, DNS, SSL/TLS, Security, Rules, Email, Workers Routes, Scrape Shield, Speed, Caching.
- "Profile" is the person icon at the top right.
- Cloudflare renames and moves menus from time to time. If something isn't where this says, type its name into the search bar at the top of the dashboard.

## Contents

Part 1: Going live
1. What you need
2. Cloudflare account and 2FA
3. The website files
4. Creating the Worker, uploading and deploying
5. Getting the domain
6. DNS: how it works here
7. Putting the site on the domain
8. www and the redirects

Part 2: Hardening the website
9. HTTPS, TLS and certificates
10. HSTS and HSTS preload
11. CAA records
12. Firewall rules (custom WAF rules)
13. Rate limiting
14. Bot protection, DDoS, Scrape Shield
15. security.txt
16. Speed, caching and other zone settings

Part 3: Domain and email
17. Domain lock, DNSSEC, WHOIS, auto-renew
18. Receiving email: Email Routing to Proton
19. SPF, DKIM and DMARC
20. MTA-STS and TLS-RPT
21. Sending mail as your domain (when needed)

Part 4: Watching it and protecting yourself
22. Alerts
23. Monitors (custom SQL alerts)
24. Reading Security Events and Analytics
25. What to do when an alert comes in
26. Zero Trust on your own devices
27. Account hygiene
28. Emergencies

Part 5: Reference
29. Things not to click
30. How to check everything
31. Troubleshooting
32. Changing the site later
33. Maintenance
34. Checklist
35. Every setting: where it is and its value
36. Terms

---

# Part 1: Going live

## 1. What you need

- A Cloudflare account. The Free plan covers everything here.
- The website files (HTML, CSS, JS, images). Section 3.
- A domain, or a payment card to buy one through Cloudflare. Section 5.
- An authenticator app on the phone (Proton Pass, 2FAS, Google or Microsoft Authenticator) for two-factor login.
- A mailbox that receives the domain's mail. Here: Proton.
- For uploads from the command line: Node.js.

Installing Node.js (only for the command-line way):
1. Open `nodejs.org`, download the LTS version for Windows, run the installer with the default options.
2. Close and reopen PowerShell.
3. Check: `node -v` and `npx -v` both print a version number.

`npx` runs tools like Wrangler (Cloudflare's command-line tool) without installing them permanently. The first run downloads Wrangler, which takes a moment.

## 2. Cloudflare account and 2FA

What it is: the Cloudflare account holds the website, the domain, DNS and every security setting. 2FA (two-factor authentication) means logging in needs a code from your phone as well as the password.

Why: whoever gets into this account can switch off every protection in these notes, move the domain, or replace the website. It's the single most important thing to protect.

How:
1. Go to `dash.cloudflare.com` and sign up with email and password (or with Google/GitHub/Apple).
2. Confirm the email address from the mail Cloudflare sends.
3. Click the person icon at the top right → Profile.
4. Open Authentication → Two-Factor Authentication → Set up.
5. Choose "Mobile app authentication". A QR code appears.
6. Open the authenticator app, add an account, scan the QR code.
7. Type the 6-digit code the app shows into Cloudflare and confirm.
8. Cloudflare now shows backup codes. Save them in a password manager or print them. If the phone is lost, these are the only way back in.
9. Optional: on the same page, add a hardware security key (YubiKey) as a second method.

If you log in with Google, GitHub or Apple (SSO), Cloudflare uses that provider's login, so 2FA has to be turned on at that provider instead.

## 3. The website files

What it is: this guide assumes a static site. Static means the files are sent to the browser exactly as they are: HTML, CSS, JavaScript, images, with no server code, database, login or forms. That matters for security: a static site only ever needs GET requests for a handful of file types, so the firewall rules in section 12 can block everything else.

### 3.1 The folder

Keep two folders apart: a working folder where you edit, and a clean upload folder that contains only what the public may see. A typical upload folder:

```
deploy/
  wrangler.jsonc
  public/
    index.html
    main.js          (example names)
    style.css
    logo.png
    favicon.ico
    robots.txt
    _headers
```

| File | What it does | Notes |
|---|---|---|
| `index.html` | the page at `https://your-domain.com/` | must be directly in `public`, not in a subfolder, or the site shows up blank or 404 |
| scripts and stylesheets | behaviour and look | keep them as separate files; the CSP below blocks inline scripts and styles on purpose |
| images and icons | pictures, the browser tab icon, the phone home-screen icon | browsers request `/favicon.ico` even if the HTML doesn't link it |
| `robots.txt` | tells search engines what they may index | see below |
| `_headers` | security headers Cloudflare adds to every response | 3.2 |
| `wrangler.jsonc` | tells Wrangler which Worker and which folder | section 4; it sits next to `public`, not inside |

`robots.txt`, simplest version, allowing everything:

```
User-agent: *
Allow: /
```

What must never be in `public`: Word files, zip archives, backups (`.bak`), notes, temporary files, editor folders like `.vscode`. Everything in that folder is public on the internet, and file names can be guessed.

### 3.2 Security headers

What it is: `_headers` is a plain text file Cloudflare reads when the site is uploaded. For every path it matches, it adds the listed HTTP headers to the response. These headers tell the browser what the page is allowed to do, which blocks most attacks on visitors.

A strict example for a static site:

```
/*
  Content-Security-Policy: default-src 'none'; img-src 'self'; style-src 'self'; script-src 'self'; connect-src 'self'; base-uri 'none'; form-action 'none'; frame-ancestors 'none'
  X-Content-Type-Options: nosniff
  X-Frame-Options: DENY
  Referrer-Policy: no-referrer
  Permissions-Policy: camera=(), microphone=(), geolocation=(), payment=(), usb=()
  Cross-Origin-Opener-Policy: same-origin
  Cross-Origin-Resource-Policy: same-origin
  X-Permitted-Cross-Domain-Policies: none
```

How the format works: the first line is a path pattern (`/*` = every path). The lines under it, indented by two spaces, are `Name: value` headers.

The Content-Security-Policy (CSP), part by part:

| Part | What it does | Why |
|---|---|---|
| `default-src 'none'` | by default the page may load nothing | everything allowed is listed explicitly; anything forgotten stays blocked |
| `img-src 'self'` | images only from the site itself | no tracking pixels or injected images |
| `style-src 'self'` | CSS only from files on the site | injected styles can't change the page |
| `script-src 'self'` | scripts only from files on the site, no inline scripts | the main protection against cross-site scripting (XSS) |
| `connect-src 'self'` | the page may only fetch data from the site itself | a script that got in can't send data elsewhere; if the page needs an outside API, add exactly that address here (for example `https://api.example.com`) |
| `base-uri 'none'` | no `<base>` tag allowed | an injected base tag can't redirect all links |
| `form-action 'none'` | forms can't send anywhere | a fake login form couldn't send data |
| `frame-ancestors 'none'` | no other site may show this page in a frame | stops clickjacking |

The other headers:

| Header | What it does |
|---|---|
| `X-Content-Type-Options: nosniff` | the browser doesn't guess file types, so a text file can't run as a script |
| `X-Frame-Options: DENY` | older form of the frame protection, for older browsers |
| `Referrer-Policy: no-referrer` | leaving the site doesn't tell the next site where you came from |
| `Permissions-Policy` | the page can never ask for camera, microphone, location, payment or USB |
| `Cross-Origin-Opener-Policy` / `-Resource-Policy` | other sites can't reach into the page or load its files |
| `X-Permitted-Cross-Domain-Policies: none` | closes an old Flash/PDF attack path |

HSTS is not needed in this file: Cloudflare sends it (section 10).

Check: `curl.exe -sI https://your-domain.com` must list these headers (section 30), and securityheaders.com should give an A or A+. If something on the page stops working after adding the CSP, press F12 -> Console: blocked items show up as red errors naming what was blocked. Allow only that one address in the matching part.

### 3.3 Safe habits for the page's code

- Data loaded from anywhere else (an API, a feed) is put into the page as text (`textContent`), never as HTML (`innerHTML`). Otherwise text containing HTML could run as code on the site.
- Requests to outside services get a timeout, so a slow service can't hang the page.
- No email address written plainly in the HTML. Spam bots read page sources, and Cloudflare's Email Address Obfuscation (section 14) doesn't reach files a Worker serves directly. Two common ways around it:
  - Link to security.txt (section 15) or a contact page instead of a `mailto:` link.
  - Put the address together in the browser. Example: in the HTML, `<a id="mail" href="/.well-known/security.txt">Contact</a>`; in the site's script file:

    ```js
    const a = document.getElementById('mail');
    if (a) a.href = 'mailto:' + 'hello' + '\u0040' + ['example', 'com'].join('.');
    ```

    The complete address never appears in the source, and without JavaScript the link falls back to security.txt.
- No secrets in any file: no API keys, tokens or passwords. Everything in `public` can be downloaded by anyone.

### 3.4 Before uploading

1. Open `index.html` directly in the browser (double-click). Layout, images and scripts should work.
2. Check the file types used. Only those allowed in firewall rule 4 load later (section 12); add any other type there first.
3. Check that `public` contains only files meant for the public.

## 4. Creating the Worker, uploading and deploying

What it is: a Worker is a small program that runs on Cloudflare's servers around the world. A Worker with static assets is simply a Worker whose job is to hand out your files. It's free, fast, and doesn't need a server of your own. Every Worker first gets a test address on `workers.dev`.

How, from the dashboard:
1. Account level → Workers & Pages (in the sidebar under Compute) → Create.
2. Choose the option to upload static files / your own assets. (The create screen also offers "Start with Hello World" and "Import a repository"; the names shift a bit between dashboard versions.)
3. Cloudflare suggests a random name like `adjective-noun-1234`. Keep it or type your own, e.g. `your-site-worker`.
4. Drag the contents of the `public` folder (or the folder itself) into the upload area.
5. Click Deploy.
6. When it's done, Cloudflare shows an address like `your-site-worker.<account-name>.workers.dev`. Open it: the site should load.

How, from the command line (alternative, handy for updates):
1. Put a file `wrangler.jsonc` next to the `public` folder:

```jsonc
{
  "name": "your-site-worker",
  "compatibility_date": "2026-12-01",
  "assets": { "directory": "./public" },
  "workers_dev": false,
  "preview_urls": false
}
```

`name` is the Worker's name, `assets.directory` the folder to upload, and `compatibility_date` just pins the runtime version (any recent date works). `workers_dev` and `preview_urls` set to false keep the test addresses off; without them every deploy switches them back on (see "Deploying updates safely" below).

2. Open PowerShell in that folder and log in once (a browser window opens to confirm):

```powershell
npx wrangler login
```

3. Upload:

```powershell
npx wrangler deploy
```

It prints the `workers.dev` address at the end. `npx wrangler dev` runs the site locally first if you want to test.

Updating the site later: in the dashboard, open the Worker and upload a new version; on the command line, change the files and run `npx wrangler deploy` again. The live site switches over in seconds.

Other ways that work too: Cloudflare Pages (Workers & Pages → Create → Pages, then drag and drop or connect a GitHub repo so every push deploys). Same result, slightly different menus.

The `workers.dev` address is only for testing. Once the site is on its own domain it gets switched off (section 7), because it bypasses every security rule.

### Deploying updates safely

What: uploading a new version of the site to the existing Worker.

Why with care: two things can go wrong. The working folder may contain private files that must not go online, and a plain `wrangler deploy` turns the workers.dev and preview addresses back on, which bypass every firewall rule.

The full `wrangler.jsonc`, line by line:

| Line | Meaning |
|---|---|
| `"name": "your-site-worker"` | the exact name of the existing Worker (Account -> Workers & Pages). A different name creates a second, new Worker |
| `"compatibility_date"` | which runtime version to use; any recent date |
| `"assets": { "directory": "./public" }` | the folder that gets uploaded, and only that folder |
| `"workers_dev": false` | keeps `your-site-worker.<account>.workers.dev` off |
| `"preview_urls": false` | keeps preview addresses off |

No `routes` line is needed: the custom domain is attached in the dashboard (section 7) and a deploy leaves it alone. Wrangler prints "No targets deployed" for that reason; that's expected.

How:
1. Make a clean folder `deploy` with `wrangler.jsonc` and a `public` folder.
2. Copy only the public site files into `public` (section 3.1).
3. Open PowerShell in `deploy` (in Explorer: Shift + right-click in the folder -> Open in Terminal).
4. First time only: `npx wrangler login`. A browser window opens; log in to Cloudflare and click Allow.
5. Check which account you're logged in to: `npx wrangler whoami`.
6. Upload: `npx wrangler deploy`. It lists each uploaded file (for example "Found 5 new or modified static assets") and ends with a Current Version ID. Unchanged files are skipped automatically.
7. Check from outside:
   - `curl.exe -sI https://your-domain.com` -> 200, with the HSTS and CSP headers
   - open the site in the browser and click through it
   - Account -> Workers & Pages -> the Worker -> Domains: workers.dev and Preview URLs still Disabled

Going back to the previous version (rollback):
1. Account -> Workers & Pages -> `your-site-worker` -> Deployments.
2. Find the version before the last one -> the three dots -> Rollback (or "Deploy this version").
3. Confirm. The old version is live within seconds.

Logging Wrangler out when you're done with it for a while: `npx wrangler logout`. It removes the login stored on the PC, so nobody using the PC can deploy.

## 5. Getting the domain

What it is: the domain is the name (`your-domain.com`). The registrar is the company you rent it from, usually per year. Buying it from Cloudflare means the registrar and the DNS are in the same place and the setup is automatic.

How (Cloudflare Registrar):
1. Account level → Domain Registration → Register Domains.
2. Type the name you want and search.
3. Pick it from the list and go through checkout. A payment method and a phone number are required by the registry rules.
4. Contact details: Cloudflare redacts them publicly by default (WHOIS privacy). Name, address and phone stay hidden from anyone looking the domain up.
5. After a few minutes the domain appears in the account home with status Active. The nameservers are already Cloudflare's.

If the domain is at another registrar instead:
- Keep it there and only point it to Cloudflare: account home → Add a site → type the domain → Free plan. Cloudflare shows two nameservers (like `xxx.ns.cloudflare.com`). Log in at the old registrar, find "Nameservers", replace the existing ones with these two, save. Wait until Cloudflare shows Active (minutes to a few hours).
- Or move it to Cloudflare completely: at the old registrar, unlock it and get the EPP/auth code; then Domain Registration → Transfer Domains, enter the domain and the code. Takes hours to days.

## 6. DNS: how it works here

What it is: DNS is the internet's phone book. When someone types `your-domain.com`, DNS answers where to go. Each entry is a record. Because the domain uses Cloudflare's nameservers, every record is managed in Cloudflare: domain → DNS → Records.

Record types used in these notes:
- `A` / `AAAA`: a name pointing to an IPv4 / IPv6 address.
- `CNAME`: a name pointing to another name.
- `MX`: which servers receive mail for the domain.
- `TXT`: free text, used for SPF, DMARC, MTA-STS, TLS-RPT and verification codes.
- `CAA`: which certificate authorities may issue certificates.
- `Worker`: Cloudflare's own type, created automatically when a Worker gets a custom domain.

Proxy status, the cloud icon on each record:
- Orange (Proxied): visitors talk to Cloudflare, Cloudflare talks to the target. All the security in these notes (firewall, HTTPS, DDoS protection) only works on proxied names. It also hides where the target really is.
- Grey (DNS only): Cloudflare just answers the lookup and visitors go straight to the target. Used for mail (MX) and verification records.

How to add a record: DNS → Records → Add record → pick Type → Name (`@` means the domain itself, otherwise the part before the domain, like `www`) → Content → Proxy status → TTL Auto → Save. To change one, click Edit on its row.

Rules :
- Edit an existing record instead of adding a second one. Two SPF records or two DMARC records make both invalid.
- Never add an NS record on `@`. It would cut the domain off from Cloudflare; the dashboard refuses it anyway.
- For a subdomain that only Cloudflare needs to answer (used for `www` and `mta-sts`), the trick is an `AAAA` record pointing to `100::`, Proxied. `100::` is a dummy address; requests never go there, because Cloudflare answers first (with a redirect or a Worker).

### If the site ever runs on your own server

The site doesn't use a server, but this is how it would work, because it's the classic setup and easy to get wrong:

1. Domain -> DNS -> Records -> Add record: Type A, Name `@`, IPv4 `203.0.113.10` (the server), Proxied. If the server has IPv6, also Type AAAA, `2001:db8::1`, Proxied.
2. Domain -> SSL/TLS -> Overview: Full (strict). The server then needs a valid certificate; a free Cloudflare Origin Certificate works (SSL/TLS -> Origin Server -> Create Certificate, install it on the server).
3. On the server's firewall, allow ports 80 and 443 only from Cloudflare's IP ranges (listed at `cloudflare.com/ips`). Otherwise attackers who find the real IP go around Cloudflare and all its rules.
4. Never reveal the server's IP: no grey-cloud records pointing at it (like `mail`, `ftp`, `direct`), not in SPF, not in mail headers sent from the server.

The differences, and why a Worker is simpler here:

| With your own server | With a Worker |
|---|---|
| the server IP must stay secret | there is no server IP |
| the server needs updates, a firewall, a certificate | Cloudflare runs and patches everything |
| errors 521/522 when the server is down, 525/526 when its certificate is wrong | those errors can't happen |
| costs money every month | free |

## 7. Putting the site on the domain

What it is: connecting the Worker to `your-domain.com` (a "custom domain"). Cloudflare creates the DNS record and an HTTPS certificate automatically.

How:
1. Account level → Workers & Pages → click `your-site-worker`.
2. Open the Domains tab (in older dashboards: Settings → Domains & Routes).
3. Add → Custom domain → type `your-domain.com` → Add domain.
4. Wait a minute or two. In DNS → Records a new record of type Worker appears for the domain, and `https://your-domain.com` shows the site. The site is now live.

Closing the back door:
5. In the same Domains tab, find workers.dev → Disable, and Preview URLs → Disable. Confirm both.

Why: the `workers.dev` address reaches the same Worker without going through the domain, so none of the firewall rules, rate limits or bot checks on the domain apply there. After disabling, it returns 404. I checked that from outside.

## 8. www and the redirects

What it is: people type `www.your-domain.com` out of habit, and old links may use `http://`. Redirects send both to the one real address, `https://your-domain.com`, with a 301 (permanent) so browsers and search engines remember it.

Step 1, make www exist. Without a DNS record, requests for www never reach Cloudflare (the dashboard shows the tip "Visitors cannot reach www"). DNS → Records → Add record:

| Type | Name | Content | Proxy |
|---|---|---|---|
| AAAA | `www` | `100::` | Proxied |

Step 2, fix the two redirect rules. Domain → Rules → Overview. There are two template rules. Both were wrong as delivered and never matched anything.

Click "Redirect from HTTP to HTTPS [Template]":
1. Type: Wildcard pattern.
2. Request URL: click into the field, Ctrl+A, Delete, then type exactly `http://*`
3. Target URL: clear it the same way, type exactly `https://${1}`
4. Status code 301, tick Preserve query string, Save.

`*` matches everything after `http://` (host and path), and `${1}` puts that same text back after `https://`.

Click "Redirect from WWW to root [Template]":
1. Request URL: `https://www.your-domain.com/*`
2. Target URL: `https://your-domain.com/${1}`
3. 301, Preserve query string, Save.

The `/*` at the end is what made it work. Before, the rule only matched the exact text `https://www.your-domain.com`, but browsers always send at least a `/`, so www gave error 523.

When saving, a warning may say there's no proxied DNS record. That's because the check doesn't understand the Worker record type. Pick "Ignore and deploy rule anyway" → Deploy rule. Don't pick "Create a new proxied DNS record"; that would add a second record for the domain that conflicts with the Worker.

Result: `http://your-domain.com/page` → `https://your-domain.com/page`, and `https://www.your-domain.com/page?x=1` → `https://your-domain.com/page?x=1`.

# Part 2: Hardening the website

## 9. HTTPS, TLS and certificates

What it is: TLS is the encryption behind HTTPS. Cloudflare issues and renews the certificate for the domain automatically (Universal SSL). The settings decide how strict it is.

How, domain → SSL/TLS → Overview:
1. Encryption mode: Full (strict). Newer dashboards show "Automatic SSL/TLS", which chose Full (strict) here. It means the connection is encrypted all the way and the certificate is checked.

Domain → SSL/TLS → Edge Certificates, scroll down and set:
1. Always Use HTTPS: On. Any `http://` request is sent to `https://`.
2. Automatic HTTPS Rewrites: On. Fixes `http://` links inside pages so nothing loads unencrypted.
3. Minimum TLS Version: TLS 1.3. Older TLS versions (1.0, 1.1, 1.2) are refused. TLS 1.3 also has built-in protection against downgrade attacks, where an attacker tries to force a weaker version.
4. TLS 1.3: On.
5. Certificate Transparency Monitoring: On, and add your email. Every certificate issued anywhere has to be logged publicly; this sends you an email when one is issued for your domain, so a fake one wouldn't go unnoticed.
6. Post-quantum and FIPS options: leave at their defaults. Forcing an encryption method the visitor's browser doesn't support breaks the connection (`ERR_SSL_VERSION_OR_CIPHER_MISMATCH` in Chrome, `SSL_ERROR_NO_CYPHER_OVERLAP` in Firefox).

Trade-off: TLS 1.3 only locks out very old devices (Android 9 and older, Safari before 12.1). If someone says the site won't open, set the minimum back to TLS 1.2.

About post-quantum and FIPS in more detail: during the TLS handshake (the short exchange at the start of every HTTPS connection) browser and Cloudflare agree on an encryption method both support. Post-quantum key exchange is offered as a preference: browsers that support it use it, others fall back to the normal method, so it's safe to leave on (it is on here by default). What breaks connections is anything that forces one method only, like FIPS mode or a custom cipher list. Then a browser that doesn't support it finds no common method and the page doesn't load at all.

### The certificates themselves

What it is: the HTTPS certificate proves to browsers that they're really talking to `your-domain.com`. Cloudflare issues, installs and renews it; nothing has to be uploaded.

Where: Domain -> SSL/TLS -> Edge Certificates, the list at the top.

What's there:

| Type | Issued by | Covers | Validity |
|---|---|---|---|
| Universal | Let's Encrypt | `your-domain.com`, `*.your-domain.com` | 90 days, renewed automatically about 30 days before expiry |
| Backup / advanced | Google Trust Services | the same names | 90 days, kept ready so Cloudflare can switch instantly if the first one has a problem |

Both issuers are in the CAA records (section 11), which is why those records must never be narrowed to just one.

How to check: click a certificate row to see its names, issuer and expiry. Or in the browser, click the padlock -> Connection is secure -> Certificate is valid.

Don't touch:
- "Disable Universal SSL": the site would stop working over HTTPS.
- Uploading your own certificate: not needed, and you'd have to renew it by hand.
- Total TLS / Advanced Certificate Manager: paid, not needed with one domain and two proxied subdomains (the universal certificate's `*.your-domain.com` already covers `www` and `mta-sts`).

## 10. HSTS and HSTS preload

What it is: HSTS is a header the site sends that tells the browser "only ever open this site over HTTPS, for the next year". After the first visit, the browser refuses plain HTTP to the site, which defeats SSL stripping (an attacker on public Wi-Fi quietly keeping you on HTTP). It's a header, not a DNS record.

How, domain → SSL/TLS → Edge Certificates → HTTP Strict Transport Security (HSTS) → Change HSTS Settings:
1. Enable HSTS: On.
2. Max Age Header: 12 months. Not the suggested "6 months"; preload needs at least a year.
3. Apply HSTS policy to subdomains (includeSubDomains): On.
4. Preload: On.
5. No-Sniff Header: On.
6. Save.

Check from PowerShell that the live header is right:

```powershell
curl.exe -sI https://your-domain.com
```

It must contain:

```
Strict-Transport-Security: max-age=31536000; includeSubDomains; preload
```

(31536000 seconds = 1 year.) At one point it said `max-age=0`, which tells browsers to forget HSTS, i.e. it was effectively off. That happens when Max Age is left at 0 or the change isn't saved.

HSTS preload: the one gap left is the very first visit, before the browser has seen the header. Preload closes it by building the domain into Chrome, Firefox, Safari and Edge as HTTPS-only.

How:
1. Open `hstspreload.org`, type the domain, click "Check HSTS preload status and eligibility".
2. If it's green, tick both boxes (you own the domain, all subdomains use HTTPS) and submit.
3. Status becomes "pending". It reaches browsers over a few weeks. Check the same page any time.

The checker failed at first with "does not redirect to https". The redirect worked fine; the checker runs on Google Cloud servers, and firewall rule 5 (section 12) challenged it. Adding `ssl` to rule 5, so plain HTTP is only redirected and never challenged, fixed it.

What preload commits you to:
- Never remove the HSTS header, or the domain is dropped.
- Every subdomain, now and later, must work over HTTPS. With the orange cloud that's automatic.
- Getting off the list takes months.

## 11. CAA records

What it is: a CAA record lists which certificate authorities (the companies that issue HTTPS certificates) are allowed to issue one for your domain. Any other authority must refuse. It protects against someone tricking a random authority into issuing a certificate for your domain.

How, domain → DNS → Records → Add record, three times:

| Type | Name | Flags | Tag | CA domain name |
|---|---|---|---|---|
| CAA | `@` | 0 | Only allow specific hostnames | `pki.goog` |
| CAA | `@` | 0 | Only allow specific hostnames | `letsencrypt.org` |
| CAA | `@` | 0 | Only allow specific hostnames | `ssl.com` |

These are the authorities Cloudflare uses (`pki.goog` is Google Trust Services, which issued the current certificate). Cloudflare automatically adds a few more it may need as backups (DigiCert, Sectigo/Comodo) and shows a warning icon next to the CAA records. That's only a notice; keep them.

## 12. Firewall rules (custom WAF rules)

What it is: custom rules are your own firewall. Each rule has an expression (a condition on the request: its path, method, user agent, where it comes from) and an action (Block, or Managed Challenge, where Cloudflare checks whether a real browser is behind it). The Free plan allows 5 rules; all 5 are used.

Why these work so well here: the site is static, so it only ever needs GET requests for a handful of file types. Anything else is an attacker or a scanner.

How to add a rule:
1. Domain → Security → Security rules → Create rule → Custom rules.
2. Rule name: as below.
3. Click "Edit expression" to switch from the click-builder to a text box, and paste the expression.
4. Choose action: as below.
5. Deploy.

Keep the rules separate rather than merged: Security → Events then shows which rule caught each request.

Rule 1, "Block bad methods and exploit paths", action Block. Only GET and HEAD are allowed (no POST/PUT/DELETE, so no form spam or exploit uploads), and common attack paths (WordPress, PHP, `.env` secrets, `.git` folders, admin tools) are blocked:

```
(not http.request.method in {"GET" "HEAD"}) or (http.request.uri.path contains "/wp-") or (http.request.uri.path contains ".php") or (http.request.uri.path contains "/.env") or (http.request.uri.path contains "/.git") or (http.request.uri.path contains "xmlrpc") or (http.request.uri.path contains "/cgi-bin") or (http.request.uri.path contains "phpmyadmin") or (http.request.uri.path contains ".asp") or (http.request.uri.path contains "/.aws") or (http.request.uri.path contains "/.ssh") or (http.request.uri.path contains "/vendor/")
```

Rule 2, "Block traversal and injection", action Block. Catches attempts to climb out of folders (`../`) and to inject scripts or SQL through the URL:

```
(http.request.uri contains "../") or (lower(http.request.uri) contains "%2e%2e") or (lower(http.request.uri.query) contains "<script") or (lower(http.request.uri.query) contains "%3cscript") or (lower(http.request.uri.query) contains "union") or (lower(http.request.uri.query) contains "select%20")
```

Rule 3, "Block scanners", action Block. Blocks known attack tools by their user agent, and requests with no user agent at all. `not cf.client.bot` lets verified good bots like Googlebot through; the mta-sts host is excluded because mail servers sometimes send no user agent (section 20):

```
not cf.client.bot and http.host ne "mta-sts.your-domain.com" and ((http.user_agent eq "") or (lower(http.user_agent) contains "sqlmap") or (lower(http.user_agent) contains "nikto") or (lower(http.user_agent) contains "nmap") or (lower(http.user_agent) contains "masscan") or (lower(http.user_agent) contains "zgrab") or (lower(http.user_agent) contains "nuclei") or (lower(http.user_agent) contains "wpscan") or (lower(http.user_agent) contains "dirbuster") or (lower(http.user_agent) contains "gobuster"))
```

Rule 4, "Allowlist static paths", action Block. The strongest rule. Rules 1–3 are blocklists, and attackers simply try paths that aren't on the list (`/backup.zip`, `/config.yml`, or `/.ENV` in capitals, since `contains` is case-sensitive). This rule turns it around: only the homepage and the file types the site uses are allowed, everything else is blocked. Paths are lowercased first, so capitals don't help. `/.well-known/` stays open for security.txt and the mail policy, `/cdn-cgi/` for Cloudflare's own challenge pages:

```
not (http.request.uri.path eq "/" or starts_with(http.request.uri.path, "/.well-known/") or starts_with(http.request.uri.path, "/cdn-cgi/") or ends_with(lower(http.request.uri.path), ".css") or ends_with(lower(http.request.uri.path), ".js") or ends_with(lower(http.request.uri.path), ".png") or ends_with(lower(http.request.uri.path), ".ico") or http.request.uri.path eq "/robots.txt")
```

The file types above are an example (a site with stylesheets, scripts, PNG images and an icon). A site with photos would add `.jpg`, one with its own fonts `.woff2`, one with vector graphics `.svg`. List exactly the types your site uses, each as its own `ends_with(...)` part, and nothing more. If a new page (like `/about`) or a new file type is ever added, it has to be added here or it gets blocked.

Rule 5, "Challenge datacenter traffic", action Managed Challenge. Real visitors come from home and mobile internet; attack tools usually run on rented cloud servers. The numbers are ASNs, the network IDs of the big cloud and hosting providers (AWS, Google, Microsoft, DigitalOcean, OVH, Hetzner, Linode, Vultr, Alibaba, Tencent and others). Visitors from there get a browser check instead of a block, so a real person on a VPN can still get through. `not cf.client.bot` exempts good bots, the mta-sts host is exempt for mail servers, and `ssl` means plain HTTP isn't challenged (it just gets redirected), which the HSTS preload checker needed:

```
not cf.client.bot and http.host ne "mta-sts.your-domain.com" and ssl and ip.src.asnum in {16509 14618 15169 396982 8075 14061 16276 24940 63949 20473 51167 45102 132203 31898 9009 60068 212238 36352 53667 197540 213230 135377}
```

Make sure the action really is Managed Challenge. It was once on Block by mistake.

Editing a rule: click it → Edit expression → select all, delete, paste the full new expression. Editing pieces by hand once deleted `ip.src.asnum` in front of `in {...}` and the rule refused to save.

Test after deploying:

| Request | Result |
|---|---|
| `/`, script and style files, `/robots.txt`, images, links with `?utm_source=...` | 200, loads |
| POST to `/` | 403, blocked |
| `/wp-login.php`, `/.env`, `/.ENV`, `/backup.zip` | 403 |
| `?q=<script>`, `?id=1 union` | 403 |
| user agent `sqlmap`, or no user agent | 403 |
| no user agent on the mta-sts host | 200 |

For the first weeks, check Security → Events now and then for anything blocked that shouldn't be.

### What Cloudflare runs automatically, before your own rules

These are on for every Free zone and need no setup. They're listed here so you know they exist and don't switch them off.

| What | Where | What it does |
|---|---|---|
| URL normalization | Domain -> Rules -> Settings -> Normalize incoming URLs | rewrites tricks like `//`, `%2F` or `/./` into the plain path before any rule looks at it, so `/.%65nv` can't slip past a rule that checks for `/.env` |
| Cloudflare Free Managed Ruleset | Domain -> Security -> Security rules -> Managed rules | Cloudflare's own rules against high-impact attacks (for example Log4Shell-style payloads); updated by Cloudflare when new attacks appear |
| HTTP DDoS ruleset | Domain -> Security -> DDoS | section 14 |
| Managed response rules | automatic | default response checks; nothing to set |

Order in which a request is checked: normalization -> redirect rules (section 8) -> DDoS -> custom rules (this section) -> rate limit (section 13) -> managed rules -> bot checks (section 14) -> the Worker. A request blocked early never reaches the later steps.

## 13. Rate limiting

What it is: a cap on how many requests one IP address may send in a time window. Above it, that IP is blocked for a while. It stops floods and scripts hammering the site.

How:
1. Domain → Security → Security rules → Rate limiting rules. The Free plan allows one rule. There was a default "Leaked credential check" rule taking the slot; it only helps sites with a login, so delete it: ... → Delete.
2. Create rule, and fill in:
   - Rule name: `Strict rate limit`
   - Expression (Edit expression): `(http.host in {"your-domain.com" "www.your-domain.com"})`
   - With the same characteristics: IP (Cloudflare adds the data center by itself on Free)
   - Requests: 15
   - Period: 10 seconds
   - Action: Block
   - Duration: 10 seconds (the maximum on Free)
3. Deploy.

Why 15: one page load is usually several requests. Example: a page with one stylesheet, one script, three images and an icon is 7 requests (the HTML plus 6 files). 15 per 10 seconds lets a person reload twice in a row; no script gets past 1.5 requests a second. 10 was too strict: a single reload already hit it. If normal visitors ever see a block, raise it to 20 or 30.

The mta-sts host isn't in the expression, so mail servers are never rate-limited. Downside: people sharing one public IP (office, school) count together. If that causes trouble, raise it.

Tested: about 15 requests went through, then 429 (Too Many Requests), and after 10 seconds it worked again.

## 14. Bot protection, DDoS, Scrape Shield

What it is: Cloudflare's built-in bot detection, and a few switches that stop scraping and abuse.

How, domain → Security → Settings, filter "Bot traffic":
1. Bot Fight Mode: On. Challenges traffic that looks automated.
2. Block AI bots: On, choose "on all pages". Stops AI crawlers from taking the content.
3. AI Labyrinth: On. Sends misbehaving crawlers into a maze of fake pages, wasting their time.

Switch the filter to "All settings":
4. Browser Integrity Check: On. Rejects requests with fake or broken browser headers.
5. Security Level: High. Never leave it on "I'm Under Attack". That mode shows every visitor a "Just a moment..." check, and it also blocks mail servers fetching the MTA-STS policy, search engines, link previews and checkers like hstspreload.org. Only use it for a few hours during a real attack, then set it back to High. Section 25 says when it makes sense.
6. Challenge Passage: 30 minutes. How long someone who passed a challenge is left alone.

Sidebar → AI Crawl Control: set crawlers you don't want to Block.

Precursor (a newer bot feature): set it to Monitor with the gear icon. In Monitor it only watches and blocks nothing. After a week, look in Security → Analytics at what it flagged; only switch to Arm if it's only catching bots. Don't create interstitial rules.

Catch: Bot Fight Mode also challenges harmless automated tools (uptime monitors, scripts, online checkers), and the Free plan has no exceptions. If a checker needs to get through, turn it off for a minute, run the check, turn it back on.

DDoS: domain → Security → DDoS. Network-layer, SSL/TLS and HTTP DDoS protection are on automatically, HTTP already at the highest sensitivity. Overrides only exist to weaken it, so leave the page as it is. The useful part is the alert (section 22).

Scrape Shield (domain → Scrape Shield, or search for it):
- Email Address Obfuscation: On. Hides email addresses in pages from spam harvesters while still showing them to people (check: page source, Ctrl+F `cfemail`). It doesn't reach files a Worker serves directly, so don't write addresses plainly in the site files (section 3.3). Keep the switch on anyway; it covers anything served through the proxy.
- Hotlink Protection: On. Other sites can't embed your images and use your bandwidth.

## 15. security.txt

What it is: a small standard file at `/.well-known/security.txt` that tells security researchers how to report a problem with the site. Scanners check for it.

How, domain → Security → Settings → search "Security.txt" → open it:
1. Contact: `mailto:contact@your-domain.com`
2. Expires: a date less than one year from today, and set a time too (e.g. 12:00). More than a year gets flagged; without a time the form may not save.
3. Canonical: `https://your-domain.com/.well-known/security.txt`
4. Preferred-Languages: `en`
5. Leave Encryption, Acknowledgements, Hiring and Policy empty unless you have those pages.
6. Scroll down inside the form: the Save button is below the visible area. Click Save.
7. Back in the list the row should say Enabled.

It stayed 404 until it was actually saved. Check:

```powershell
curl.exe -s https://your-domain.com/.well-known/security.txt
```

Expected:

```
Canonical: https://your-domain.com/.well-known/security.txt
Contact: mailto:contact@your-domain.com
Expires: YYYY-MM-DDT12:00:00Z
Preferred-Languages: en
```

If it's ever 404 while enabled, the Worker answers first. Then add the file to the site instead, at `public/.well-known/security.txt`, and deploy again. Renew the expiry date before it runs out.

## 16. Speed, caching and other zone settings

What it is: the Speed, Caching and Network pages hold settings that are mostly about performance. A few of them change what the site sends, which can clash with the CSP from section 3.2 or weaken privacy. This section lists the ones that matter and how they're set.

Domain -> Speed -> Settings (some are under Optimization):
1. Rocket Loader: Off. It rewrites the page's scripts and injects its own, which the strict CSP blocks, so the page would break.
2. Auto Minify: Off (no longer offered on newer dashboards). The files are already small.
3. Early Hints: Off. Not needed for a small static site.
4. Polish / Mirage (image optimization): Off. Not on Free anyway.

Domain -> Caching -> Configuration:
1. Caching Level: Standard or Aggressive (Aggressive is set; fine for a static site).
2. Browser Cache TTL: 4 hours. How long a visitor's browser keeps files before asking again. Longer is faster, but changes take longer to show.
3. Always Online: Off. It would show an old copy from the Internet Archive when the site is down, which means a third party keeps copies.
4. Development Mode: Off. When on, it bypasses the cache for 3 hours; only for testing.
5. After a deploy, if old files still show: Caching -> Configuration -> Purge Cache -> Purge Everything. (Worker static assets usually update immediately.)

Domain -> Network:
1. HTTP/2 and HTTP/3: On. Faster, and both are encrypted only.
2. 0-RTT Connection Resumption: Off. It speeds up returning visitors but allows the first request to be replayed by an attacker.
3. IPv6 compatibility: On.
4. WebSockets: on by default; not used, harmless.
5. Onion Routing: On. Tor users get a direct onion route instead of exit nodes.
6. IP Geolocation: On. Adds the visitor's country to requests; used in Security Events.

Domain -> SSL/TLS -> Edge Certificates:
1. Encrypted Client Hello (ECH): On (default). Hides which site a visitor connects to from their network provider.
2. Opportunistic Encryption: On (default).

Domain -> Security -> Settings:
1. Leaked credential checks: On. Only useful for logins; harmless here.
2. Page Shield / client-side security: On. Watches which scripts the page loads and reports new ones. A new script that you didn't add would be a warning sign.

Domain -> Scrape Shield:
1. Server-side Excludes: On. Default, harmless.

Cloudflare Web Analytics: don't turn on the automatic setup with a strict CSP. It injects a script from `static.cloudflareinsights.com`, which the CSP blocks. Visitor numbers are in Domain -> Analytics & Logs anyway, without any script.

# Part 3: Domain and email

## 17. Domain lock, DNSSEC, WHOIS, auto-renew

What it is:
- DNSSEC signs the DNS answers so nobody can forge them (DNS spoofing).
- Transfer lock stops the domain being moved to another registrar without you.
- WHOIS redaction hides your personal details from the public domain lookup.
- Auto-renew renews the domain every year; an expired domain can be registered by someone else.

How:
1. DNSSEC: domain → DNS → Settings → Enable DNSSEC. With Cloudflare as registrar the DS record is added at the registry automatically. With another registrar, copy the DS values Cloudflare shows into the registrar's DNSSEC settings.
2. Account level → Domain Registration → Manage Domains → click the domain. Check:
   - Transfer lock: on (shown as `clientTransferProhibited`; new domains can't be transferred for 60 days anyway)
   - WHOIS / contact redaction: on
   - DNSSEC: Active
   - Auto-renew: on, with a payment method that works

Don't click anything else there. Unlock, Move to another account and Delete only weaken or delete the domain.

That page shows your real name, address and phone, because the registrar must keep them. Publicly (RDAP, the successor to WHOIS) everything is REDACTED and only Cloudflare's placeholders show. Blur that page in any screenshot.

## 18. Receiving email: Email Routing to Proton

What it is: Cloudflare Email Routing receives mail for the domain and forwards it to a real mailbox. It doesn't store mail and can't send. Here, mail to `contact@your-domain.com` is forwarded to Proton, so the private Proton address is never public.

How a mail travels: sender → looks up the domain's MX records → those point to Cloudflare → Cloudflare checks the routing rule → forwards to Proton.

How:
1. Domain → Email → Email Routing → Get started (or Onboard Domain).
2. Cloudflare shows the records it needs (3 MX records to `route1/2/3.mx.cloudflare.net`, an SPF TXT record, a DKIM key at `cf2024-1._domainkey`) → Add records and enable. The records appear in DNS marked Locked.
3. Destination addresses → Add address → `your-address@proton.me` → Add. Open the confirmation mail in Proton and click the link. The status turns Verified.
4. Routing rules → Create address → custom address `contact` → action "Send to an email" → destination the Proton address → Save. Repeat for any other address you want (for example `info`).
5. Catch-all address: Disabled (or action Drop). If it's on, mail to any made-up address (`random123@your-domain.com`) reaches you, which mostly means spam.
6. Test: send a mail to `contact@your-domain.com` from another account. It should arrive in Proton.

A domain can only have one set of MX records. To ever send mail as `@your-domain.com`, a real mail provider is needed instead (section 21).

Why Proton as the mailbox:
- Mail is stored encrypted (zero-access), so even Proton can't read it.
- Swiss provider with strict privacy law.
- No IP logging by default, which protects metadata (who, when, from where).
- Open-source apps that have been audited.
- Separate identities: the public addresses (`info@`, `contact@`) are not the real mailbox, and the Proton address is published nowhere.

Where to read it: Proton web (`mail.proton.me`) or the Proton Mail app. Mail forwarded by Cloudflare shows the original sender. Replying goes from the Proton address, not from `contact@` (Cloudflare can't send); see section 21 if that's ever needed.

## 19. SPF, DKIM and DMARC

What it is: three DNS records that stop people sending forged mail in the domain's name (phishing that looks like it comes from you).
- SPF lists which servers may send mail for the domain.
- DKIM is a digital signature on each mail; the public key is in DNS.
- DMARC tells receiving servers what to do with mail that fails SPF/DKIM (reject it), and sends you reports.

SPF. Domain → DNS → Records → find the TXT record on the domain starting with `v=spf1` → Edit (never add a second one) → content:

```
v=spf1 include:_spf.mx.cloudflare.net -all
```

`include:` allows Cloudflare's mail servers, `-all` means everything else fails hard. Since the domain only receives mail, that's all it needs.

Common mistakes here:
- Never put a home IP in SPF (`ip4:...`). It's publicly readable in DNS, so anyone can find and attack the home connection; home IPs change; and big providers reject mail sent straight from home IPs anyway.
- The "Email Record Creator" page in the dashboard adds a new record instead of editing the existing one, which leaves two SPF records (both invalid). Use DNS → Records → Edit.
- Never put `include:your-domain.com` in it: that points SPF at itself and breaks it.

DKIM: Email Routing added the key (`cf2024-1._domainkey`, locked). Leave it.

DMARC. DNS → Records → the TXT record named `_dmarc` → Edit (or Add record, type TXT, name `_dmarc`) → content:

```
v=DMARC1; p=reject; sp=reject; pct=100; rua=mailto:contact@your-domain.com; fo=1; adkim=s; aspf=s
```

- `p=reject`: forged mail is rejected, not just sent to spam. `sp=reject` does the same for subdomains.
- `pct=100`: applies to all mail.
- `rua=`: where daily summary reports go.
- `adkim=s; aspf=s`: strict matching of the sender domain.

The record must be on the name `_dmarc` (giving `_dmarc.your-domain.com`). Once it ended up on the domain itself (`@`), where it does nothing, and the real one had been deleted. Fixed by changing the name to `_dmarc` and deleting the duplicate.

Sending as `@your-domain.com` needs a real mail provider and changes MX, SPF, DKIM, DMARC and MTA-STS together; the full steps are in section 21.

Reading DMARC reports: they arrive at `contact@` as mails with a `.zip` or `.gz` attachment containing XML, usually from Google, Microsoft and Yahoo, once a day. Each one lists which IP addresses sent mail claiming to be from your domain, and whether SPF and DKIM passed. Since the domain sends no mail itself, any report showing sent mail means someone tried to forge it, and `p=reject` made sure it was rejected. Free viewers (search for "DMARC report analyzer") turn the XML into a readable table. No action is needed unless mail you actually sent shows up as failing.

## 20. MTA-STS and TLS-RPT

What it is: mail between servers is normally encrypted only "if possible". An attacker in the middle can remove the offer of encryption (STARTTLS stripping) and read the mail. MTA-STS publishes a policy saying "mail for this domain must only be delivered encrypted, to these servers, with a valid certificate". Gmail, Outlook and others follow it. TLS-RPT asks those senders to email daily reports about delivery problems.

MTA-STS has three parts: two DNS records, a policy file served at `https://mta-sts.your-domain.com/.well-known/mta-sts.txt`, and an exception in the firewall rules.

Step 1, DNS records (DNS → Records → Add record):

| Type | Name | Content |
|---|---|---|
| TXT | `_mta-sts` | `v=STSv1; id=YYYYMMDD` |
| TXT | `_smtp._tls` | `v=TLSRPTv1; rua=mailto:contact@your-domain.com` |
| AAAA | `mta-sts` | `100::`, Proxied |

The `id` is any text; it only has to change whenever the policy changes, so senders know to fetch it again.

Step 2, a separate small Worker that serves the policy, so the website Worker isn't touched:
1. Account level → Workers & Pages → Create → Create Worker → Start with Hello World!
2. Name: `mta-sts` → Deploy. (The code shown on the create screen is only a preview and can't be edited.)
3. After deploying, click Edit code (top right). Click into the editor, Ctrl+A, Delete, and paste:

```js
const POLICY = `version: STSv1
mode: testing
mx: route1.mx.cloudflare.net
mx: route2.mx.cloudflare.net
mx: route3.mx.cloudflare.net
max_age: 604800
`;

export default {
  async fetch(request) {
    const url = new URL(request.url);
    if (url.pathname === "/.well-known/mta-sts.txt") {
      return new Response(POLICY, {
        headers: {
          "content-type": "text/plain; charset=utf-8",
          "cache-control": "max-age=3600",
        },
      });
    }
    return new Response("Not found", { status: 404 });
  },
};
```

4. Deploy.
5. Domains tab of this Worker: disable workers.dev and Preview URLs, same as for the website Worker.

What the code does: at `/.well-known/mta-sts.txt` it returns the policy; every other path returns 404. The `mx:` lines must match the domain's MX records exactly. `max_age` is how long senders cache it (604800 seconds = 1 week). `mode: testing` means senders only report problems and don't enforce yet.

Step 3, connect the Worker to `mta-sts.your-domain.com`. The new "Add custom domain" dialog searches for whole domains, so typing the subdomain led to "Purchase" (or, with a typo `mta-sts-your-domain.com`, a different domain for sale) and to "Connect your domain" (adding it as a new site). Cancel those. What works is a route:
1. Make sure the AAAA record `mta-sts` → `100::`, Proxied, from step 1 exists.
2. Domain → Workers Routes (left sidebar, below Caching) → Add route.
3. Route: `mta-sts.your-domain.com/*`
4. Worker: pick `mta-sts` from the dropdown (don't just type it).
5. Request limit failure mode: leave the default. Save.

Step 4, let mail servers through. They fetch the policy from data-center IPs, sometimes with no user agent. That's why rules 3 and 5 (section 12) contain `http.host ne "mta-sts.your-domain.com"`, and why the rate limit only covers the main domain and www.

Check:

```powershell
curl.exe -s https://mta-sts.your-domain.com/.well-known/mta-sts.txt
```

If your own PC says the name doesn't exist, it has cached the old "not found" answer; `ipconfig /flushdns` or wait a bit.

Step 5, switch to enforce. Once the three Cloudflare mail servers were confirmed to use TLS 1.3 with valid certificates:
1. Worker `mta-sts` → Edit code → line 2: change `mode: testing` to `mode: enforce` → Deploy.
2. DNS → `_mta-sts` → Edit → change the id, e.g. `v=STSv1; id=YYYYMMDDenforce` → Save.

Now senders that support MTA-STS refuse to deliver to the domain unencrypted. TLS-RPT reports arrive daily as JSON attachments at the contact address; only look at them if they show failures.

## 21. Sending mail as your domain (when needed)

What it is: Email Routing only receives. To send as `contact@your-domain.com`, a mail provider has to handle the domain's mail completely. This is not set up now; these are the steps for when it's needed.

Why it isn't simply added on top: a domain has one set of MX records. Pointing them at a provider means Cloudflare Email Routing stops receiving. And SPF, DMARC and MTA-STS all have to match the new provider, or mail breaks or gets rejected.

How (Proton as the provider; others work the same with their own values):
1. Proton -> Settings -> All settings -> Domain names -> Add domain -> `your-domain.com`. Needs a paid Proton plan.
2. Proton shows a verification TXT record. Domain -> DNS -> Records -> Add record -> Type TXT, Name `@`, Content as shown (`protonmail-verification=...`) -> Save. Back in Proton -> Verify.
3. Turn off Cloudflare Email Routing: Domain -> Email -> Email Routing -> Settings -> Disable Email Routing. This removes Cloudflare's locked MX records.
4. Add Proton's MX records exactly as Proton shows them (two records, `mail.protonmail.ch` priority 10 and `mailsec.protonmail.ch` priority 20). Type MX, Name `@`, DNS only.
5. SPF: edit the one existing TXT record on `@` to Proton's version, `v=spf1 include:_spf.protonmail.ch -all`. Never add a second SPF record.
6. DKIM: add the three CNAME records Proton shows (`protonmail._domainkey`, `protonmail2._domainkey`, `protonmail3._domainkey`), DNS only. Remove the old `cf2024-1._domainkey` record.
7. DMARC: edit `_dmarc` to `p=none` for a few days. Send test mails to Gmail and Outlook and check the DMARC reports (section 19). When everything passes, set it back to `p=reject`.
8. MTA-STS: in the `mta-sts` Worker, replace the three `mx:` lines with `mx: mail.protonmail.ch` and `mx: mailsec.protonmail.ch`, deploy, and change the id in `_mta-sts` (section 20). Do this at the same time as step 4, or senders will refuse to deliver to the new servers.
9. Create the addresses in Proton (`contact@`, `info@`) and test sending and receiving.

The Proton verification TXT already in DNS is left from an earlier test; it does nothing on its own and can stay.

# Part 4: Watching it and protecting yourself

## 22. Alerts

What it is: Cloudflare can email you when something happens: an attack, a certificate problem, the site going down, an abuse report. These are called Platform Notifications.

How, account level → Alerts (the page with Alerts and Destinations tabs; older name Notifications):
1. Click "Create an alert" (or + Create).
2. In the list of alert types, use the search box. Pick the type → Next.
3. Give it a name, set the email destination to your address → Save.
4. Repeat for each one below.

Set up:
- Universal SSL Alert: problems issuing or renewing the certificate.
- HTTP DDoS Attack Alert: an attack on the website. Pick the HTTP one, not "DDoS Threat Feed ASNs" (that's for network operators).
- Passive Origin Monitoring: the site is down or returning errors.
- Security Insights: Cloudflare found a new security issue in the account.
- Cloudflare abuse report alert: someone reported the domain (for example as phishing).
- Leaked Access Service Token Alert: a Zero Trust token turned up in public.
- Expiring Access Service Token Alert: a Zero Trust token is about to expire.
- Cloudflare incidents, with impact set to major and critical only: outages at Cloudflare itself.

On Free, SSL, DDoS and origin monitoring can't be limited to one domain and apply to the whole account; with one domain that's the same thing. There's no "Security Events Alert" on Free; the monitors in the next section replace it. Skip "AI Gateway Policy Alert" (not used).

Already sending mail without extra setup:
- Certificate Transparency Monitoring (section 9): new certificates for the domain.
- DMARC reports (section 19): mail sent in the domain's name.
- TLS-RPT reports (section 20): encrypted delivery problems.
- Cloudflare API tokens: Cloudflare is part of GitHub's secret scanning. If a token ever ends up in public code, it's revoked automatically and you get an email.

Outside Cloudflare, worth having:
- haveibeenpwned.com → Domain search: verify the domain with a TXT record it gives you; then you get an email whenever an `@your-domain.com` address shows up in a data breach.
- Proton → Settings → Security: login notifications (Sentinel).
- GitHub → Settings → Notifications: security alerts on.

## 23. Monitors (custom SQL alerts)

What it is: Monitors (beta, under Alerts) run a query on your own traffic data every few minutes and email you when the result looks wrong. Either a fixed threshold ("more than 5 errors") or anomaly detection ("much more than usual for this time").

How:
1. Account level → Alerts → Monitors → Create Monitor.
2. Choose the detection method (Threshold or Anomaly detection) as listed below.
3. Switch to Custom SQL, delete the example query, paste the query.
4. The preview should draw a chart. An error usually means a field name typo; field names are case-sensitive.
5. Time range: leave on Automatic.
6. Set the detection values below. For anomaly monitors turn on Increase and turn off Decrease (less traffic isn't a threat, and it would fire every quiet night).
7. Run every: 5 minutes.
8. Destination: your email. Name it. Create.

The dataset is `events.httpRequests` (one row per request). The query must return one number named `value`. Useful fields: `clientRequestHttpHost` (which hostname), `edgeResponseStatus` (status code sent to the visitor), `clientRequestPath` (the path).

Traffic spike: anomaly, sensitivity 3.5, average over 5m, baseline window 24h, minimum event count 50. Catches floods and DDoS:

```sql
SELECT COUNT(*) AS value
FROM events.httpRequests
WHERE clientRequestHttpHost = 'your-domain.com'
```

Attack spike: anomaly, sensitivity 3, baseline 24h, minimum event count 30. A surge in blocked (403) or rate-limited (429) requests means someone is attacking or scanning:

```sql
SELECT COUNT(*) AS value
FROM events.httpRequests
WHERE clientRequestHttpHost = 'your-domain.com'
  AND edgeResponseStatus IN (403, 429)
```

Site errors: threshold, above 5. Server errors mean the site or the mail policy is broken:

```sql
SELECT COUNT(*) AS value
FROM events.httpRequests
WHERE clientRequestHttpHost IN ('your-domain.com', 'mta-sts.your-domain.com')
  AND edgeResponseStatus >= 500
```

Exploit probes: threshold, above 20. Someone hunting for secret files or admin pages:

```sql
SELECT COUNT(*) AS value
FROM events.httpRequests
WHERE clientRequestHttpHost = 'your-domain.com'
  AND (clientRequestPath LIKE '%.env%'
    OR clientRequestPath LIKE '%.git%'
    OR clientRequestPath LIKE '%wp-%'
    OR clientRequestPath LIKE '%.php%'
    OR clientRequestPath LIKE '%backup%'
    OR clientRequestPath LIKE '%admin%')
```

What the settings mean: sensitivity is how far above normal (in standard deviations) counts as unusual; higher = fewer alerts. Average over smooths the value over that period. Baseline window is how much history defines "normal". Minimum event count stops alerts when traffic is tiny (2 → 10 visitors isn't an attack).

The baselines need about a day to settle. Your own testing (lots of 403/429 on purpose) pushes the attack baseline up a little at the start.

## 24. Reading Security Events and Analytics

What it is: Cloudflare logs every request it blocks or challenges, and counts all traffic. This is where you see whether the rules work, and what an alert was about.

Security Events (what got blocked or challenged):
1. Domain -> Security -> Analytics -> Events tab (older dashboards: Security -> Events).
2. Pick the time range at the top (last 24 hours by default; Free keeps a few days).
3. The chart shows events over time by action (Block, Managed Challenge, ...).
4. Below, "Top events by source" shows which rule, IP, country, ASN, path and user agent caused the most events. Click a value to filter on it.
5. The list at the bottom shows single requests. Click one to see everything: time, IP, country, path, user agent, which rule matched and why.

How to use it:
- After a new rule: filter on that rule and check nothing normal is caught (like `/` or a script file from a normal browser).
- After an alert: filter on the alert's time; the top paths and IPs show what happened.
- A real visitor blocked: find their request, see which rule matched, and adjust that rule.

Traffic overview:
1. Domain -> Analytics & Logs -> HTTP Traffic (or Domain -> Overview for a summary).
2. Shows requests, visitors, data sent, countries and status codes. A sudden jump in 4xx means many blocked requests; 5xx means something is broken.

Precursor: Domain -> Security -> Analytics shows what Precursor flagged while it's in Monitor mode (section 14).

Zero Trust logs (your own PC, section 26): Account -> Zero Trust -> Insights -> Logs -> DNS. Filter on Action = Block to see which domains were blocked.

## 25. What to do when an alert comes in

What it is: a short plan for each alert, so nothing has to be worked out under stress. The alert mail always says which alert and when.

Traffic spike:
1. Open Security Events (section 24) for that time. If most requests are blocked or challenged, the rules are handling it; nothing else to do.
2. If a lot of traffic gets through to `/` from many IPs: Domain -> Security -> Settings -> Security Level -> I'm Under Attack, for a few hours only.
3. Set it back to High afterwards. Under Attack also blocks mail servers fetching the MTA-STS policy, search engines and link previews.

Attack spike or exploit probes:
1. Security Events -> look at the top paths and user agents. Usually it's an automated scanner, and every request got 403.
2. If one IP or ASN keeps going: Security -> Security rules -> Create rule -> IP Access rule (Tools) with Block for that IP, or add the ASN to rule 5.
3. Nothing to do if everything was blocked. Scanners hit every site on the internet.

Site errors (5xx):
1. Open the site and the mta-sts policy (section 30).
2. If broken after a deploy: roll back (section 4).
3. If it's Cloudflare itself: `cloudflarestatus.com`.

HTTP DDoS attack: Cloudflare mitigates it automatically. Check Security -> Analytics; if the site still loads, nothing to do.

Universal SSL: open Domain -> SSL/TLS -> Edge Certificates. If the certificate shows a problem, check that the CAA records still include `pki.goog`, `letsencrypt.org` and `ssl.com` (section 11).

Certificate Transparency mail: a certificate was issued for the domain. If the issuer is Google Trust Services, Let's Encrypt or SSL.com and you didn't change anything, it's Cloudflare's normal renewal. Any other issuer: report it to Cloudflare support and check the account for unknown changes.

Abuse report: read what was reported. With a static site it's usually a mistake or automated; reply to Cloudflare's mail if needed.

Security Insights: open Account -> Security Center -> Security Insights and follow the advice shown for each finding.

Leaked or expiring Access token: Account -> Zero Trust -> Access -> Service credentials -> revoke or renew the token.

## 26. Zero Trust on your own devices

What it is: Cloudflare Zero Trust is a separate area for protecting people and devices rather than websites. Here it's used for one thing: a client on the PC sends all DNS lookups through Cloudflare, which blocks known malware and phishing domains. That also protects the Cloudflare login itself from phishing.

How, set up the team and the device:
1. Account level → Zero Trust (or `one.dash.cloudflare.com`). Choose a team name the first time. Keep it to yourself.
2. Team & Resources → Devices → Management → Device enrollment permissions → make the rule "Emails" → your own address only. Not "Everyone", not a whole domain.
3. Download and install the Cloudflare One client (formerly WARP) on the PC. Log in with the team name and your email.
4. In the dashboard's setup flow click Review details → Finish. The client on the PC should say Connected.

How, the blocking policy:
1. Traffic policies → Firewall policies → DNS tab → Add a policy (Add DNS policy).
2. Name: `Block threats`.
3. Selector Security Categories, operator in, value: select All security risks (malware, phishing, spyware, command and control, cryptomining, DGA domains, DNS tunneling, spam, anonymizers, new and newly seen domains, brand embedding, private IP address and the rest).
4. Leave the "And" section empty; delete it if an empty row is there, or it won't save.
5. Action: Block.
6. Options:
   - Display block page: on (you see why a site didn't load)
   - Filter traffic by resolved IP category: on (also catches new bad domains by their IP; turn off if normal sites get blocked)
   - Ignore CNAME domain categories: off (aliases to bad domains are blocked too)
   - Modify Gateway block behavior: off
   - Display block notification for Cloudflare One Client: on
   - Policy duration and schedule: off (always active)
7. Create policy.
8. Traffic controls → Traffic settings → turn on DNS activity logging, to see what got blocked.

Test: open `malware.testcategory.com`. It should show Cloudflare's block page and a notification from the client.

"Private IP address" in the list blocks domains that point to home-network addresses (protects against DNS rebinding). If a router, NAS or printer stops working by name, untick only that category.

Note: the MFA settings under Access (Allow MFA) only protect apps put behind Zero Trust Access, not the Cloudflare login. Tunnels, Access applications and SaaS integrations aren't needed until there's something private to protect.

Cloudflare Email Security (also under Zero Trust) is not used: it's a paid business product that filters mail for providers like Microsoft 365 or Google Workspace. Mail here goes through Email Routing to Proton, and Proton filters spam and phishing itself. The DNS policy above covers the dangerous part: clicking a bad link in a mail.

### The team, login and Access settings

When Zero Trust is opened for the first time, it creates an organization (the "team") with its own login page at `your-team-name.cloudflareaccess.com`. The client on the PC logs in through it.

Where: Account -> Zero Trust -> Settings (older: Settings -> Authentication / Custom Pages).

How it's set up:
1. Team name: chosen once. It's part of the login address; keep it to yourself, because it tells others your Zero Trust login page.
2. Login method: One-time PIN. Logging in sends a short code to your email; there's no extra password to steal. Settings -> Authentication -> Login methods shows it.
3. Session duration (Settings -> Authentication -> Global session timeout): how long a login stays valid before the client asks again. 24 hours is a good balance; shorter is stricter.
4. Allow MFA / multi-factor in Access: only applies to apps put behind Zero Trust Access, not to the Cloudflare dashboard login (that's the 2FA in section 2).
5. App Launcher: a page listing Access apps. Not used, since there are no Access apps.

### The device profile (how the client behaves)

What it is: the settings the Cloudflare One client on the PC receives from the dashboard.

Where: Account -> Zero Trust -> Team & Resources -> Devices -> Device profiles -> Default -> Edit (older: Settings -> WARP Client -> Device settings).

How it's set:

| Setting | Value | Why |
|---|---|---|
| Service mode | Traffic and DNS (WARP with Gateway) | all DNS lookups and web traffic go through Cloudflare, so the DNS policy can block |
| Allow mode switch | Off | the mode can't be changed by accident from the PC |
| Lock the client switch | Off | it's your own PC; you can pause it, for example to test the site's HTTP redirects (section 30) |
| Allow to leave the organization | On | |
| Auto connect | Off (0) | if it's paused, it stays paused until you turn it on; set a number of minutes to have it reconnect by itself |
| Captive portal detection | 180 seconds | hotel and train Wi-Fi login pages work; after 3 minutes protection comes back |
| Allow updates | Off | the client is updated through the normal installer, not pushed |

Split tunnels: the profile uses Exclude mode, and the list holds the private network ranges (`10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16`, `100.64.0.0/10`, `169.254.0.0/16` and a few more). Why: traffic to those addresses is your own home network (router, printer, NAS) and stays local instead of going through Cloudflare. Where: the same profile -> Split Tunnels -> Manage. Leave the list as it is.

Device posture: Team & Resources -> Devices -> Device posture shows two checks the onboarding created (the client is running, the device is enrolled). They're only used if a policy requires them; nothing to set.

### The other policies in the list

Traffic policies -> Firewall policies shows three policies:

| Policy | Type | State | What it does |
|---|---|---|---|
| Block Threats | DNS | On | section above |
| Do Not Inspect | HTTP | On | a default rule that leaves sites that break under inspection (banking, Apple, Microsoft updates) alone; leave it |
| Default deny for private traffic | Network | Off | only matters for private networks published through Zero Trust; leave it off, or your home network becomes unreachable |

The Gateway certificate (Traffic policies -> Traffic settings -> Certificates) exists but isn't installed or used: TLS decryption is off. It would only be needed to inspect the contents of HTTPS traffic, which isn't wanted on a personal PC.

## 27. Account hygiene

What it is: the doors around the site. They matter as much as the site itself, because a password reset for Cloudflare goes to the email account, and the site's code lives in a code repository.

How:
1. 2FA on the Proton account: Proton → Settings → Account and password → Two-factor authentication. Save the backup codes.
2. 2FA on GitHub: GitHub → Settings → Password and authentication.
3. Cloudflare API tokens: Profile → API Tokens. Delete any token not in use. Never share the Global API Key.
4. Members: account level → Manage Account → Members. Only you.
5. Connected tools (Wrangler logins, other apps): revoke what's no longer used, and give new ones the smallest permissions that work.
6. Never paste passwords, API keys, tokens or 2FA codes into chats, tickets or screenshots.
7. Before sharing a dashboard screenshot, crop or blur phone number, address and account IDs.

## 28. Emergencies

Phone lost or broken (2FA codes gone):
1. Log in with a backup code where the 2FA code is asked for (Cloudflare, Proton, GitHub each have their own).
2. Each one: Profile / Settings -> Two-factor authentication -> remove the old device and set it up again with the new phone.
3. Save the new backup codes.
4. Without backup codes: each service's account recovery (Cloudflare support with proof of ownership). This can take days, which is why the backup codes matter.

Suspecting someone else got into the Cloudflare account:
1. Change the Cloudflare password at once (Profile -> Authentication). Also change the password of the email account linked to Cloudflare, because password resets go there.
2. Profile -> Authentication -> 2FA: set it up again, new backup codes.
3. Profile -> API Tokens: delete every token you don't recognise; on the same page, View -> Roll the Global API Key.
4. Account -> Manage Account -> Members: remove anyone who isn't you.
5. Account -> Manage Account -> Audit Log: see what was changed, from which IP, and when.
6. Check, in order: DNS records (section 35), the Worker's latest deployment, firewall rules, Email Routing destinations (a new forwarding address is a classic trick to read your mail), Domain Registration (transfer lock still on).
7. Undo anything unknown. Roll back the Worker if the site was changed.

Website defaced or showing something unexpected:
1. Account -> Workers & Pages -> the Worker -> Deployments: roll back to the last good version (section 4).
2. Then work through the steps above, since someone must have had access to deploy.

Domain about to expire: Account -> Domain Registration -> Manage Domains -> the domain -> check auto-renew and the payment method, or renew manually. After expiry there's a short grace period, but the site and mail stop working.

# Part 5: Reference

## 29. Things not to click

- Email Record Creator when SPF or DMARC already exist: it adds duplicates.
- "Purchase" or "Connect your domain" while trying to add a subdomain.
- "Create a new proxied DNS record" in the redirect rule warning.
- DDoS overrides: they only weaken protection.
- DDoS Threat Feed ASNs: for network operators.
- Observability → Tracing: a debugging feature that adds nothing for security. If ever used: incoming trace context Reject, forward to origin Off.
- Unlock, Move or Delete on the registrar page.
- HSTS max age 0 or 6 months.
- A rate limit of 10 per 10 seconds.
- Leaving Security Level on I'm Under Attack.
- Block instead of Managed Challenge on rule 5.
- Putting the home IP in SPF.

## 30. How to check everything

PowerShell. Replace the domain.

Site, headers and HSTS (expect 200 and the HSTS line from section 10):

```powershell
curl.exe -sI https://your-domain.com
```

Redirects (expect 301 to `https://your-domain.com/` and to `https://your-domain.com/robots.txt?a=1`):

```powershell
curl.exe -sI http://your-domain.com/
```

```powershell
curl.exe -sI "https://www.your-domain.com/robots.txt?a=1"
```

Old TLS refused (this must fail):

```powershell
curl.exe -sI --tlsv1.2 --tls-max 1.2 https://your-domain.com
```

DNS records:

```powershell
Resolve-DnsName your-domain.com -Type TXT
Resolve-DnsName _dmarc.your-domain.com -Type TXT
Resolve-DnsName your-domain.com -Type CAA
Resolve-DnsName your-domain.com -Type MX
Resolve-DnsName _mta-sts.your-domain.com -Type TXT
Resolve-DnsName _smtp._tls.your-domain.com -Type TXT
```

Expect: exactly one SPF ending in `-all`; DMARC with `p=reject`, only on `_dmarc`; the CAA list; three Cloudflare MX hosts; the MTA-STS id; the TLS-RPT record.

security.txt and the mail policy (expect `mode: enforce`):

```powershell
curl.exe -s https://your-domain.com/.well-known/security.txt
curl.exe -s https://mta-sts.your-domain.com/.well-known/mta-sts.txt
```

Firewall (expect 403 for each):

```powershell
curl.exe -s -o NUL -w "%{http_code}`n" https://your-domain.com/.env
curl.exe -s -o NUL -w "%{http_code}`n" -X POST https://your-domain.com/
curl.exe -s -o NUL -w "%{http_code}`n" -A "sqlmap" https://your-domain.com/
```

Rate limit (expect 200s, then 429s):

```powershell
1..30 | ForEach-Object { curl.exe -s -o NUL -w "%{http_code} " https://your-domain.com/ }
```

After a lot of testing, Bot Fight Mode may show you a "Verify you are human" check for a while. Tick it once; it wears off.

Online checkers: hstspreload.org (preload status), ssllabs.com/ssltest (aim for A+), securityheaders.com (headers), internet.nl (web and mail test), and an RDAP lookup of the domain to confirm personal details are redacted.

Only visible in the dashboard: workers.dev and Preview URLs off on both Workers; Email Routing destination Verified and catch-all off; 2FA on; no unknown API tokens; only you as member; all alerts and monitors enabled.

## 31. Troubleshooting

| What happened | Why | Fix |
|---|---|---|
| www gave error 523 | no www DNS record, then a redirect rule without `/*` | AAAA `www` → `100::` proxied; rule `https://www.your-domain.com/*` → `https://your-domain.com/${1}` |
| HTTP redirect pointed back to `http://` | wrong target in the template | `http://*` → `https://${1}` |
| `*` and `${1}` ended up in the middle of the URL | old text left in the field | clear the field completely, then type |
| HSTS header said `max-age=0` | max age not set / not saved | 12 months, Save, check the header |
| hstspreload.org: no redirect to HTTPS | its checker was challenged by rule 5 | add `ssl` to rule 5 |
| security.txt stayed 404 | not saved; Save button hidden below; expiry over a year | expiry under a year with a time, scroll down, Save |
| two SPF records | Email Record Creator added a new one | keep one, edit it |
| SPF has `include:` on the own domain | form filled wrong | remove it |
| DMARC only on `@` | the `_dmarc` record was deleted instead of the duplicate | rename to `_dmarc` |
| home IP visible in SPF | added for sending from home | removed it |
| couldn't edit code when creating a Worker | the create screen is a preview | deploy first, then Edit code |
| adding mta-sts offered to buy a domain | the dialog searches whole zones | AAAA `100::` plus a Worker route |
| rule wouldn't save | part of the expression deleted | paste the full expression |
| rule 5 was on Block | wrong action | Managed Challenge |
| rate limit of 10 blocked a reload | too strict | 15 |
| whole site showed "Just a moment...", mail policy unreachable | Security Level left on I'm Under Attack | Security Level High |
| datacenter visitors fully blocked | rule 5 was on Block again | Managed Challenge |
| HTTP redirect rule never matched | old pattern `http://*your-domain.com` | `http://*` -> `https://${1}` |
| AI bots not blocked | the switch was off | Block AI bots on |
| security.txt expiry more than a year away | date set too far | expiry under one year |
| own PC says mta-sts doesn't exist | cached negative DNS answer | `ipconfig /flushdns` or wait |
| login failed in an embedded browser | Cloudflare's bot check | log in from the normal browser |

General: a custom domain stuck on pending means the zone isn't Active or a record is missing. Error 1016 = DNS target missing or wrong; 522 = origin unreachable; 525/526 = TLS or certificate problem with the origin. A new page returning 403 is almost always rule 4. A blank site after upload usually means `index.html` wasn't at the top of the uploaded folder.

## 32. Changing the site later

| Change | What to do first | Why |
|---|---|---|
| text or layout | edit the files, deploy (section 4) | |
| new file type (`.gif`, `.pdf`, `.ttf`, `.mp4`) | add it to firewall rule 4 | otherwise it's blocked with 403 |
| new page with its own path (`/about`) | add the path to rule 4 | same |
| anything loaded from another site (font, image, API) | add it to the CSP in `_headers` | otherwise the browser blocks it |
| a form, a login, anything that sends data | change rule 1 (methods), `form-action` in the CSP, and build a real backend | the site is set up to refuse all of that on purpose |
| a new subdomain | create it proxied, and add it to rules and monitors if it serves anything | HSTS preload covers all subdomains, so it must work over HTTPS |
| Cloudflare Web Analytics or other injected scripts | add their address to `script-src` and `connect-src` | the CSP blocks them otherwise |

After every change, run the checks in section 30, and watch Security Events (section 24) for a day for anything wrongly blocked.

## 33. Maintenance

- Updating the site: change the files, upload a new version in the Worker (or `npx wrangler deploy`).
- New page or file type: add it to rule 4 first.
- First few weeks: check Security → Events weekly for wrongly blocked requests.
- New subdomain: always proxied from the start (preload!), and add it to rules and monitors if it serves anything.
- Any MTA-STS policy change: change the `id` too.
- Changing mail provider: MX, SPF, DKIM, DMARC, MTA-STS policy and id.
- security.txt: renew before the expiry date.
- Domain: before it expires, check auto-renew and the payment method.
- Alert email arrives: look up the cause in Security → Events.
- Now and then: skim DMARC and TLS-RPT reports, check hstspreload.org and SSL Labs.
- Lost phone: use the backup codes, set up 2FA again everywhere.

## 34. Checklist

Website
- [x] static site on a Worker, live on `your-domain.com`
- [x] workers.dev and Preview URLs off on both Workers
- [x] security headers
- [x] HTTP → HTTPS and www → root, 301, path and query kept
- [x] Full (strict), TLS 1.3 only, Always Use HTTPS, HTTPS rewrites
- [x] HSTS 12 months, subdomains, preload; preload pending
- [x] Certificate Transparency monitoring
- [x] CAA records
- [x] 5 custom rules, tested
- [x] rate limit 15 per 10 seconds, tested
- [x] Security Level High (not I'm Under Attack)
- [x] Bot Fight Mode, AI bots blocked, AI Labyrinth, Browser Integrity Check; Precursor on Monitor
- [x] hotlink protection on
- [x] no email address written plainly in the site files (section 3.3)
- [x] security.txt live (renew before expiry)

Domain and email
- [x] DNSSEC, transfer lock, WHOIS redaction
- [x] auto-renew on (expiry 05.12.2027)
- [ ] payment method still valid (only visible in the dashboard)
- [x] Email Routing to Proton
- [x] catch-all off, only `contact@` and `info@` forward
- [x] SPF `-all` without home IP, one record
- [x] DKIM
- [x] DMARC reject, strict
- [x] MTA-STS enforce, TLS-RPT

Account and devices
- [x] 2FA on Cloudflare, Proton, GitHub
- [x] only you as member
- [ ] API tokens cleaned up (Profile -> API Tokens, check by hand)
- [x] Zero Trust client connected, enrollment limited to you
- [x] Block threats DNS policy, test blocked

Alerts
- [x] 8 platform notifications
- [x] 4 monitors
- [ ] haveibeenpwned domain search, Proton login alerts

## 35. Every setting: where it is and its value

The values as they are set. Placeholder values only. "Domain" means: click the domain in the account home first. "Account" means: the account home after login.

Account and login

| Where | Setting | Value |
|---|---|---|
| Profile -> Authentication | Two-factor authentication | On, authenticator app, backup codes saved |
| Account -> Manage Account -> Members | Members | only you, Super Administrator |
| Profile -> API Tokens | Tokens | only the ones in use (check by hand) |

Workers

| Where | Setting | Value |
|---|---|---|
| Account -> Workers & Pages -> `your-site-worker` -> Domains | Custom domain | `your-domain.com` |
| same | workers.dev / Preview URLs | Disabled / Disabled |
| Account -> Workers & Pages -> `mta-sts` -> Domains | workers.dev / Preview URLs | Disabled / Disabled |
| Domain -> Workers Routes | Route | `mta-sts.your-domain.com/*` -> `mta-sts` |

DNS (Domain -> DNS -> Records)

| Type | Name | Content | Proxy |
|---|---|---|---|
| Worker | `@` | `your-site-worker` (made by the custom domain) | Proxied |
| AAAA | `www` | `100::` | Proxied |
| AAAA | `mta-sts` | `100::` | Proxied |
| MX | `@` | `route1.mx.cloudflare.net`, `route2...`, `route3...` | DNS only |
| TXT | `@` | `v=spf1 include:_spf.mx.cloudflare.net -all` | DNS only |
| TXT | `cf2024-1._domainkey` | `v=DKIM1; h=sha256; k=rsa; p=...` (locked) | DNS only |
| TXT | `_dmarc` | `v=DMARC1; p=reject; sp=reject; pct=100; rua=mailto:contact@your-domain.com; fo=1; adkim=s; aspf=s` | DNS only |
| TXT | `_mta-sts` | `v=STSv1; id=YYYYMMDDenforce` | DNS only |
| TXT | `_smtp._tls` | `v=TLSRPTv1; rua=mailto:contact@your-domain.com` | DNS only |
| TXT | `@` | `protonmail-verification=xxxxxxxx` (only needed if the domain is added inside Proton) | DNS only |
| CAA | `@` | `0 issue "pki.goog"`, `0 issue "letsencrypt.org"`, `0 issue "ssl.com"` | DNS only |

Domain -> DNS -> Settings: DNSSEC Active.

SSL/TLS (Domain -> SSL/TLS)

| Where | Setting | Value |
|---|---|---|
| Overview | Encryption mode | Full (strict) |
| Edge Certificates | Always Use HTTPS | On |
| Edge Certificates | Automatic HTTPS Rewrites | On |
| Edge Certificates | Minimum TLS Version | TLS 1.3 |
| Edge Certificates | TLS 1.3 | On |
| Edge Certificates | HSTS | On, 12 months, includeSubDomains, preload, nosniff |
| Edge Certificates | Certificates | Universal from Let's Encrypt plus a backup from Google Trust Services, both 90 days, auto-renewed |
| Edge Certificates | Certificate Transparency Monitoring | On, sends to `contact@` and `info@` |
| Edge Certificates | Opportunistic Encryption | On (default) |
| Edge Certificates | Encrypted Client Hello (ECH) | On (default, hides which site is visited) |
| Edge Certificates | Post-quantum key exchange | On (default) |
| Speed / Network | 0-RTT | Off (avoids replay of the first request) |
| hstspreload.org | Preload status | pending |

Security (Domain -> Security)

| Where | Setting | Value |
|---|---|---|
| Security rules -> Custom rules | Rules 1-5 | as in section 12; rule 5 = Managed Challenge, the others Block |
| Security rules -> Rate limiting | Strict rate limit | host `your-domain.com` or `www`, IP, 15 requests / 10 s, Block 10 s |
| Settings | Security Level | High |
| Settings | Browser Integrity Check | On |
| Settings | Challenge Passage | 30 minutes |
| Settings -> Bot traffic | Bot Fight Mode | On (with JavaScript detections) |
| Settings -> Bot traffic | Block AI bots | On, all pages |
| Settings -> Bot traffic | AI Labyrinth | On |
| Settings | Leaked credential checks | On (harmless without a login) |
| Settings | Page Shield / client-side monitoring | On (watches which scripts the page loads) |
| Settings | Security.txt | Enabled, expires 01.12.2027 12:00 UTC |
| DDoS | All protections | default, no overrides |
| Scrape Shield | Email Obfuscation / Hotlink Protection / Server-side Excludes | On / On / On |

Rules (Domain -> Rules -> Overview)

| Rule | Request URL | Target | Code |
|---|---|---|---|
| Redirect from HTTP to HTTPS | `http://*` | `https://${1}` | 301, keep query |
| Redirect from WWW to root | `https://www.your-domain.com/*` | `https://your-domain.com/${1}` | 301, keep query |

Domain registration (Account -> Domain Registration -> Manage Domains)

| Setting | Value |
|---|---|
| Transfer lock | On |
| WHOIS / contact redaction | On |
| Auto-renew | On, expires DD.12.YYYY next year |
| DNSSEC | Active |

Email (Domain -> Email -> Email Routing)

| Setting | Value |
|---|---|
| Status | Enabled, Ready |
| Destination | `your-address@proton.me`, Verified |
| `contact@your-domain.com` | forward to Proton |
| `info@your-domain.com` | forward to Proton |
| Catch-all | Disabled (action Drop) |

Alerts (Account -> Alerts)

| Name | Type |
|---|---|
| Traffic spike | Monitor, anomaly, sensitivity 3.5, min 50 |
| Attack spike | Monitor, anomaly, sensitivity 3, min 30 |
| Site errors | Monitor, threshold > 5 |
| Exploit probes | Monitor, threshold > 20 |
| Abuse report | Platform alert |
| Leaked Access service token | Platform alert |
| Expiring Access service token | Platform alert |
| Security Insights | Platform alert |
| Cloudflare incidents (major + critical) | Platform alert |
| Universal SSL | Platform alert |
| HTTP DDoS attack | Platform alert |
| Passive origin monitoring | Platform alert |

All enabled, all sending to your own email.

Zero Trust (Account -> Zero Trust)

| Where | Setting | Value |
|---|---|---|
| Devices -> Device enrollment permissions | Rule | Allow, Emails = your own address only |
| Traffic policies -> DNS | Block Threats | On, all security risk categories, Block, block page on |
| Traffic policies -> HTTP | Do Not Inspect | default rule, leave it |
| Traffic policies -> Network | Default deny for private traffic | default, disabled, leave it |
| Traffic settings -> Logging | DNS / HTTP / network activity | log everything |
| Settings -> Authentication | Login method | One-time PIN |
| Devices -> Device profiles -> Default | Service mode / split tunnels | Traffic and DNS / exclude private ranges |
| Traffic settings -> Certificates | Gateway certificate | present, not installed, TLS decryption off |
| PC | Cloudflare One client | Connected |

## 36. Terms

- Registrar: the company the domain is rented from.
- Nameservers: the servers that answer DNS for the domain.
- Zone: a domain as Cloudflare manages it.
- Worker: a small program on Cloudflare's servers; can serve static files.
- Origin: whatever actually serves the content, here the Worker.
- Proxied / DNS only: traffic through Cloudflare / only the DNS answer from Cloudflare.
- 301: a permanent redirect.
- TLS: the encryption behind HTTPS.
- HSTS: header telling browsers to only use HTTPS. Preload builds it into the browsers.
- CAA: DNS record listing who may issue certificates.
- DNSSEC: signed DNS answers that can't be forged.
- SPF / DKIM / DMARC: allowed senders / mail signature / policy for failing mail.
- MTA-STS / TLS-RPT: forced encryption for incoming mail / reports about it.
- WAF: web application firewall, here the custom rules.
- Managed Challenge: Cloudflare checks whether a real browser is behind a request.
- ASN: the network number of an internet or cloud provider.
- RDAP: the newer WHOIS.

---

<div align="center">

**Author / Gresa Hisa**

</div>
