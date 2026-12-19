# System Hardening — Benchmarks, Tools, Checklists & Workflows

An in-depth reference for hardening endpoints, servers, identity, network, web, cloud, and containers: which standards to follow, which tools audit them, concrete config snippets, and step-by-step workflows.

**Legend:** `Free` · `Freemium` (free tier + paid) · `Paid` · `OSS` (open source, self-run) · `Built-in` (ships with the OS)

> **Hardening breaks things.** Always snapshot/back up first, test in staging, keep an out-of-band/console session open, and roll out in audit mode before enforce mode.

---

## Contents

0. [What Changed 2025-2026](#0-what-changed-2025-2026)
1. [Hardening Principles](#1-hardening-principles)
2. [Frameworks, Benchmarks & Baselines](#2-frameworks-benchmarks--baselines)
3. [Audit & Compliance Scanners](#3-audit--compliance-scanners)
4. [Windows Endpoints & Servers](#4-windows-endpoints--servers)
5. [Active Directory, Entra ID & Microsoft 365](#5-active-directory-entra-id--microsoft-365)
6. [Linux](#6-linux)
7. [macOS](#7-macos)
8. [SSH](#8-ssh)
9. [Web Servers, TLS & HTTP Headers](#9-web-servers-tls--http-headers)
10. [Email & DNS](#10-email--dns)
11. [Network Devices, Firewalls & Wi-Fi](#11-network-devices-firewalls--wi-fi)
12. [Containers & Kubernetes](#12-containers--kubernetes)
13. [Cloud (AWS / Azure / GCP)](#13-cloud-aws--azure--gcp)
14. [Identity, Passwords & MFA](#14-identity-passwords--mfa)
15. [Patch & Lifecycle Management](#15-patch--lifecycle-management)
16. [Logging, Monitoring & Integrity](#16-logging-monitoring--integrity)
17. [Backup & Recovery](#17-backup--recovery)
18. [Browsers & User Workstations](#18-browsers--user-workstations)
19. [Hardening as Code (Automation)](#19-hardening-as-code-automation)
20. [Learning & Practice](#20-learning--practice)
21. [Deprecated / Legacy — Remove or Replace](#21-deprecated--legacy--remove-or-replace)
22. [Workflows](#22-workflows)

---

## 0. What Changed 2025-2026

| Change | What it means |
|---|---|
| **Windows 10** — mainstream support ended Oct 14, 2025. Consumer ESU was extended by one year to **Oct 12, 2027** (enrolled devices continue automatically; free with a Microsoft account, or 1,000 Rewards points / $30). Commercial ESU is paid per device. | Plan migration to Windows 11 anyway; ESU = security fixes only, no features. |
| **Windows Server 2016** — extended support ends **Jan 12, 2027**. | Migrate or budget for ESU now. |
| **NTLM being switched off** — Microsoft's 3-phase plan: (1) enhanced NTLM auditing available now, (2) H2 2026: remove common blockers (e.g. Local KDC, Kerberos-first in core components), (3) a future major Windows release disables network NTLM by default. NTLMv1 already removed in Windows 11 24H2 / Server 2025. | Start auditing NTLM usage today (§5). |
| **Ubuntu 26.04 LTS** — `sudo-rs` is default `sudo`; Rust coreutils for ~80 tools; TPM-backed full-disk encryption GA; OpenSSH 10.2 (post-quantum KEX default, DSA removed, sshd split into `sshd`/`sshd-auth`/`sshd-session`); OpenSSL 3.5 (security level 2, no SHA-1 certs); chrony with NTS by default; systemd 259 drops cgroup v1 and iptables support; AppArmor 5. | Regenerate file-integrity baselines, update log parsers for the new sshd processes, re-test custom sudoers rules, open TCP 4460 for NTS. |
| **BSI Grundschutz++** — modernized, ISO 27001-based successor to IT-Grundschutz; certification available from **Jan 1, 2027**. | Relevant for DACH-region compliance work. |
| **Microsoft renames/deprecations** — WDAC → **App Control for Business**; WSUS deprecated (no new features); PowerShell 2.0 removed; legacy LAPS → **Windows LAPS**. | Update runbooks and docs. |

## 1. Hardening Principles

1. **Reduce attack surface** — remove/disable what you don't need (services, packages, ports, features, accounts).
2. **Least privilege** — users, services, and apps get only the rights they need; separate admin accounts.
3. **Secure defaults** — start from a benchmark (CIS, STIG, vendor baseline) instead of inventing rules.
4. **Defense in depth** — multiple independent layers (firewall + app control + EDR + logging + backups).
5. **Patch fast** — most breaches use known, already-patched vulnerabilities.
6. **Verify & monitor** — scan against the baseline, log changes, detect drift.
7. **Document exceptions** — every deviation from the baseline gets a reason, owner, and review date.

**Process:** Inventory → Pick baseline → Test in staging (audit mode) → Roll out in waves → Scan for compliance → Monitor drift → Review regularly.

## 2. Frameworks, Benchmarks & Baselines

| Standard | By | Use it for |
|---|---|---|
| [CIS Benchmarks](https://www.cisecurity.org/cis-benchmarks) | Center for Internet Security | Step-by-step config guides for 100+ products (Level 1 = safe baseline, Level 2 = high security) |
| [CIS Controls v8.1](https://www.cisecurity.org/controls) | CIS | Prioritized 18-control program (IG1 = essential cyber hygiene) |
| [DISA STIGs](https://public.cyber.mil/stigs) | US DoD | Very strict configs; good reference even outside government |
| [Microsoft Security Compliance Toolkit](https://www.microsoft.com/en-us/download/details.aspx?id=55319) | Microsoft | Official Windows/Edge/Office security baselines + Policy Analyzer + LGPO |
| [ACSC Essential Eight](https://www.cyber.gov.au) | Australian Cyber Security Centre | 8 high-impact mitigations with maturity levels — very practical |
| [NIST CSF 2.0](https://www.nist.gov/cyberframework) | NIST (US) | Governance framework: Govern, Identify, Protect, Detect, Respond, Recover |
| [BSI IT-Grundschutz / Grundschutz++](https://www.bsi.bund.de) | BSI (Germany) | Detailed module-based requirements; Grundschutz++ certification from 2027 |
| [IKT-Minimalstandard](https://www.bwl.admin.ch) | BWL (Switzerland) | Swiss minimum ICT standard (based on NIST CSF), aimed at critical infrastructure but useful for any org |
| [ANSSI guides](https://cyber.gouv.fr) | ANSSI (France) | Excellent hardening guides (Linux, AD, Windows) |
| [macOS Security Compliance Project](https://github.com/usnistgov/macos_security) | NIST + partners | macOS baselines (CIS, 800-53, STIG) with generated scripts/profiles |
| [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard) | OWASP | Application security requirements |

## 3. Audit & Compliance Scanners

| Tool | Pricing | Platform | Notes |
|---|---|---|---|
| [Lynis](https://cisofy.com/lynis) | OSS | Linux, macOS, BSD | Fast hardening audit with hardening index + suggestions: `sudo lynis audit system` |
| [OpenSCAP](https://www.open-scap.org) + [ComplianceAsCode](https://github.com/ComplianceAsCode/content) | OSS | Linux | Scan & remediate against CIS/STIG/ANSSI profiles (SCAP) |
| CIS-CAT Lite / Pro | Free / Paid | Multi | Official CIS benchmark assessor (Lite = limited benchmarks) |
| [HardeningKitty](https://github.com/scipag/HardeningKitty) | OSS | Windows | Audit & apply Windows hardening lists (CIS, Microsoft, BSI); by Swiss firm scip |
| Microsoft Policy Analyzer | Free | Windows | Compare current GPOs/local policy against Microsoft baselines |
| [Attack Surface Analyzer](https://github.com/microsoft/AttackSurfaceAnalyzer) | OSS | Windows/Linux/macOS | Diff system state before/after installing software |
| [Wazuh](https://wazuh.com) | OSS | Multi | SIEM/XDR with Security Configuration Assessment (CIS checks) |
| [osquery](https://osquery.io) | OSS | Multi | Query your fleet like a database (SQL) for config & compliance |
| [kernel-hardening-checker](https://github.com/a13xp0p0v/kernel-hardening-checker) | OSS | Linux | Check kernel config, cmdline & sysctl against hardening recommendations |
| `systemd-analyze security` | Built-in | Linux | Exposure score per systemd service |
| [ssh-audit](https://github.com/jtesta/ssh-audit) | OSS | Any | Audit SSH server/client algorithms & config |
| [Prowler](https://github.com/prowler-cloud/prowler) | OSS | AWS/Azure/GCP/M365/k8s | Cloud security posture checks (CIS, many frameworks) |
| [Docker Bench for Security](https://github.com/docker/docker-bench-security) | OSS | Docker | CIS Docker Benchmark checks |
| [kube-bench](https://github.com/aquasecurity/kube-bench) | OSS | Kubernetes | CIS Kubernetes Benchmark |

## 4. Windows Endpoints & Servers

### Baseline approach
1. Download the **Microsoft Security Baseline** for your Windows version (SCT).
2. Compare with **Policy Analyzer**; apply via GPO, Intune, or `LGPO.exe` (standalone).
3. Add **CIS Level 1** items not covered; audit with **HardeningKitty**.

### Key controls
| Area | Control |
|---|---|
| Disk | **BitLocker** with TPM (+ PIN for laptops with sensitive data); escrow recovery keys |
| Credentials | **Credential Guard** + **LSA Protection (RunAsPPL)**; disable WDigest; **Windows LAPS** for unique local admin passwords |
| Exploit protection | **Attack Surface Reduction (ASR) rules** — e.g. block credential stealing from LSASS, block Office from creating child processes, block executable content from email/webmail, block obfuscated scripts, block abuse of vulnerable signed drivers, block untrusted/unsigned processes from USB. Start in **Audit** mode. ([ASR reference](https://learn.microsoft.com/en-us/defender-endpoint/attack-surface-reduction-rules-reference)) |
| App control | **App Control for Business** (formerly WDAC) or AppLocker; Smart App Control on consumer devices |
| Defender | Real-time protection, cloud protection, **Tamper Protection**, PUA blocking, network protection |
| Network | Windows Firewall on for all profiles (default inbound: block); disable **SMBv1**; require **SMB signing**; disable **LLMNR** and **NetBIOS over TCP/IP** where possible |
| Scripting | PowerShell **script block logging** + transcription; Constrained Language Mode with App Control; remove legacy PowerShell 2.0 |
| Office | Block macros from the internet (default), block Win32 API calls from macros (ASR) |
| Accounts | Rename/disable built-in Administrator; standard user accounts for daily work; UAC at default or higher |
| Services | Disable unneeded services (e.g. **Print Spooler on servers/DCs** that don't print, Remote Registry) |
| Boot | **Secure Boot**, UEFI-only, firmware password, VBS/HVCI (Memory Integrity) |

### Quick verification (PowerShell, admin)
```powershell
# SMB
Get-SmbServerConfiguration | Select EnableSMB1Protocol, RequireSecuritySignature
# Defender & tamper protection
Get-MpComputerStatus | Select AMServiceEnabled, RealTimeProtectionEnabled, IsTamperProtected
# ASR rule states
Get-MpPreference | Select -Expand AttackSurfaceReductionRules_Actions
# BitLocker
Get-BitLockerVolume | Select MountPoint, ProtectionStatus, EncryptionMethod
# VBS / Credential Guard
Get-CimInstance -ClassName Win32_DeviceGuard -Namespace root\Microsoft\Windows\DeviceGuard | Select SecurityServicesRunning
# Firewall
Get-NetFirewallProfile | Select Name, Enabled, DefaultInboundAction
```

### Tools
| Tool | Pricing | Notes |
|---|---|---|
| [Microsoft SCT](https://www.microsoft.com/en-us/download/details.aspx?id=55319) | Free | Baselines, Policy Analyzer, LGPO |
| [HardeningKitty](https://github.com/scipag/HardeningKitty) | OSS | Audit/apply hardening lists |
| [Hardentools](https://github.com/securitywithoutborders/hardentools) | OSS | Simple one-click hardening for individual (non-admin-managed) PCs |
| Sysinternals Autoruns / Process Explorer | Free | Review persistence & running processes |
| Intune Security Baselines | Paid (M365) | Cloud-managed baselines |

## 5. Active Directory, Entra ID & Microsoft 365

### Active Directory
| Control | Why |
|---|---|
| **Tiered admin model** (Tier 0 = DCs/AD/PKI, Tier 1 = servers, Tier 2 = workstations) | Stops credential theft from walking up to Domain Admin |
| **Privileged Access Workstations (PAW)** for Tier 0 | Admins never log into Tier 0 from normal PCs |
| **Protected Users** group for admins | Disables NTLM, weak Kerberos, credential caching for members |
| **Windows LAPS** | Unique, rotated local admin passwords |
| Audit & reduce **NTLM**; NTLMv1 off | NTLM relay/pass-the-hash; Microsoft is disabling NTLM by default (§0) |
| **SMB signing**, **LDAP signing + channel binding**, **EPA** on ADCS web enrollment | Blocks relay attacks |
| Clean up **ADCS** templates (ESC1–ESC8 classes) | Misconfigured cert templates = instant domain compromise |
| Remove unnecessary **delegation** (unconstrained especially) | |
| Strong **service account** passwords or **gMSA** | Prevent Kerberoasting |
| Monitor **krbtgt** age; rotate twice after incidents | |
| Small, monitored **Domain Admins** group; no daily-use DA accounts | |

| Tool | Pricing | Notes |
|---|---|---|
| [PingCastle](https://www.pingcastle.com) | Freemium | AD health/risk score with prioritized fixes — run this first |
| [Purple Knight](https://www.semperis.com/purple-knight) | Free | AD + Entra ID indicators of exposure |
| [Locksmith](https://github.com/jakehildreth/Locksmith) | OSS | Find & fix ADCS misconfigurations |
| [BloodHound CE](https://github.com/SpecterOps/BloodHound) | OSS | Visualize attack paths — use defensively to remove them |

### Entra ID / Microsoft 365
| Control | Notes |
|---|---|
| **Phishing-resistant MFA** for all admins (FIDO2/passkeys, Windows Hello) | Conditional Access authentication strengths |
| **Block legacy authentication** | Conditional Access |
| **PIM** (Privileged Identity Management) — just-in-time admin roles | Entra ID P2 |
| 2 **break-glass accounts** (excluded from CA, monitored, FIDO2) | |
| Restrict **user consent** to apps; review enterprise apps | Prevents OAuth consent phishing |
| Microsoft **Secure Score** | Built-in prioritized recommendations |

| Tool | Pricing | Notes |
|---|---|---|
| [Maester](https://maester.dev) | OSS | Automated tests for Entra/M365 security config (CISA, CIS, EIDSCA) |
| [ScubaGear](https://github.com/cisagov/ScubaGear) | OSS | CISA's M365 secure configuration baseline assessment |
| [Prowler](https://github.com/prowler-cloud/prowler) | OSS | Includes M365 checks |

## 6. Linux

### Checklist
| Area | Control |
|---|---|
| Install | Minimal install; separate partitions for `/tmp`, `/var`, `/var/log`, `/home` (`nodev,nosuid,noexec` where possible); full-disk encryption (LUKS, TPM-backed on Ubuntu 26.04) |
| Updates | `unattended-upgrades` (Debian/Ubuntu) or `dnf-automatic` (RHEL/Fedora); kernel livepatch where available; `needrestart` |
| Accounts | No direct root login; `sudo` with individual accounts; lock unused/system accounts; `pam_faillock`; strong password policy (`pam_pwquality`) |
| Packages/services | Remove what's unused; `ss -tulpn` to review listening ports; disable unused systemd units |
| Firewall | **nftables** (or `ufw` / `firewalld` front-ends); default deny inbound |
| MAC | **AppArmor** (Debian/Ubuntu) or **SELinux enforcing** (RHEL/Fedora) — don't disable it to "fix" problems |
| systemd sandboxing | Per-service: `ProtectSystem=strict`, `ProtectHome=yes`, `PrivateTmp=yes`, `NoNewPrivileges=yes`, `CapabilityBoundingSet=` — check with `systemd-analyze security <unit>` |
| SUID/SGID | Audit: `find / -perm -4000 -type f 2>/dev/null` — remove unneeded SUID bits |
| Kernel | sysctl hardening (below); disable unused kernel modules (USB storage, firewire, rare filesystems) via `/etc/modprobe.d/` |
| USB | [USBGuard](https://usbguard.github.io) on sensitive systems |
| Brute force | [CrowdSec](https://www.crowdsec.net) or [fail2ban](https://github.com/fail2ban/fail2ban) |
| Logging | `auditd` with good rules; persistent journald; forward logs centrally (§16) |
| Integrity | [AIDE](https://aide.github.io) file integrity monitoring |
| Time | chrony with NTS |

### sysctl baseline — `/etc/sysctl.d/99-hardening.conf`
```ini
# Kernel info leaks & attack surface
kernel.kptr_restrict = 2
kernel.dmesg_restrict = 1
kernel.unprivileged_bpf_disabled = 1
net.core.bpf_jit_harden = 2
kernel.yama.ptrace_scope = 1
kernel.kexec_load_disabled = 1          # breaks kdump — skip if you need it
fs.suid_dumpable = 0

# Filesystem protections
fs.protected_symlinks = 1
fs.protected_hardlinks = 1
fs.protected_fifos = 2
fs.protected_regular = 2

# Network
net.ipv4.tcp_syncookies = 1
net.ipv4.conf.all.rp_filter = 1          # may break asymmetric routing
net.ipv4.conf.all.accept_redirects = 0
net.ipv4.conf.all.send_redirects = 0
net.ipv4.conf.all.accept_source_route = 0
net.ipv4.icmp_echo_ignore_broadcasts = 1
net.ipv6.conf.all.accept_redirects = 0
```
Apply: `sudo sysctl --system`

### Useful audit commands
```bash
sudo lynis audit system                 # overall hardening score
systemd-analyze security                # service exposure scores
ss -tulpn                               # listening ports
sudo aa-status   # or: getenforce       # MAC status
sudo -l                                 # what your user can sudo
apt list --upgradable                   # pending updates (Debian/Ubuntu)
```

## 7. macOS

| Control | Notes |
|---|---|
| **FileVault** | Full-disk encryption; escrow recovery key (MDM) |
| **Gatekeeper**, **SIP**, **XProtect** | Keep enabled (default) |
| Firewall | Enable + stealth mode; [LuLu](https://objective-see.org) for outbound control |
| Updates | Automatic security responses & system files on |
| Lockdown Mode | For high-risk users |
| Accounts | Standard user for daily work; separate admin account |
| Sharing | Disable unused sharing services (Remote Login, Screen Sharing, AirDrop to "Contacts only") |
| Persistence monitoring | [BlockBlock / KnockKnock](https://objective-see.org) (Objective-See) |
| Baselines | [mSCP](https://github.com/usnistgov/macos_security) generates CIS/STIG profiles & audit scripts |

## 8. SSH

### `/etc/ssh/sshd_config.d/99-hardening.conf`
```text
PermitRootLogin no
PasswordAuthentication no
KbdInteractiveAuthentication no
PubkeyAuthentication yes
AuthenticationMethods publickey
MaxAuthTries 3
LoginGraceTime 30
X11Forwarding no
AllowAgentForwarding no
AllowTcpForwarding no        # remove if you need tunnels
AllowUsers deploy admin      # or AllowGroups ssh-users
ClientAliveInterval 300
ClientAliveCountMax 2
```
**Safe rollout:** `sudo sshd -t` (syntax check) → reload → test login in a **new** terminal while keeping the old session open.

- Keys: `ssh-keygen -t ed25519` or hardware-backed `-t ed25519-sk` (FIDO2 key).
- Audit algorithms with [ssh-audit](https://github.com/jtesta/ssh-audit); modern OpenSSH already prefers post-quantum hybrid key exchange.
- Expose SSH only via VPN/bastion or allow-listed IPs where possible.

## 9. Web Servers, TLS & HTTP Headers

### TLS
- TLS **1.2 + 1.3 only**; follow the [Mozilla SSL Configuration Generator](https://ssl-config.mozilla.org) "Intermediate" profile.
- Automated certificates (Let's Encrypt / ACME); **CAA** DNS records; OCSP stapling where supported.

### Security headers
```text
Strict-Transport-Security: max-age=63072000; includeSubDomains; preload
Content-Security-Policy: default-src 'self'; frame-ancestors 'none'; object-src 'none'; base-uri 'self'
X-Content-Type-Options: nosniff
Referrer-Policy: strict-origin-when-cross-origin
Permissions-Policy: camera=(), microphone=(), geolocation=()
Cross-Origin-Opener-Policy: same-origin
```
Hide versions: nginx `server_tokens off;` · Apache `ServerTokens Prod` + `ServerSignature Off`. Disable directory listing, default pages, and unused modules.

### Test tools
| Tool | Pricing | Notes |
|---|---|---|
| [SSL Labs](https://www.ssllabs.com/ssltest) | Free | TLS grade A–F |
| [testssl.sh](https://testssl.sh) | OSS | Local, scriptable TLS testing (also internal hosts) |
| [MDN HTTP Observatory](https://developer.mozilla.org/en-US/observatory) | Free | Header & best-practice score (successor of Mozilla Observatory) |
| [securityheaders.com](https://securityheaders.com) | Free | Quick header check |
| [internet.nl](https://internet.nl) | Free | Dutch government test suite: IPv6, DNSSEC, TLS, email security in one report |

## 10. Email & DNS

| Control | Notes |
|---|---|
| **SPF** | End with `-all` once all senders are listed |
| **DKIM** | 2048-bit keys; rotate periodically |
| **DMARC** | Start `p=none` with `rua` reports → move to `p=quarantine` → `p=reject` |
| **MTA-STS + TLS-RPT** | Enforce TLS for inbound mail |
| Parked domains | Publish `v=spf1 -all` + DMARC `p=reject` + null MX on domains that never send mail |
| **DNSSEC** | Sign zones; enable validation on resolvers |
| **CAA** | Restrict which CAs may issue your certificates |
| Resolver | Encrypted DNS (DoH/DoT) for clients; block known-bad domains (protective DNS) |

Check with [MXToolbox](https://mxtoolbox.com), [checkdmarc](https://github.com/domainaware/checkdmarc), [internet.nl](https://internet.nl).

## 11. Network Devices, Firewalls & Wi-Fi

| Control | Notes |
|---|---|
| Management plane | Separate management VLAN; admin access only from jump hosts; disable HTTP/Telnet → HTTPS/SSH only |
| Credentials | Change defaults; unique per device; central auth (RADIUS/TACACS+) + MFA |
| SNMP | v3 with authPriv only; disable v1/v2c or restrict + non-default communities |
| Firmware | Track vendor advisories; update edge devices (VPNs/firewalls are top exploited targets) |
| Segmentation | VLANs/zones for users, servers, management, IoT, guests; default-deny between zones |
| Egress filtering | Block outbound by default from servers; allow only needed destinations |
| Unused | Shut unused switch ports; disable UPnP on routers; disable WPS |
| Wi-Fi | **WPA3** (or WPA2/WPA3 transition); WPA2/3-Enterprise (802.1X) for orgs; separate guest SSID |
| Time & logs | NTP from trusted sources; send syslog centrally |
| Config analysis | [Batfish](https://www.batfish.org) (OSS) for config verification; nmap to verify what's actually exposed |

## 12. Containers & Kubernetes

### Docker / Podman
| Control | How |
|---|---|
| Non-root | `USER 10001` in Dockerfile; or **rootless** Docker / Podman |
| Minimal images | Distroless/Alpine/slim; pin by **digest**; rebuild often |
| Drop privileges | `--cap-drop=ALL --cap-add=<only needed>` · `--security-opt no-new-privileges` |
| Read-only | `--read-only` + tmpfs for writable paths |
| Never | `--privileged`, mounting `/var/run/docker.sock`, host networking without reason |
| Resources | `--memory`, `--cpus`, `--pids-limit` |
| Supply chain | Scan with Trivy/Grype; sign with [cosign](https://github.com/sigstore/cosign); SBOMs |
| Audit | [Docker Bench for Security](https://github.com/docker/docker-bench-security) |

### Kubernetes
| Control | How |
|---|---|
| Pod Security Standards | Enforce **`restricted`** at namespace level |
| NetworkPolicies | Default-deny ingress & egress per namespace |
| RBAC | Least privilege; no `cluster-admin` for apps; `automountServiceAccountToken: false` |
| Secrets | Encryption at rest; external secret manager |
| Admission control | [Kyverno](https://kyverno.io) or [OPA Gatekeeper](https://open-policy-agent.github.io/gatekeeper) |
| API server | Not public; audit logging on |
| Scanning | [kube-bench](https://github.com/aquasecurity/kube-bench), [Kubescape](https://github.com/kubescape/kubescape), Trivy |

## 13. Cloud (AWS / Azure / GCP)

| Control | Notes |
|---|---|
| Root / global admin | MFA (hardware key), no access keys, used only for break-glass |
| Identity | SSO + short-lived credentials; no long-lived access keys in code |
| Least privilege | IAM roles per workload; org-level guardrails (AWS SCPs, Azure Policy, GCP Org Policies) |
| Storage | Block public access at **account/org level**; encrypt at rest |
| Compute | Enforce **IMDSv2** (AWS); no public IPs unless needed; patch images |
| Logging | Org-wide CloudTrail / Azure Activity + Entra logs / GCP Audit Logs → protected central storage |
| Threat detection | GuardDuty / Defender for Cloud / Security Command Center |
| Posture | CSPM scanning (below) + native secure scores |

| Tool | Pricing | Notes |
|---|---|---|
| [Prowler](https://github.com/prowler-cloud/prowler) | OSS | Multi-cloud CIS/compliance checks — the default choice |
| [ScoutSuite](https://github.com/nccgroup/ScoutSuite) | OSS | Multi-cloud audit report (less actively developed) |
| [Steampipe](https://steampipe.io) | OSS | SQL over cloud APIs + compliance benchmarks |
| Native: AWS Security Hub, Microsoft Defender for Cloud, GCP Security Command Center | Paid | Built-in posture management |

## 14. Identity, Passwords & MFA

| Control | Notes |
|---|---|
| **Phishing-resistant MFA** | FIDO2 security keys / passkeys > authenticator app push with number matching > TOTP > SMS |
| Password policy (NIST SP 800-63B) | Length over complexity (≥ 15 chars for single-factor), no forced periodic rotation, block breached/common passwords |
| Password manager | [Bitwarden](https://bitwarden.com), [KeePassXC](https://keepassxc.org) — unique password per service |
| Separate admin accounts | Never browse/email with admin accounts |
| Just-in-time access | Entra PIM, cloud role assumption, sudo with time-limited rules |
| Offboarding | Disable accounts immediately; rotate shared secrets |
| Service accounts | gMSA / workload identities; no interactive logon |

## 15. Patch & Lifecycle Management

| Tool / Source | Notes |
|---|---|
| [endoflife.date](https://endoflife.date) | EOL dates for 400+ products (OS, languages, databases) — check your whole stack |
| Windows | Intune / Windows Autopatch / WSUS (deprecated); ESU for legacy |
| Linux | `unattended-upgrades`, `dnf-automatic`, Ubuntu Pro (ESM + Livepatch) |
| Firmware | `fwupd` / LVFS on Linux; vendor tools for BIOS/BMC |
| Third-party apps | winget / Chocolatey / package managers; Intune / PatchMyPC |
| Prioritization | KEV + EPSS first (see **cve-and-bug-hunting-tools.md**) |

**Important EOL dates (verify on endoflife.date):**
| Product | Status |
|---|---|
| Windows 10 | Mainstream ended Oct 14, 2025 · consumer ESU to Oct 12, 2027 |
| Windows Server 2016 | Ends Jan 12, 2027 |
| Office 2016/2019, Exchange 2016/2019 | Ended Oct 14, 2025 |
| CentOS Linux 7 | Ended June 30, 2024 |

## 16. Logging, Monitoring & Integrity

| Tool | Pricing | Notes |
|---|---|---|
| [Sysmon](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon) | Free | Detailed Windows process/network/registry events; configs: [sysmon-modular](https://github.com/olafhartong/sysmon-modular), [SwiftOnSecurity](https://github.com/SwiftOnSecurity/sysmon-config) |
| Windows Advanced Audit Policy | Built-in | Logon events, process creation (with command line), privilege use |
| `auditd` | Built-in | Linux audit; ready-made rules: [Neo23x0/auditd](https://github.com/Neo23x0/auditd) |
| [Wazuh](https://wazuh.com) | OSS | SIEM + FIM + config assessment + vulnerability detection |
| [osquery](https://osquery.io) | OSS | Endpoint visibility via SQL |
| [Velociraptor](https://docs.velociraptor.app) | OSS | Endpoint monitoring & DFIR at scale |
| [AIDE](https://aide.github.io) | OSS | Linux file integrity monitoring |
| Graylog / Elastic / Splunk | Freemium / Paid | Central log management |

**Rules:** synchronized time everywhere; logs shipped off-host (attackers delete local logs); define retention; alert on admin group changes, new services, cleared logs, disabled security tools.

## 17. Backup & Recovery

**3-2-1-1-0 rule:** 3 copies · 2 media types · 1 offsite · 1 **immutable/offline** · 0 errors in restore tests.

| Tool | Pricing | Notes |
|---|---|---|
| [restic](https://restic.net) | OSS | Encrypted, deduplicated backups to many backends |
| [BorgBackup](https://www.borgbackup.org) | OSS | Encrypted, deduplicated (append-only mode for ransomware resistance) |
| [Proxmox Backup Server](https://www.proxmox.com/en/proxmox-backup-server) | OSS | VM/container backups |
| Veeam (Community Edition) | Freemium | Hardened Linux repository = immutable backups |
| S3 Object Lock / Azure immutable storage | Paid | Cloud immutability |

Separate backup credentials from the domain; test full restores regularly; document recovery order (identity → network → core apps).

## 18. Browsers & User Workstations

| Control | Notes |
|---|---|
| Managed policies | Chrome/Edge ADMX templates; [Firefox Enterprise policies](https://mozilla.github.io/policy-templates) |
| Extensions | Allow-list only; uBlock Origin (Firefox) / uBlock Origin Lite (Chromium) |
| Privacy hardening (Firefox) | [arkenfox user.js](https://github.com/arkenfox/user.js) — for personal use, may break sites |
| Downloads & macros | SmartScreen on; Office macros from the internet blocked |
| Local admin | Users are standard users; elevation via LAPS/PAM |
| Physical | Screen lock ≤ 5–10 min; BIOS/UEFI password; disable boot from USB |

## 19. Hardening as Code (Automation)

| Tool | Pricing | Notes |
|---|---|---|
| [dev-sec hardening collection](https://github.com/dev-sec/ansible-collection-hardening) | OSS | Ansible roles: OS, SSH, nginx, MySQL hardening |
| [Ansible Lockdown](https://github.com/ansible-lockdown) | OSS | CIS & STIG remediation roles for Linux/Windows |
| [ComplianceAsCode](https://github.com/ComplianceAsCode/content) | OSS | Generates Ansible/Bash/kickstart remediation from SCAP profiles |
| [PowerSTIG](https://github.com/microsoft/PowerStig) | OSS | Windows STIGs as PowerShell DSC |
| [Cinc Auditor](https://cinc.sh) | OSS | Community InSpec build — compliance tests as code |
| Intune / GPO baselines | Built-in / Paid | Central Windows enforcement |

Store baselines in Git, review changes via pull requests, and run compliance scans in CI.

## 20. Learning & Practice

| Resource | Type |
|---|---|
| CIS Benchmarks (free PDFs after registration) | Read the reasoning behind each control |
| TryHackMe — "Linux System Hardening", "Microsoft Windows Hardening", AD hardening rooms | Guided labs |
| Microsoft Learn — security baselines, Defender, Entra | Free docs & learning paths |
| [Blue Team Labs Online](https://blueteamlabs.online) | Defensive challenges |
| Home lab | Proxmox/VirtualBox: build a mini AD, run PingCastle, harden, re-scan, compare scores |
| Lynis / HardeningKitty before/after | Measure your improvements with numbers |

## 21. Deprecated / Legacy — Remove or Replace

| Item | Status | Replace with |
|---|---|---|
| SMBv1 | Insecure (WannaCry) | SMB 3.x with signing/encryption |
| NTLMv1 / LM hashes | Removed in Windows 11 24H2 / Server 2025 | Kerberos; audit NTLMv2 too |
| NTLM (all) | Being disabled by default (phased) | Kerberos |
| TLS 1.0 / 1.1, SSLv3 | Deprecated | TLS 1.2 / 1.3 |
| SHA-1 certificates, DSA SSH keys | Rejected by modern OpenSSL/OpenSSH | RSA ≥ 3072 / ECDSA / Ed25519 |
| Legacy Microsoft LAPS | Deprecated | Windows LAPS |
| WSUS | Deprecated (no new features) | Intune / Windows Autopatch |
| PowerShell 2.0 | Removed | PowerShell 5.1 / 7.x |
| WDAC (name) | Renamed | App Control for Business |
| EMET | Discontinued long ago | Built-in Exploit Protection |
| Mozilla Observatory (old site) | Moved | MDN HTTP Observatory |
| iptables (legacy) | Being phased out (systemd 259 drops support) | nftables |
| cgroup v1 | Removed in systemd 259 | cgroup v2 |
| CentOS Linux | EOL | Rocky / AlmaLinux / RHEL / Debian / Ubuntu |
| SNMP v1/v2c, Telnet, FTP | Cleartext | SNMPv3, SSH, SFTP |

## 22. Workflows

### A. Harden a fresh Ubuntu/Debian server
1. Snapshot / backup; update everything: `sudo apt update && sudo apt full-upgrade`.
2. Create admin user with sudo; add SSH key; disable root & password login (§8); test in a new session.
3. Firewall: `sudo ufw default deny incoming && sudo ufw allow <ssh-port>/tcp && sudo ufw enable`.
4. Enable `unattended-upgrades`.
5. Remove unused packages/services; check `ss -tulpn`.
6. Apply sysctl baseline (§6); verify AppArmor is enforcing.
7. Install CrowdSec or fail2ban; set up `auditd` rules + AIDE baseline.
8. Ship logs centrally; set chrony.
9. Run `lynis audit system`, fix top findings, re-run and note the score.
10. Document deviations; schedule a re-scan.

### B. Harden a Windows 11 workstation
1. Fully patched; BitLocker on with recovery key stored safely.
2. Daily use with a **standard** account; separate admin account.
3. Defender: real-time, cloud protection, Tamper Protection, PUA blocking; turn on Memory Integrity.
4. ASR rules in Audit → review events → Block.
5. Firewall on; SMBv1 off; disable LLMNR/NetBIOS if not needed.
6. Remove unused apps/features; check startup items with Autoruns.
7. Apply Microsoft baseline (domain) or Hardentools / HardeningKitty (standalone).
8. Password manager + FIDO2/passkeys for important accounts.
9. Audit with HardeningKitty; save the report as your baseline.

### C. Active Directory quick wins
1. Run **PingCastle** → fix the top 10 findings.
2. Deploy **Windows LAPS**.
3. Add admins to **Protected Users**; separate Tier 0 admin accounts.
4. Enable NTLM auditing → map dependencies → plan to restrict.
5. Enforce SMB signing and LDAP signing/channel binding.
6. Scan ADCS with **Locksmith**; fix vulnerable templates.
7. Disable Print Spooler on DCs; remove unconstrained delegation.
8. Use **BloodHound CE** to find and cut remaining attack paths.
9. Re-run PingCastle; track score over time.

### D. Web server / TLS check
1. Apply Mozilla "Intermediate" TLS config; automate certificates.
2. Add security headers (§9); hide server versions.
3. Test: SSL Labs + testssl.sh + MDN HTTP Observatory + internet.nl.
4. Set CAA records; enable HSTS (preload only when sure).
5. Re-test after every config change.

### E. Continuous compliance loop
1. Define baseline (CIS L1 + vendor baseline) in Git.
2. Enforce via Ansible/GPO/Intune.
3. Scan weekly (OpenSCAP / HardeningKitty / Prowler / Wazuh SCA).
4. Alert on drift; ticket remediation.
5. Review exceptions quarterly; update baselines when new OS versions ship.

---

<div align="center">

**Author / Gresa Hisa**

</div>
