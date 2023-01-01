# Linux Desktop Security, Encryption & Privacy — Advanced Edition

**Practical hardening handbook | Linux laptops, workstations and personal computers**  
**Revision:** 4 November 2026 · Advanced edition with field playbooks  
**Scope:** Personal Linux desktops. Enterprise infrastructure and production servers are covered in the separate `linux-enterprise-and-server-security-guide.md`.

> **Safety:** Back up important files and recovery keys before changing storage, boot, firewall, authentication, or PAM settings. Commands labelled **Inspect** are read-only; commands labelled **Change** alter configuration. Distribution release, desktop environment and installer matter. Never copy an example involving disks or account locks without verifying it against your system.

## Contents

1. Threat modeling and Linux security boundaries
2. Distribution selection and trusted installation
3. Secure Boot, firmware, TPM and physical security
4. LUKS2 full-disk encryption and recovery
5. User accounts, local sign-in and email-free setup
6. Passwords, passkeys, FIDO2 and authentication
7. Privileges, sudo, permissions and ACLs
8. Updates, package managers and software supply chain
9. Firewalls and local-network exposure
10. AppArmor, SELinux, Flatpak and application sandboxing
11. Browser security and privacy
12. Online anonymity, Tor and VPNs
13. DNS, Wi-Fi, Bluetooth and network privacy
14. System privacy, telemetry and disk artifacts
15. Files, backups, sync and secure deletion
16. SSH and remote desktop for personal devices
17. Auditing, logs and malware considerations
18. Practical baseline checklist and validation
19. Official references

---

## 1. Threat modeling and security boundaries

A secure desktop is not automatically anonymous. Define **what you protect**, **from whom**, and **what failure looks like**.

| Objective | Primary controls | Does not solve |
|---|---|---|
| Prevent lost-laptop data access | LUKS2, locked screen, firmware integrity | An attacker who gains access while session is unlocked |
| Resist malware | Updates, trusted packages, least privilege, sandboxing | All zero-days and malicious authorized applications |
| Hide activity from local Wi-Fi observers | HTTPS, VPN or Tor depending on threat | Website account tracking and browser fingerprints |
| Avoid account-based cross-site profiling | Separate profiles, anti-tracking, avoiding reused identities | IP and device identifiers by themselves |
| Prevent unauthorized admin changes | Standard user, sudo controls, secure boot | Compromised root account |
| Preserve availability | Offline backups, recovery procedure, updates | Disclosure from an unlocked system |

The operating system, application, browser, local network, ISP, websites and cloud provider each have different visibility. A VPN provider can see some traffic metadata and cannot make logged-in accounts anonymous. Incognito/private browsing mainly limits **local browser history retention**, not websites' visibility of your activity.

**Priority order:** supported OS → updates → LUKS2 → strong authentication → reliable backups → least privilege → browser/network privacy → advanced hardening.

## 2. Distribution selection and trusted installation

- **Ubuntu LTS / Linux Mint:** broad desktop ecosystem; Ubuntu integrates AppArmor. Verify the specific derivative's security-update arrangements and package sources.
- **Fedora Workstation:** rapid supported updates and SELinux enabled by default on standard installations; require regular version upgrades.
- **Debian stable:** conservative package base and documented security support; verify release and package lifecycle.
- **openSUSE Tumbleweed / Leap:** choose based on rolling versus stable maintenance requirements; use built-in update and snapshot tools when supported.
- **Qubes OS:** isolation-focused operating system using virtualized compartments, with hardware compatibility and significant usability requirements.
- **Tails:** live operating system designed for privacy-oriented sessions using Tor; not a replacement for a normal persistent workstation.

**Installation checklist:**

1. Download only from the distribution's official website. Avoid third-party images and preconfigured “hacker” builds.
2. Verify the image using the distribution's published checksum **and signature/authenticity procedure**. A checksum from the same compromised mirror is insufficient authenticity evidence.
3. Update UEFI firmware from the device vendor and enable UEFI boot (not legacy CSM) where practical.
4. Select full-disk encryption in the installer; ensure you understand which partitions are encrypted.
5. Use a long unique account password, an equally strong **separate** disk passphrase, and recovery backups.
6. Install the minimum applications needed, then apply all security updates.
7. Validate encryption and security settings using the inspection commands below.

**Inspect distribution and kernel:**

```bash
cat /etc/os-release   # Distribution, version and ID
uname -r              # Running Linux kernel version
uname -m              # CPU architecture
```

Do not infer support status from kernel version alone: enterprise distributions backport fixes.

## 3. Secure Boot, firmware, TPM and physical access

**UEFI Secure Boot** checks signatures in the boot chain. It helps prevent unauthorized boot components, but it is not synonymous with disk encryption, and its guarantees depend on keys and firmware configuration. **TPM 2.0** can seal disk-unlock secrets to measured boot state; automatic TPM unlocking without an additional PIN/passphrase changes the protection model against theft. An unencrypted EFI system partition is common with LUKS installations; encrypting root does not necessarily authenticate every boot artifact.

**Inspect:**

```bash
mokutil --sb-state                 # Secure Boot status, if mokutil installed
ls /sys/class/tpm/                # Present TPM devices, if exposed
bootctl status                    # systemd-boot status (not universal)
sudo fwupdmgr get-devices         # Firmware devices supported by fwupd
sudo fwupdmgr get-updates         # Available vendor firmware updates
```

`mokutil` is often packaged separately. `bootctl` is most relevant to systems using systemd-boot. **Change:** install firmware updates only after checking vendor guidance, charging the laptop, creating backups and protecting disk recovery materials.

Physical security: disable automatic login; require password after sleep; set short inactivity lock and screen blanking; consider an appropriate boot PIN; lock the firmware setup with a unique admin password where useful. Firmware passwords do not replace LUKS. Verify whether suspend-to-RAM, suspend-to-disk, and external ports meet your theft threat model.

## 4. LUKS2 full-disk encryption

**LUKS2** is the standard Linux encrypted block-device format commonly implemented with `cryptsetup` and `dm-crypt`. It uses a volume encryption key protected by one or more passphrase/key slots; newer installations commonly use Argon2-based key derivation. It protects data **at rest** while powered off, not files already available to a compromised or unlocked user session.

**Inspect storage without changing it:**

```bash
lsblk -o NAME,TYPE,FSTYPE,SIZE,MOUNTPOINTS
findmnt -no SOURCE /
sudo cryptsetup status cryptroot       # Replace cryptroot with actual mapped name
sudo cryptsetup luksDump /dev/nvme0n1p3  # Example only: verify the real LUKS device
```

`lsblk` identifies disk structure; `findmnt` finds the root source; `cryptsetup status` reports a mapped encrypted device; `luksDump` reports LUKS metadata but not decrypted content. Never paste disk identifiers from examples into write commands.

**Encryption choices:**

| Mechanism | Use | Main caution |
|---|---|---|
| LUKS2 passphrase | Laptop root/home/swap at rest | Recovery passphrase and header are critical |
| TPM2-bound LUKS | Convenient device-bound unlock | PCR changes, firmware updates and recovery; auto-unlock is not always theft-resistant |
| LUKS2 + hardware token | Additional unlock factor on supported stacks | Token loss and recovery planning |
| `fscrypt` | Selected supported filesystem directories | Not a replacement for encrypting swap and unrelated partitions |
| `age` or GPG | Encrypting files for transport and backups | Key management and metadata exposure |

**Recovery planning:** Keep a verified separate recovery credential offline, protect it from the device itself, and consider an encrypted LUKS header backup stored separately. A header backup is **sensitive**: it may preserve old unlock slots and must not be shared publicly. Testing recovery on a spare machine or carefully controlled environment is preferable to experimenting on your only system. If the key material and header are both lost, data may be unrecoverable. Secure Boot, TPM, kernel and initramfs changes can affect automated unlocking.

**Swap and hibernation:** verify swap is encrypted; hibernation writes memory contents to disk and demands an encryption-aware resume configuration. Some systems omit or restrict hibernation by default.

## 5. Accounts and signing in without email

A normal Linux desktop generally supports **local account creation without providing an email address**. GNOME, KDE, distro installers and display managers differ, but a Linux user is principally a local identity (`UID`, group memberships and password hashes), not an online identity. Optional cloud integrations such as GNOME Online Accounts, browser sync or vendor accounts can be declined.

**Inspect:**

```bash
id                         # Current UID and group memberships
getent passwd "$USER"       # Your local directory entry
getent group sudo           # Debian/Ubuntu administrative group, if present
getent group wheel          # Fedora/RHEL administrative group, if present
```

`/etc/passwd` is normally readable and does **not** hold plaintext passwords; local password hashes are normally protected in `/etc/shadow`.

Recommended separation: one everyday account, administrator access only for approved changes, distinct browser profiles for different identities, and dedicated separate testing environments for untrusted tools. Do not use the root account as a daily interactive desktop login. Avoid automatic login and shared accounts.

## 6. Passwords, passkeys, FIDO2 and authentication

Use long, unique passwords and a reputable password manager. FIDO2/WebAuthn security keys or passkeys provide phishing-resistant website authentication when deployed correctly. Logging into the Linux desktop with a security key is a **separate** PAM/systemd authentication integration, and availability depends on distribution, desktop environment and hardware. A FIDO2 token cannot decrypt every LUKS setup without explicit compatible enrollment.

**Inspect password/account aging:**

```bash
passwd -S "$USER"           # Account password status (format varies)
chage -l "$USER"            # Password aging metadata
loginctl session-status     # Current session details
```

**PAM caution:** A faulty edit to `/etc/pam.d/*` can lock out every login. Never deploy online examples for PAM, MFA or token-based login without a verified rescue path and console access. Prefer supported distribution workflows. Biometrics may offer convenience, but an attacker with a currently unlocked session bypasses the login barrier.

## 7. Privileges, sudo, permissions and ACLs

Linux enforces discretionary access control through owner/group/other permissions, and can add ACLs and mandatory access controls (SELinux/AppArmor). `sudo` permits controlled elevation; **polkit** authorizes privileged actions from desktop applications. The presence of sudo permissions does not mean an account should routinely run programs as root.

**Inspect:**

```bash
id
sudo -l                      # Approved commands for the current user
stat -c '%a %U:%G %n' "$HOME"
find "$HOME" -maxdepth 2 -type f -perm /o+w -print  # World-writable files
getfacl "$HOME"             # Extended ACLs when available
```

`find` lists world-writable files only within a limited directory depth; it is a triage check, not a complete audit. Avoid `chmod -R 777`, broad `NOPASSWD: ALL`, installing software with `curl | sudo bash`, and running downloaded tools with root rights without review.

**Change, narrow example:**

```bash
chmod 700 "$HOME/.ssh"        # Restrict your SSH directory
chmod 600 "$HOME/.ssh/id_ed25519"  # Restrict an SSH private key
```

Only apply to paths that exist and after inspecting ownership. `700` means owner read/write/execute only; `600` means owner read/write only. `chmod` changes permission bits, not encryption, ownership or compromised application access.

## 8. Updates and software supply chain

Prefer the distro's signed repositories; install security updates promptly. Flatpak, Snap, AppImage, third-party APT repositories, AUR, PyPI and GitHub release binaries have different trust and maintenance models. A Flatpak may have sandbox restrictions, but extensions/portals and permissions can broaden access. A signed package can still contain unwanted code if the signing key or publisher is compromised.

**Inspect:**

```bash
apt list --upgradable              # Debian/Ubuntu, if apt is used
dnf check-update                   # Fedora/RHEL-family, if dnf is used
zypper list-updates                # openSUSE, if zypper is used
flatpak list --app                 # Installed Flatpak applications
flatpak info --show-permissions org.mozilla.firefox  # If installed as Flatpak
```

**Change (pick only your distro's tool):**

```bash
sudo apt update && sudo apt upgrade
# OR
sudo dnf upgrade --refresh
# OR
sudo zypper update
```

`apt update` refreshes package metadata; `apt upgrade` installs available package updates. `dnf upgrade --refresh` refreshes metadata and upgrades packages; `zypper update` applies suitable updates. Reboot when kernel, firmware or low-level security components require it. Do not run all three commands; they are alternatives.

Do not disable repository signature verification to work around errors. Verify developer identity and release signatures for high-risk tools.

## 9. Local firewalls and network exposure

Linux packet filtering is implemented by kernel facilities such as **nftables** (and compatibility layers). `ufw` and `firewalld` are management frontends; avoid configuring multiple competing frontends blindly. Desktop inbound default-deny may be valuable, but network services and container frameworks can create or manage their own rules.

**Inspect:**

```bash
sudo ss -tulpen                # Listening TCP/UDP sockets and processes
sudo ufw status verbose       # Debian/Ubuntu if ufw installed
sudo firewall-cmd --state     # firewalld if installed
sudo nft list ruleset         # Raw nftables rule configuration
```

`ss` reveals listening sockets, **not** proof that a remote host can reach them. Firewalls may act at host, router, Wi-Fi and VPN levels.

**Change, UFW example for a local laptop only:**

```bash
sudo ufw default deny incoming
sudo ufw default allow outgoing
sudo ufw enable
sudo ufw status verbose
```

Rules are host-level defaults, not a guarantee that every container or forwarding scenario is filtered. Do not enable a deny policy on a machine reached via SSH until appropriate exceptions have been applied and tested at the console. On Fedora with firewalld, use its native zone model instead of mixing examples.

Disable unneeded network shares, remote desktop, development servers and discovery services. Validate exposure from a second device on an authorized test network.

## 10. AppArmor, SELinux and sandboxing

**AppArmor** associates application paths with confinement profiles; it is common on Ubuntu. **SELinux** uses security labels and policies and is commonly enforcing on Fedora. Both are mandatory access control systems distinct from Unix file permissions. Do not globally turn them off to “fix” application errors; inspect denials and correct policy with the distribution's tools.

**Inspect:**

```bash
sudo aa-status            # AppArmor profiles/modes; Ubuntu where installed
getenforce                # SELinux mode; Fedora/RHEL where available
sestatus                  # More SELinux details
flatpak list --app         # Sandboxed app inventory
```

AppArmor complain mode logs but does not enforce the same restrictions as enforce mode. SELinux `Permissive` logs denials without enforcing them; `Disabled` eliminates protection. Containerization and Flatpak are isolation layers, not immunity from browser or kernel attacks.

Desktop app permissions: inspect access to camera, microphone, notifications, location, filesystems and startup services. Review Flatpak overrides and XDG desktop portals. Prefer Wayland where supported for improved isolation between graphical clients, recognizing that app/screen-sharing portals still grant capabilities.

## 11. Safer browsers

**Firefox:** security updates, HTTPS-only mode, enhanced tracking protection, separate profiles/containers, cautious extensions and a modern password manager. **Brave:** security updates and built-in tracking protections, with Chromium compatibility trade-offs. **Tor Browser:** explicitly designed for Tor anonymity and fingerprinting resistance; do not recreate it by routing an ordinary browser through a Tor proxy. **Mullvad Browser:** privacy-focused browser designed to reduce fingerprint uniqueness; does not itself route traffic through Tor.

Do not confuse these features:

- **Private/incognito window:** limits some locally stored browsing artifacts; websites and employers/ISPs may still see network activity.
- **Browser profile:** separates cookies and site storage, not necessarily IP address, device identity or installed extensions.
- **DNS-over-HTTPS:** encrypts DNS queries to a chosen resolver; does not conceal all destinations or make browsing anonymous.
- **Tracking protection:** reduces third-party tracking but does not stop account-level correlation.
- **Tor Browser:** supplies a uniform privacy-oriented browser and Tor network routing, but logging into identifying accounts, sharing revealing files, downloading unsafe content or changing fingerprint-sensitive settings can still defeat anonymity goals.

**Practical browser baseline:** automatic updates; disable unneeded extensions; isolate work/personal/testing identities; disallow unnecessary notification/location/camera permissions; use password-manager-generated credentials; consider a dedicated profile for banking. Avoid installing arbitrary “privacy” extensions because unusual combinations may increase fingerprint uniqueness.

## 12. Anonymity, Tor and VPNs

**Anonymity** requires a threat model: who must not be able to link an action to you? Tor Browser may protect against IP-based linking to the destination, but a destination may still learn identity through authentication, payment, uploaded content, habits or vulnerabilities. Tor exit traffic can be observed where it is not end-to-end encrypted. A VPN shifts network trust toward the VPN provider; it is not automatically an anonymity service.

| Tool | Useful for | Limitations |
|---|---|---|
| HTTPS | Encrypting browser  website communications | Domain/server still knows account and network source |
| VPN | Protecting traffic on hostile local networks, routing through provider | Provider trust, DNS/IPv6/leak behavior, logged-in tracking |
| Tor Browser | Anonymous browsing and fingerprint standardization | Identity disclosure through accounts and user behavior |
| Tails | Session-based privacy using Tor and amnesic defaults | Hardware and operational limitations; not immune to compromise |
| Qubes OS | Isolating high-risk work into virtual machines | Doesn't inherently make network activity anonymous |

For privacy-sensitive tasks, avoid mixing identities in the same sessions. Keep software current. Follow Tor Project guidance rather than adding random add-ons to Tor Browser. A Linux username does not have to be an email, but online services still impose their own registration rules; use services allowing local/offline use or optional email only when supported and permitted. Do not misrepresent identity where a service legally requires accurate information.

## 13. DNS, Wi-Fi, Bluetooth and network privacy

**Inspect:**

```bash
ip -brief address             # Network interface IPs
ip route                      # Default and other routes
resolvectl status             # DNS resolvers with systemd-resolved
nmcli connection show         # NetworkManager profiles
rfkill list                   # Radio kill switch state
```

DoH/DoT can protect DNS in transit but the resolver still sees queries. VPN DNS must use intended routes to prevent leaks. On public Wi-Fi, prefer HTTPS, avoid file-sharing/discovery and review automatic connection settings. MAC address randomization can reduce local tracking on supported devices, but it is not an anonymity guarantee and may affect enterprise network access. Disable discoverable Bluetooth when not needed; pair only expected devices; remove stale pairings.

## 14. Desktop privacy and telemetry

Review desktop and distro settings for crash reporting, diagnostics, location access, search indexing, recent files, online accounts, clipboard managers and cloud synchronization. On GNOME or KDE, some settings are per-user and vary by release. A service-disabled label doesn't imply all network communication has stopped.

**Inspect autostarts and user services:**

```bash
systemctl --user list-unit-files --state=enabled
ls -la ~/.config/autostart 2>/dev/null
systemctl list-timers --all
```

Disable only features you understand; logging and crash reports can be useful for troubleshooting. Application caches, thumbnails, swap, browser profiles and backup archives can contain sensitive data even after manually deleting a document. Disk encryption protects powered-off storage; it does not erase synced copies.

## 15. Backups, file encryption and deletion

Use a **3-2-1-style backup strategy**: multiple copies, on different media, with at least one offline/off-site. Encrypt backup destinations; test restore procedures at least quarterly and before major OS changes. Cloud sync is not an independent backup if ransomware or accidental deletion propagates to all synced devices.

Useful tools: **restic** and **BorgBackup** for encrypted deduplicated backups, `age` for file encryption, and distro snapshot tools (`btrfs`, Snapper, Timeshift where appropriate). Snapshots alone are not off-device backups.

**Inspect:**

```bash
lsblk -f                         # Mounted/encrypted filesystems
findmnt /                        # Root filesystem
systemctl list-timers --all      # Backup timers, if configured
```

On SSDs, `shred`/overwrites often cannot reliably erase all flash translations and spare cells. For sensitive device disposal, rely on full-device encryption from the beginning and vendor-approved secure erase/sanitize or cryptographic erase with verifiable procedures. Removing a file is not proof of secure erasure.

## 16. SSH and remote desktop

A desktop doesn't need an SSH server simply because it has an SSH client. Avoid exposing SSH, VNC, RDP-compatible gateways or development services to the public internet. For authorized remote access, prefer VPN/private networking, public-key authentication and minimum necessary ingress.

**Inspect:**

```bash
systemctl is-enabled ssh 2>/dev/null || systemctl is-enabled sshd 2>/dev/null
sudo ss -tlnp | grep ':22 ' || true
ssh -V
```

`ssh -V` reports the client version; an installed client does not imply a running SSH server. An `ss` result with `127.0.0.1` is not equivalent to listening on `0.0.0.0`. Firewall exposure must still be assessed independently. Preserve a second session before changing remote authentication.

## 17. Logs and compromise triage

**Inspect:**

```bash
journalctl -p warning -b --no-pager    # Warnings from current boot
systemctl --failed                    # Failed services
last -n 15                            # Recent session history (if available)
ss -tulpen                            # Open listeners
ps aux --sort=-%cpu | head -n 15      # High-CPU processes
```

Logs can be incomplete, volatile or altered by root-level attackers. A single unusual process name is not proof of malware. Preserve original timestamps, suspicious binaries, package metadata and relevant logs when investigating; do not upload sensitive reports or tokens to public repositories. If compromise is suspected, isolate the device, preserve evidence, rotate credentials from a known-clean device, and consider clean reinstallation rather than trusting ad hoc malware removal.

## 18. Baseline checklist and testing

- [ ] Supported Linux release and timely security/firmware updates
- [ ] Trusted installation image verified through official authenticity instructions
- [ ] UEFI Secure Boot reviewed and enabled where compatible
- [ ] LUKS2 encryption protects sensitive partitions and swap
- [ ] Offline recovery credential safely stored and restore method verified
- [ ] Automatic login disabled; screen locks on sleep/inactivity
- [ ] Unique account and disk passphrases; password manager and MFA used
- [ ] Local non-root account for normal work; narrow sudo membership
- [ ] Inbound network exposure inventoried; firewall configured for role
- [ ] AppArmor or SELinux active where supported
- [ ] Unnecessary services, remote access and autostarts disabled
- [ ] Browser updated, extensions limited, identities separated
- [ ] Privacy settings, DNS/VPN assumptions and cloud accounts reviewed
- [ ] Encrypted independent backups restored successfully in a test
- [ ] Periodic review of logs, privileged users, listeners and updates

**Verification sequence:** start with `cat /etc/os-release`, `lsblk -f`, `mokutil --sb-state`, `id`, `ss -tulpen`, distro firewall status, `aa-status` or `getenforce`, and backup restore test. Document baseline, exceptions, owners and date. Never report an unevaluated setting as “secure.”

## 19. Official references and maintained resources

- [Ubuntu security platform features](https://ubuntu.com/security/platform-security)
- [Ubuntu full-disk encryption explanation](https://documentation.ubuntu.com/security/security-features/storage/encryption-full-disk/)
- [Debian Security Team](https://www.debian.org/security/)
- [Fedora Security](https://docs.fedoraproject.org/en-US/quick-docs/selinux-getting-started/)
- [Fedora firewalld](https://firewalld.org/documentation/)
- [cryptsetup / LUKS project](https://gitlab.com/cryptsetup/cryptsetup)
- [systemd cryptenroll manual](https://www.freedesktop.org/software/systemd/man/latest/systemd-cryptenroll.html)
- [nftables documentation](https://wiki.nftables.org/)
- [AppArmor documentation](https://apparmor.net/)
- [Flatpak sandbox permissions](https://docs.flatpak.org/en/latest/sandbox-permissions.html)
- [Tor Browser official guidance](https://support.torproject.org/tor-browser/getting-started/about-tor-browser/)
- [Tor Browser fingerprinting defenses](https://support.torproject.org/tor-browser/features/fingerprinting-protections/)
- [Tails](https://tails.net/)
- [Qubes OS](https://www.qubes-os.org/)
- [Restic documentation](https://restic.readthedocs.io/)
- [BorgBackup documentation](https://borgbackup.readthedocs.io/)
- [Mozilla Firefox privacy](https://support.mozilla.org/en-US/products/firefox/privacy-and-security)

---

**Author**  
Developed by Gresa Hisa (@gresium) — AI & Cybersecurity Engineer | AI & Machine Learning Specialist  
GitHub: [github.com/gresium](https://github.com/gresium)

**License note:** Documentation here is original explanatory material; third-party projects retain their own licenses. Check upstream version-specific manuals before production changes.

---

# Part II — Advanced desktop hardening, verification and short how-to procedures

> **Audience:** technically proficient Linux desktop users, security practitioners and authorized assessors. This is desktop/workstation guidance, **not** a server, AD, fleet-management or enterprise deployment manual. Commands have been checked for conceptual accuracy; option availability, default policies and package names differ by release. Test changes in a VM first. **Never paste a hardening script that changes boot, PAM, disks, firewall or LSM settings without a recovery path.**
>
> **Command notation:** `$` = unprivileged shell; `sudo` runs a single command with elevated privileges. Replace placeholders (such as `/dev/DEVICE`) only after identifying the correct object. Output examples aren't evidence of a secure configuration on their own.

## 20. Threat-model worksheet: what each control actually stops

| Adversary / event | Strongest desktop controls | What those controls do NOT stop |
|---|---|---|
| Laptop stolen while powered off | LUKS2 FDE, shutdown, strong passphrase, Secure Boot | Compromise while unlocked; copied recovery key |
| Laptop stolen while suspended | Prefer hibernation with verified encrypted swap or shutdown | Memory attacks, waking an already authenticated session |
| Evil-maid boot tampering | Verified Secure Boot, measured boot, TPM PCR policies, physical control | Compromised firmware, careless recovery prompts |
| Malicious downloaded executable | Origin verification, repository packages, sandboxing, least privilege | User-approved access, sandbox escapes, same-user data theft |
| Browser exploit | Up-to-date browser, site isolation, sandbox, exploit mitigations | Account phishing, authorized site tracking |
| Network observer | HTTPS, trustworthy DNS, VPN when appropriate, Tor for anonymity goals | Browser tracking, logged-in identity, compromised endpoints |
| Local unprivileged attacker | Kernel patches, MAC policy, reduced attack surface | Kernel privilege escalation, vulnerable drivers |
| Malicious admin/root | Minimal persistent trust, reproducible installs, off-device backups | Root can usually inspect sessions and plaintext |
| Cloud/account takeover | Password manager, phishing-resistant MFA, recovery controls | Exposed local data once synchronized or unlocked |

**Short how-to:** (1) State assets: documents, password vault, browser sessions, disk keys. (2) State adversary: thief, website, app, local user, network, targeted attacker. (3) Assign likelihood and impact. (4) Pick mitigations for that adversary. (5) Test the failure and recovery paths. (6) Revisit after hardware/OS changes.

### Operational principle: three different security states

- **Powered off and encrypted:** LUKS primarily protects confidentiality at rest; it does not prove the boot chain was untouched.
- **Booting and unlocking:** initramfs, EFI, firmware and TPM enrollment are part of the trust chain. A password typed into a tampered unlock screen can be stolen.
- **Logged in and unlocked:** programs running under your UID may access broad portions of your home directory. Full-disk encryption is not an app-isolation mechanism.

## 21. Establish a reproducible baseline before changes

**How to — inventory, read-only:**

```bash
cat /etc/os-release                  # Distribution and release
uname -r                             # Running kernel
cat /proc/cmdline                    # Current kernel boot parameters
findmnt -no SOURCE,FSTYPE,OPTIONS / # Root filesystem and mount options
lsblk -o NAME,TYPE,FSTYPE,SIZE,MOUNTPOINTS
systemd-analyze security --no-pager 2>/dev/null | head -35
systemctl --failed --no-pager
```

`systemd-analyze security` evaluates **systemd service sandbox exposure**, not the whole host's security; a high score alone does not prove compromise. Capture package inventory and services in a private, access-restricted location; do not publicly post device serials, usernames, wireless networks or service lists.

```bash
mkdir -p "$HOME/security-audit"
chmod 700 "$HOME/security-audit"
ss -tulpen > "$HOME/security-audit/listening-sockets.txt" 2>&1
systemctl list-unit-files --state=enabled > "$HOME/security-audit/enabled-units.txt"
```

**Verify:** review whether every socket/service has a business or personal use. **Risk:** a desktop may expose services only on loopback; distinguish `127.0.0.1` and `::1` from wildcard `0.0.0.0`/`::` and specific LAN IPs.

## 22. High-assurance installation and firmware chain

**How to — before installing:**

1. Obtain ISO and verification instructions from the **distribution's official domain**. Compare SHA256 to an **authenticated** manifest; prefer checking the vendor's cryptographic signature after validating the signing key independently.
2. Update UEFI/BIOS through vendor-supported updates (`fwupdmgr` when supported), preferably before sealing TPM keys.
3. In firmware setup, disable unneeded external boot options and legacy boot, establish a firmware administrator password where meaningful, and enable Secure Boot *when supported by your chosen distribution*. Firmware passwords are not equivalent to disk encryption.
4. Prefer installer-supported **LUKS2 root encryption**. Keep recovery material offline. Check swap, hibernation and external drives separately.
5. After install, confirm the actual boot state and encryption rather than relying on a checkbox you saw during setup.

**How to — checks:**

```bash
bootctl status                 # Useful on compatible systemd/UEFI setups
mokutil --sb-state             # If mokutil installed; reports Secure Boot state
fwupdmgr get-devices           # If fwupd and supported devices exist
fwupdmgr get-updates           # Check available firmware updates
ls /sys/firmware/efi/efivars   # EFI variables present if booted through UEFI
```

**Deeper point:** signed boot components constrain *which binaries can load*, but the actual protection depends on trust anchors, bootloader configuration, initramfs, kernel command line, updates, and whether third-party signing keys were enrolled. A valid signature does not guarantee an app is benign. A proprietary closed firmware chain remains a separate trust problem.

**How to — recovery drill:** before enabling boot-chain restrictions, create a verified bootable recovery USB, keep a spare LUKS recovery method, document how to enter firmware setup and safely access the boot menu, and rehearse unlocking from live media.

## 23. LUKS2 architecture beyond the installer checkbox

### 23.1 Understand the objects

- **Encrypted payload:** the bulk data encrypted using volume keys.
- **LUKS header and keyslots:** metadata and wrapped keys used to unlock the payload. Losing the header can mean losing the entire volume even if you know the passphrase.
- **Unlock factors:** passphrase, high-entropy recovery key, FIDO2 HMAC-secret, supported smartcard or TPM-bound secret. Multiple slots can coexist.
- **Encrypted filesystem vs individual files:** LUKS protects a block device; once mounted, ordinary application processes see plaintext subject to filesystem permissions.

**How to — discover safely:**

```bash
lsblk -f
sudo cryptsetup status cryptroot        # Replace cryptroot with your mapper name
sudo cryptsetup luksDump /dev/DEVICE   # Read only; device must be your LUKS partition
```

`luksDump` exposes keyslot and metadata information, **not plaintext passphrases**. Do not disclose its full output together with host inventory unnecessarily.

### 23.2 Header backups and passphrase rotation

**How to:** identify exact partition (`lsblk -f`), back up user data, then use the documented `cryptsetup luksHeaderBackup` operation **to secure offline storage**. The header backup is sensitive and may enable offline passphrase guessing; never upload it to a public repo or ordinary cloud folder. For key rotation, add and test the new keyslot **before** deleting the old one. Never use `luksFormat` on an existing volume to “turn on encryption”—that initializes the volume and can destroy access to data.

**Verify:** test a newly enrolled passphrase on an unlocked test volume or an authorized offline boot workflow before removing any fallback. Maintain at least one independent recovery path.

### 23.3 TPM and FIDO2 enrollment: trade-offs

**How to — inspect capabilities, read only:**

```bash
systemd-cryptenroll --tpm2-device=list
systemd-cryptenroll --fido2-device=list
sudo systemd-cryptenroll /dev/DEVICE  # Displays enrolled slot types
```

For suitable LUKS2/systemd environments, official `systemd-cryptenroll` supports TPM2, FIDO2 devices implementing `hmac-secret`, recovery keys and passphrases. **Do not blindly enroll a TPM slot:** the `crypttab`/initramfs integration and PCR binding design must match the distribution, and firmware/Secure Boot changes can cause recovery prompts. TPM-only automatic unlocking improves convenience but may weaken protection against certain powered-off theft/evil-maid scenarios compared with requiring an additional startup PIN. PCR 7 ties to Secure Boot policy but by itself does **not** guarantee the intended root filesystem, because a malicious boot context may reuse trusted pre-boot measurements. Use vendor guidance on signed UKIs, measured boot and proper root binding. Source: https://www.freedesktop.org/software/systemd/man/latest/systemd-cryptenroll.html

### 23.4 Swap, hibernation and memory residues

**How to — inspect:**

```bash
swapon --show --output=NAME,TYPE,SIZE,USED,PRIO
cat /proc/swaps
findmnt -t swap
loginctl show-session "$XDG_SESSION_ID" -p IdleHint -p LockedHint 2>/dev/null
```

Determine whether swap is encrypted, uses a random per-boot key, or resides inside an already encrypted logical volume. Hibernation needs a persistent mechanism to decrypt the resume image; random-key swap typically cannot resume. Suspend-to-RAM leaves memory powered and unlocked RAM presents a different attack surface. For high-risk travel, choose full shutdown; validate settings on your hardware.

## 24. Logins, PAM and hardware authentication

### 24.1 Local, offline accounts without email

Linux desktop accounts normally can be local; there is **no inherent requirement** to register an email address for GNOME, KDE, Debian, Fedora, Ubuntu, Mint or Arch login. A distribution may offer an optional online account (for sync, app stores or additional services); skip it when unnecessary. A locally created login is not anonymous to websites, network administrators or the disk owner.

**How to — audit identity:**

```bash
id
getent passwd "$USER"
groups
sudo -l            # Shows permitted sudo operations; requires your password in some setups
```

Use separate non-admin daily work and a privileged account only when operationally justified. Avoid deleting your only admin account; test alternative administrative recovery first.

### 24.2 PAM stack safety

PAM controls authentication, accounts, session setup and passwords. Editing `/etc/pam.d/` carelessly can lock you out; distro tools (e.g., `authselect` on RHEL-derived systems, `pam-auth-update` on Debian-derived systems) may own parts of the stack.

**How to — read-only review:**

```bash
ls -l /etc/pam.d/
grep -R -E 'pam_(faillock|fprintd|u2f|systemd_home|unix)\.so' /etc/pam.d/ 2>/dev/null
```

Use a security key for authentication where supported, enroll **two keys** where possible, retain tested recovery, and confirm both console and display-manager behavior. Biometrics improve convenience but are not substitutes for a strong disk-unlock strategy.

### 24.3 Screen locking and session exposure

**How to:** enable lock-on-suspend and a short automatic idle lock in your desktop's Settings; test it by closing/reopening the laptop lid. Ensure login on wake is required. Compare lock-on-suspend with shutdown for your threat model. Session cookies, SSH agents, clipboard managers and mounted vaults may remain accessible in the unlocked session even with encrypted storage.

## 25. Least privilege, POSIX permissions and ACLs

**How to — inspect your home and sensitive material:**

```bash
stat -c '%A %a %U:%G %n' "$HOME" "$HOME/.ssh" 2>/dev/null
namei -l "$HOME/.ssh/config" 2>/dev/null
getfacl "$HOME" 2>/dev/null
find "$HOME" -xdev -type f -perm /002 -print 2>/dev/null | head -50
```

`chmod 700 ~/.ssh` restricts directory entry to the owner; `chmod 600 ~/.ssh/id_ed25519` is standard for a private key. Do not recursively `chmod 700` or `chown` the entire home indiscriminately: this can break desktop apps, shared assets and access-control semantics. ACLs can grant access beyond simple owner/group/other bits. `sudo` delegates privilege; it does not make untrusted applications safe.

### 25.1 Dangerous file capabilities and SUID inventory

```bash
find /usr/bin /usr/sbin /bin /sbin -xdev -type f -perm -4000 -print 2>/dev/null
getcap -r /usr/bin /usr/sbin 2>/dev/null
```

**Interpretation:** some SUID binaries and file capabilities are legitimate. Compare to distro package ownership, signatures and baseline; **do not delete or strip permissions en masse**. Linux file capabilities can grant narrow operations, but their use must be audited alongside services and namespaces.

### 25.2 Safer scripting defaults

Use `umask 077` in scripts that create sensitive files, robust shell quoting, temporary directories with `mktemp -d`, and avoid echoing passwords into command arguments, shell history or process lists. Never use world-writable directories for trusted scripts. For sudoers, use `visudo` rather than direct ad-hoc edits; privilege rules should be as narrow as feasible.

## 26. Kernel hardening without cargo-cult sysctls

**How to — inspect before modifying:**

```bash
sysctl kernel.kptr_restrict kernel.dmesg_restrict kernel.yama.ptrace_scope 2>/dev/null
sysctl kernel.unprivileged_bpf_disabled 2>/dev/null
sysctl kernel.unprivileged_userns_clone 2>/dev/null  # Some distros do not expose this
cat /proc/sys/kernel/modules_disabled
cat /sys/kernel/security/lockdown 2>/dev/null
```

- `kptr_restrict` and `dmesg_restrict` reduce unprivileged access to kernel address/debug information.
- Yama `ptrace_scope` can constrain process inspection; value meanings and applicability depend on kernel configuration.
- Unprivileged BPF and user namespaces are trade-offs: restricting them may reduce attack surface but break browsers, Flatpak, containers or developer tooling.
- Kernel lockdown integrates with some Secure Boot configurations; it limits certain kernel interfaces but is **not** equivalent to full system integrity.

**Short how-to:** check actual configuration; identify legitimate apps that rely on the feature; look up upstream kernel docs; change **one** setting through a separate file in `/etc/sysctl.d/`; `sudo sysctl --system`; test browser/sandbox functionality; retain recovery instructions. Do not paste a universal hardening sysctl list into a desktop without testing.

**Verify:** `sysctl KEY` after reboot, plus functional tests. **Risk:** excessive restrictions can disable essential security sandboxes and create a *less* secure environment.

## 27. Mandatory access control: actual policy verification

### AppArmor

**How to:**

```bash
sudo aa-status                 # Ubuntu/openSUSE and others if tools installed
cat /sys/module/apparmor/parameters/enabled 2>/dev/null
```

AppArmor profiles constrain program access based on rules. A running AppArmor module does not imply that every application is confined. Review enforcing vs complain profiles and whether your most exposed apps are covered. Use vendor-provided profiles first; develop a custom profile in complain mode only with a tested deployment/rollback process.

### SELinux

**How to:**

```bash
getenforce                     # Fedora and other SELinux-based installs
sestatus
ls -Z "$HOME" 2>/dev/null
sudo ausearch -m AVC -ts recent 2>/dev/null | head -40
```

`Enforcing` means SELinux policy denials apply; it does not demonstrate that all policy is correctly scoped. If an app fails, examine AVC denials, context labels and policy **before** weakening policy. `restorecon` can restore expected labels on suitable paths; it is not a cure for every denial. Avoid `setenforce 0` as a generic troubleshooting shortcut.

**Reference:** https://docs.fedoraproject.org/en-US/quick-docs/selinux-getting-started/

## 28. Sandboxing: Flatpak, portals, namespaces and display servers

The Linux desktop security model historically grants broad access to other processes and files belonging to the same user. Sandboxing attempts to break that assumption; it works only when real filesystem, process, network and device grants are narrow.

**How to — audit Flatpak:**

```bash
flatpak list --app
flatpak info --show-permissions org.mozilla.firefox 2>/dev/null
flatpak override --user --show org.mozilla.firefox 2>/dev/null
```

Use **Flatseal** or `flatpak permission-show`/`flatpak permission-list` (if supported) to review permissions and portals. Test filesystem access, webcam, microphone and downloads. `--filesystem=home` or broad host access undermines application isolation. Flathub publication is not a guarantee of vendor verification; check publisher and provenance.

**How to — display-server check:**

```bash
printf 'Session: %s\n' "$XDG_SESSION_TYPE"
loginctl show-session "$XDG_SESSION_ID" -p Type -p Remote 2>/dev/null
```

Wayland generally offers stronger default client-to-client isolation than X11, but XWayland, screen-capture portals, desktop extensions and accessibility services add exceptions. Electron sandboxing and browser site isolation are separate mechanisms. A sandbox can limit an app while still granting it the files you choose to open.

### Container misconception

A rootless container is not automatically a secure malware-testing sandbox. Container tooling may expose kernel interfaces, mounted home directories, GPU/device interfaces and IPC channels. For unknown high-risk software, prefer a disposable VM with snapshots, minimal sharing and no access to host secrets; VMs also require patching and are not invulnerable.

## 29. Software supply chain and package provenance

**Preferred order for everyday apps:** supported distribution packages with repository signatures and security support; verified official vendor packages when necessary; scrutinized Flatpak publishing sources; independently verified source builds. The ranking changes by project and update model. Avoid piping a downloaded shell script directly into `sudo bash` unless its content, provenance and update path have been evaluated.

**How to — native update operations:**

```bash
# Debian / Ubuntu / Mint
sudo apt update
apt list --upgradable

# Fedora
sudo dnf check-update

# Arch
sudo pacman -Syu        # Full synchronized upgrade; this DOES modify packages
```

`apt update` refreshes metadata; `apt upgrade` changes installed packages. Fedora `dnf check-update` usually returns a distinct exit code when updates exist. Arch upgrades should use a complete synchronized upgrade; partial upgrades are unsupported. For **immutable/atomic** desktops, use the distro-specific transactional mechanism (e.g., `rpm-ostree` or `bootc`) and understand reboot/rollback behavior. Do not mix third-party install frameworks without clear ownership and update strategy.

**How to — inspect origins:**

```bash
apt-cache policy PACKAGE          # Debian-based
rpm -qi PACKAGE                   # RPM-based
pacman -Qi PACKAGE                # Arch-based
flatpak info APP_ID               # Flatpak app provenance and origin
```

Verify signatures/attestations using **official keys acquired through independent trusted channels**. A GitHub star count, filename ending `.deb`, or hash posted on the same compromised download page is weak provenance evidence. Keep build tooling and developer credentials out of the general browsing environment where possible.

## 30. Browser profiles: privacy, exploit isolation and anonymity are separate

| Goal | Practical approach | Pitfall |
|---|---|---|
| Everyday account security | Auto-updating Firefox/Chromium/Brave, HTTPS, phishing protection, password manager | Extension sprawl increases attack surface |
| Reduce cross-site profiling | Distinct profiles/containers, cookie partitioning, tracking prevention | Logged-in accounts directly identify the user |
| Anonymous browsing | Official Tor Browser with default anti-fingerprinting posture | Signing into existing accounts can reveal identity |
| Reduce browser fingerprinting | Tor Browser standardization, avoid exotic customization | Too many custom tweaks can make the fingerprint rarer |
| High-risk browsing | Disposable VM + browser isolation + no shared credentials | VM alone does not anonymize IP or identity |

**How to — regular browser:** (1) enable automatic updates; (2) use strict protection where site compatibility permits; (3) minimize extensions; (4) disable unnecessary camera/mic/location access; (5) create separate work/personal profiles; (6) use a password manager and phishing-resistant MFA; (7) review downloads and external app handlers.

**How to — Tor Browser:** install only from https://www.torproject.org/ and verify the signature when possible; avoid extra extensions, plugins and user-agent changes; select **Safer/Safest** security level only with awareness that sites may break. Tor Browser tries to keep users similar through anti-fingerprinting techniques; custom changes can defeat that property. See https://support.torproject.org/tor-browser/features/fingerprinting-protections/ and https://support.torproject.org/tor-browser/features/security-levels/ .

**Important:** private/incognito mode primarily limits local history storage; it is not anonymity against sites, networks or account providers. A VPN masks your original IP from destinations under certain conditions, but shifts trust to the VPN and does not remove browser/account identifiers. Tor is not a guarantee against malicious endpoints, identification through behavior, software compromise or traffic-correlation threats.

## 31. Network egress, DNS and firewall testing

A desktop firewall should reflect actual exposure, not an arbitrary “block everything” ritual. Outbound policy is challenging because GNOME/KDE services, browsers, VPNs, captive portals, time sync and updates make legitimate connections.

**How to — observe network exposure:**

```bash
ip -brief address
ip route
ss -tulpen
resolvectl status 2>/dev/null
nmcli connection show --active 2>/dev/null
```

**How to — identify your active firewall stack:**

```bash
systemctl is-active ufw 2>/dev/null
systemctl is-active firewalld 2>/dev/null
sudo nft list ruleset 2>/dev/null | head -100
```

These are **not interchangeable front ends**. UFW may use nftables via compatibility layers; firewalld may manage nftables; direct nft changes can conflict with them. Select one policy-management approach. Review both IPv4 and IPv6, interface zones, localhost, mDNS, printers, VPN interfaces and ports bound to all interfaces. **Before tightening rules remotely, ensure you won't sever your only administration path.**

**How to — test:** check listening ports with `ss`; from a second device you own on the same network, test only explicitly authorized destination ports. An application listening locally does not necessarily mean it is reachable from the network; an open port does not prove the application is exploitable.

### DNS privacy and leakage

- DNS over HTTPS/TLS protects DNS transport to a configured resolver but does not prevent the resolver from seeing queries, nor does it automatically make DNS anonymous.
- Split DNS can route internal names through a VPN while public names resolve elsewhere; broken split DNS can leak organizational names.
- Browser secure-DNS settings, `systemd-resolved`, NetworkManager, VPN clients and Tor Browser may each select different resolution paths.

**How to:** inspect `resolvectl status`, VPN routes, browser secure-DNS settings, and the resolver specified by each active connection. Validate before/after with a trustworthy DNS leak-test site, recognizing that such sites themselves observe your traffic.

## 32. Wi-Fi, Bluetooth, USB and peripheral attack surface

**How to — inspect:**

```bash
nmcli radio all
nmcli device status
rfkill list
bluetoothctl show 2>/dev/null
lsusb
```

Disable Bluetooth and Wi-Fi when not needed; remove stale paired Bluetooth devices; use WPA3 where supported without sacrificing compatibility requirements; disable auto-joining unknown hotspots; turn off automatic USB media execution/mount actions where the desktop exposes such preferences. USB devices can present themselves as keyboards, storage or network adapters; file antivirus does not solve malicious USB HID risk.

**USBGuard:** for higher-assurance desktops, evaluate device-allowlisting under controlled testing. An overly strict policy can block your keyboard, hardware token or recovery device. Never deploy it without an out-of-band recovery plan. Official docs: https://usbguard.github.io/ .

## 33. Local secrets: clipboard, agents, keyrings and browser state

**How to — check SSH agent:**

```bash
ssh-add -l                 # Lists public key fingerprints held by current agent
printf 'Agent socket: %s\n' "$SSH_AUTH_SOCK"
find "$HOME/.ssh" -maxdepth 1 -type f -printf '%f %m\n' 2>/dev/null
```

An SSH agent stores available signing capability in a running session; a compromised process with access to the agent socket may request signatures. Use hardware-backed keys and agent constraints where available. Disable agent forwarding unless essential and narrowly trusted. Keep password vaults locked when not in use; enable strong master passwords and MFA on synchronized vault accounts. Consider the recovery model before choosing cloud-sync or local-only secrets.

**How to — investigate accidental secrets exposure:** search **your own** shell history and dotfiles for accidental tokens; use local checks rather than uploading secrets to scanning websites. Rotate any exposed secret; deleting a file or a Git commit does not revoke a credential.

## 34. Shell and command-line hygiene

| Risk | Practice |
|---|---|
| Copy/pasted privileged command | Understand flags and effects first; use `--help` or `man` |
| Shell history containing tokens | Avoid placing secrets on CLI; use secure prompts/stdin mechanisms |
| Untrusted `PATH` or aliases | Inspect actual executable with `type -a COMMAND`, package owner, full paths |
| Destructive glob or wrong disk | Use `printf '%s\n'` to preview expansions, confirm `lsblk` and mounts |
| Running graphical app as root | Avoid; use supported privilege brokers or narrowly scoped sudo |
| Shared temporary directory race | Use `mktemp`, strict permissions, safe ownership and atomic operations |
| Dangerous downloaded script | Review source, signature, dependencies, network behavior, privilege needs |

**How to — inspect shell startup modifications:**

```bash
ls -la ~/.config/autostart ~/.bashrc ~/.profile ~/.zshrc 2>/dev/null
systemctl --user list-unit-files --state=enabled
crontab -l 2>/dev/null
```

Read any unexpected autostart entry before running or deleting it. Persistence can be legitimate; installation scripts and desktop applications commonly add startup entries.

## 35. Desktop process boundaries and IPC

**How to — inspect actual processes and credentials:**

```bash
ps -eo user,pid,ppid,comm,args --sort=user | head -70
systemctl --user list-units --type=service --state=running
busctl --user list 2>/dev/null | head -35
```

D-Bus APIs, XDG desktop portals, systemd user services, XWayland and local Unix sockets are part of desktop interoperability and therefore part of the attack surface. Audit third-party shell extensions, remote-control apps, clipboard sync, screen-recording apps and accessibility grants. A user session can contain tokens, notifications and decrypted files across processes that share the same UID; MAC/sandbox policy must actually isolate sensitive resources to reduce this risk.

## 36. Boot integrity, UKIs, signed modules and DKMS

- **UKI:** Unified Kernel Image bundles kernel, initramfs and command line in a PE image that can be signed and measured as a unit. Support varies by distro/bootloader.
- **Signed modules:** Secure Boot and kernel lockdown can prevent some unauthorized kernel modules; NVIDIA, VirtualBox and DKMS updates may need signing/key enrollment.
- **MOK enrollment:** additional Machine Owner Keys create another trust anchor; enroll only keys whose private-key custody you understand.
- **Fallback boot:** older kernels and recovery entries can be useful for repair but expand boot paths that should be covered by your threat model.

**How to — inspect:**

```bash
uname -r
lsmod | head -30
mokutil --list-enrolled 2>/dev/null | head -50
bootctl list 2>/dev/null
```

**Verify:** after kernel, bootloader or firmware updates, confirm both a normal boot and the documented recovery procedure. If you use TPM-bound unlock, firmware or Secure Boot key changes can alter measurements and force recovery. Do not remove a working recovery key to silence a recovery prompt.

## 37. Filesystem protections, mounts and snapshots

**How to — enumerate:**

```bash
findmnt -R / -o TARGET,SOURCE,FSTYPE,OPTIONS | head -80
lsblk -o NAME,FSTYPE,MOUNTPOINTS,RO
```

`nosuid`, `nodev`, and `noexec` are useful in correctly chosen locations, but indiscriminate use can break applications, development environments, file managers and packaging. `noexec` also does **not** prevent an interpreter from reading an executable script as data. Btrfs snapshots help reverse changes but are not backups if on the same disk. Filesystem checksums detect certain corruption but do not replace authentication or encryption. Encrypted home folders and FDE solve different exposure scenarios.

**How to:** enumerate mount points; assign specific trust boundaries; test application behavior; configure only supported options via your distro tooling; verify mounts after reboot.

## 38. Backups, recovery and secure destruction

**How to — resilient desktop backup design:**

1. Maintain **three copies** of important data, across at least two media or failure domains, with one copy offline or otherwise protected from accidental deletion/ransomware.
2. Use authenticated encrypted backup tools such as **restic**, **Borg** or a reputable supported backup application; choose a key management scheme you can recover.
3. Include dotfiles, browser profiles, SSH public/private key recovery strategy, password vault exports only when safely encrypted, and LUKS recovery metadata **without putting plaintext secrets in the repository**.
4. Test **restoration**, including a sample file, a complete user profile and boot recovery where feasible.
5. Treat synced cloud folders as **synchronization**, not independent historical backup.

**How to — verify integrity of a restored file:**

```bash
sha256sum original-file restored-file
```

Matching digests demonstrate byte equality for those copies; they do not prove malware absence or backup completeness. Secure deletion on SSDs, wear-leveled devices and snapshots is complex: `shred` cannot be relied upon for comprehensive erasure. For retirement of encrypted media, follow vendor secure erase/sanitize guidance, key destruction policies and backup retention requirements.

## 39. Privacy beyond “turn off telemetry”

Privacy exposure comes from applications, network identity, advertising IDs, crash reports, accounts, browser sync and third-party integrations—often more than the base OS itself.

**How to — local privacy inventory:**

```bash
flatpak list --app
systemctl --user list-unit-files --state=enabled
find ~/.config/autostart -maxdepth 1 -type f -print 2>/dev/null
nmcli connection show 2>/dev/null
```

Check desktop settings for **Online Accounts**, location services, microphone, camera, background apps, file indexing, nearby sharing and crash reporting. Decisions should be based on what each feature sends and to whom; disabling OS metrics is not the same as stopping browser/app telemetry. Keep critical security update checks enabled. If you use email aliases and pseudonyms, remember that payment, recovery contact, sign-in history, cookies and behavior may still link identities.

### Anonymous/pseudonymous use and identity separation

**How to:** define separate identities and their purposes; use distinct browser profiles or hardened isolated workspaces, passwords and recovery factors; avoid sharing persistent cookies, files with identifying metadata, contacts or accounts; be aware that VPN and Tor affect IP attribution, **not** the identity declared to a service. You may often create a Linux **local user without any email**; third-party services choose their own registration requirements, which cannot be universally bypassed.

**Metadata check:** images and documents can include GPS, authors, device models, revision history or hidden contents. Remove metadata with application-native export/redaction features, then verify the exported artifact. Metadata tools such as ExifTool can help inspect files, but content itself may identify you even when metadata is removed.

## 40. Host-based detection and incident-response triage

**How to — read-only local triage:**

```bash
who
last -n 15 2>/dev/null
journalctl -p warning -b --no-pager | tail -60
journalctl --user -b --no-pager | tail -40
systemctl --failed --no-pager
ss -tupen
```

Inspect relevant login events, unexplained sudo use, new packages, new autostart entries, unexpected outbound sockets and modified sensitive files. `last` may be empty on systems without the relevant accounting records; missing entries don't prove nothing happened. Malware scanners have limited coverage and create false positives; prioritize provenance, isolation, logs and verified backups.

**Incident short how-to:** (1) Stop accessing sensitive accounts on a suspected compromised system. (2) From a separate trusted device, revoke/rotate credentials and sessions. (3) Preserve volatile evidence if professionally required and authorized; power-off versus live capture is a deliberate trade-off. (4) Isolate network access when containment is appropriate. (5) Restore from independently verified media or reinstall if trust is lost. (6) Investigate the entry point; restoring a backup without fixing it can reintroduce compromise.

## 41. Advanced audit command reference

| Question | Command | What to confirm |
|---|---|---|
| Are EFI variables available? | `test -d /sys/firmware/efi/efivars && echo UEFI` | Does not alone prove Secure Boot |
| Which disk is encrypted? | `lsblk -f` | LUKS-backed root, swap, external storage |
| What MAC policy is active? | `aa-status` / `sestatus` | App coverage and enforce mode |
| What exposes network ports? | `ss -tulpen` | Address, protocol, UID/process, necessity |
| Is firewall active? | `sudo nft list ruleset` | Real effective rules, IPv4/IPv6, interfaces |
| What services start automatically? | `systemctl list-unit-files --state=enabled` | Legitimate requirement and package ownership |
| What starts in my session? | `systemctl --user list-unit-files --state=enabled` | Surprising user services |
| What are the SUID executables? | `find /usr/bin /usr/sbin -xdev -type f -perm -4000` | Expected against distribution baseline |
| What Flatpak access is granted? | `flatpak info --show-permissions APP_ID` | Broad filesystem/device/network grants |
| What is my kernel lockdown state? | `cat /sys/kernel/security/lockdown` | Mode and whether enforced by boot chain |
| What are my TPM devices? | `systemd-cryptenroll --tpm2-device=list` | Discovery, not a verified sealed-key policy |
| Are updates pending? | Distro-specific package manager | Security patch and reboot requirements |
| What kernel logs are warning? | `journalctl -k -p warning -b` | Investigate context and false positives |
| What does my session expose? | `loginctl show-session "$XDG_SESSION_ID"` | Display protocol, local/remote session |

## 42. Harden by tiers — deployment and rollback

### Tier A: dependable baseline (most users)

- Supported Linux distribution and patched firmware; full-disk LUKS encryption with offline recovery.
- Strong unique login passphrase, automatic lock, fast security updates.
- Minimal trusted applications/extensions; standard non-root desktop session.
- Browser security updates, MFA/passkeys, and encrypted restorable backup.
- Firewall appropriate to the actual network; turn off unnecessary services.

### Tier B: elevated risk (security professionals, frequent travel)

- Validate Secure Boot and boot integrity; evaluate a TPM2+PIN/FIDO2 recovery design **on your actual distribution**.
- Separate browser profiles/identities and user accounts; audit Flatpak grants.
- Review AppArmor/SELinux confinement, background apps, ports and agent sockets.
- Protect peripherals and USB workflows; test shutdown versus suspend risks.
- Rehearse backup restoration and disk recovery; compare against a baseline after updates.

### Tier C: targeted/high assurance (specialist deployment)

- Explicit threat model; choose a security-focused desktop architecture rather than adding contradictory tweaks.
- Verified boot and recovery policy with monitored signing keys and authenticated firmware updates.
- Dedicated isolated VMs/tasks, hardware-based authentication, minimized hardware exposure.
- Strongly constrained applications, verified update provenance, selective network egress restrictions.
- Regular security review, reproducible image/build strategy and a real incident playbook.

**Change-control mini-template:**

```text
Control: 
Threat addressed:
Distribution/kernel/desktop version:
Original state (and how measured):
Change and exact command:
Expected effect:
Side effects / apps to test:
Recovery and rollback:
Post-reboot verification:
Review date:
```

## 43. Common hardening errors that make a desktop worse

1. Disabling user namespaces globally and inadvertently breaking browser sandboxes.
2. Enrolling a TPM disk key without understanding Secure Boot, PCR selection or recovery.
3. Assuming `chmod 700 ~/` stops malware running as the same user.
4. Assuming Flatpak packages are universally sandboxed regardless of grants.
5. Treating Tor/VPN as a replacement for browser/account discipline.
6. Disabling security updates to reduce telemetry or background connections.
7. Installing “privacy scripts” that modify dozens of settings without rollback.
8. Stripping SUID capabilities or SELinux policies without comparing to vendor defaults.
9. Encrypting the root filesystem but leaving sensitive backup media and recovery copies unencrypted.
10. Believing a host is secure because a scanner or systemd service-analyzer reports a good score.
11. Disabling IPv6 instead of constructing an IPv6-aware firewall and leak model.
12. Editing PAM, initramfs or UEFI keys over a fragile remote connection without console recovery.
13. Using full-disk encryption as protection against malware already running in an unlocked session.
14. Publishing host audit output or sensitive dotfiles in a public security GitHub repository.
15. Mistaking removal of file metadata for full anonymity: content, accounts and behavior may identify you.

## 44. Technical references and primary documentation

- Linux kernel documentation — https://docs.kernel.org/admin-guide/ ; https://docs.kernel.org/security/
- Kernel self-protection project — https://kernsec.org/wiki/index.php/Kernel_Self_Protection_Project
- ArchWiki security — https://wiki.archlinux.org/title/Security
- ArchWiki dm-crypt — https://wiki.archlinux.org/title/Dm-crypt
- systemd cryptenroll — https://www.freedesktop.org/software/systemd/man/latest/systemd-cryptenroll.html
- systemd crypttab — https://www.freedesktop.org/software/systemd/man/latest/crypttab.html
- systemd service sandbox analysis — https://www.freedesktop.org/software/systemd/man/latest/systemd-analyze.html
- AppArmor docs — https://apparmor.net/
- Fedora SELinux — https://docs.fedoraproject.org/en-US/quick-docs/selinux-getting-started/
- SELinux Project — https://selinuxproject.org/
- Flatpak sandbox permissions — https://docs.flatpak.org/en/latest/sandbox-permissions.html
- Flatpak portals — https://flatpak.github.io/xdg-desktop-portal/
- nftables wiki — https://wiki.nftables.org/wiki-nftables/index.php/Main_Page
- firewalld docs — https://firewalld.org/documentation/
- UFW documentation (Ubuntu) — https://documentation.ubuntu.com/server/how-to/security/firewalls/
- fwupd — https://fwupd.org/
- USBGuard — https://usbguard.github.io/
- Tor Browser guide — https://support.torproject.org/tor-browser/
- Tor fingerprinting — https://support.torproject.org/tor-browser/features/fingerprinting-protections/
- Mozilla Firefox privacy — https://support.mozilla.org/en-US/products/firefox/privacy-and-security
- Restic docs — https://restic.readthedocs.io/
- BorgBackup docs — https://borgbackup.readthedocs.io/
- Cryptsetup project — https://gitlab.com/cryptsetup/cryptsetup
- Debian security manual — https://www.debian.org/doc/manuals/securing-debian-manual/
- Fedora security — https://docs.fedoraproject.org/
- NIST SP 800-63B authentication guidance — https://pages.nist.gov/800-63-4/sp800-63b.html

### Document-maintenance rules

- Review commands against **distribution version, kernel version, systemd version and desktop environment**.
- Keep distinct concepts separate: **confidentiality at rest, boot integrity, privilege, app isolation, anonymity, recoverability**.
- For every control, document its failure mode and test it. Avoid blanket claims such as “untraceable,” “fully anonymous,” or “impossible to hack.”
- Do not commit actual credentials, device identifiers, private keys, host telemetry, LUKS headers or recovery keys.

---

**Author**  
Developed by Gresa Hisa (@gresium) — AI & Cybersecurity Engineer | AI & Machine Learning Specialist  
GitHub: https://github.com/gresium

---

# Part III — Advanced field playbooks: configure, verify, recover

These procedures are designed for a **personal Linux desktop or laptop**, not an unattended server. The default is **inspection first**. Each change is optional and should be evaluated against your distribution, filesystem, desktop environment and actual threat model. `sudo` means privileged execution; never use it on unexplained commands. Example paths such as `/dev/DEVICE` are placeholders, **not commands to paste verbatim**.

## 45. Build a machine-specific security inventory

**Why:** Security hardening fails when the operator assumes that the system uses a particular package manager, bootloader, encryption layout, firewall frontend or desktop session.

**How to — inspect:**

```bash
cat /etc/os-release                    # Distribution and release
uname -a                               # Kernel and architecture
hostnamectl                            # Host and operating-system summary
findmnt -no SOURCE,FSTYPE,OPTIONS /    # Root filesystem and mount flags
lsblk -o NAME,TYPE,FSTYPE,MOUNTPOINTS  # Block devices, encryption layers
loginctl show-session "${XDG_SESSION_ID}" -p Type -p Remote  # Wayland/X11
systemctl --failed                     # Failed systemd units
```

**Verify:** Record whether the root filesystem uses LUKS, whether the session is X11 or Wayland, and whether the disk has separate EFI, `/boot`, `/home` and swap partitions. **Risk:** `lsblk` revealing `crypto_LUKS` does not prove that *all* sensitive partitions and hibernation files are encrypted.

## 46. Create a safe rollback point before modifying boot, PAM or networking

**How to:**

1. Create a verified backup of important user files to another physical device.
2. Save the existing configuration (`sudo cp -a /etc/example.conf /etc/example.conf.before-hardening`).
3. Check whether the distribution supports Btrfs snapshots, Timeshift or Snapper. A snapshot on the same disk is not an off-device backup.
4. Keep a known-good bootable rescue medium and a **tested** LUKS recovery secret.
5. For authentication changes, keep an existing administrator session open until a new login has been tested.

**Verify:** Restore one non-sensitive sample file. **Risk:** A snapshot cannot recover the data if the entire disk fails or the encryption header becomes unrecoverable.

## 47. Audit firmware, CPU mitigation and boot integrity

**How to — inspect:**

```bash
mokutil --sb-state              # Secure Boot state; requires mokutil
fwupdmgr get-devices            # Firmware devices supported by fwupd
fwupdmgr get-updates            # Available vendor firmware updates
cat /sys/kernel/security/lockdown 2>/dev/null  # Kernel lockdown mode if exposed
find /sys/devices/system/cpu/vulnerabilities -maxdepth 1 -type f -print -exec cat {} \;
```

**Verify:** A firmware update was supplied by your device vendor, Secure Boot is actually enabled, and CPU vulnerability files report the applicable mitigations. **Risk:** Secure Boot alone is not proof of a fully measured or tamper-resistant boot chain; proprietary drivers and DKMS modules may require compatible signing. Back up data and recovery information **before** UEFI key or firmware changes.

## 48. Threat-model LUKS2 key storage, not merely “enable encryption”

**How to — inspect:**

```bash
lsblk -f
sudo cryptsetup status cryptroot     # Only if your mapping is called cryptroot
sudo cryptsetup luksDump /dev/DEVICE # Replace with the actual LUKS partition
cat /etc/crypttab
swapon --show
```

**Interpretation:** LUKS2 keyslots protect the master key using one or more passphrases, recovery secrets or tokens. A TPM-bound unlock can provide convenience and measured-state binding; adding a user PIN increases resistance to an attacker who steals the powered-off machine. Hardware enrollment depends on `systemd-cryptenroll`, initramfs integration and your distribution's boot stack.

**Safe how-to:** Confirm LUKS partition → create a separately stored recovery secret → verify recovery → only then evaluate TPM2/FIDO2 enrollment following the exact distribution procedure. **Do not** wipe existing keyslots without proving an alternative unlock path. **Risk:** A lost passphrase and untested recovery key means irreversible data loss. An unlocked system exposes decrypted files regardless of LUKS.

## 49. Treat hibernation, suspend and swap as different attack surfaces

**How to — inspect:**

```bash
swapon --show --output NAME,TYPE,SIZE,USED,PRIO
cat /proc/cmdline
findmnt -t swap
systemctl status systemd-suspend.service systemd-hibernate.service --no-pager
```

**Interpretation:** Hibernation writes a memory image to persistent storage; encrypted root does not automatically guarantee that the target swap area is encrypted. Suspend-to-RAM leaves secrets in memory. If physical seizure or device theft is a central threat, consider shutting down rather than suspending. **Verify:** Check the actual swap device path, encryption mapping, resume configuration, and whether system resume works after updates. **Risk:** Random-key encrypted swap can conflict with hibernation unless the workflow is specifically designed for it.

## 50. Separate routine accounts from administrative authority

**How to — inspect:**

```bash
id
getent group sudo wheel
sudo -l
getent passwd "$USER"
find /etc/sudoers.d -maxdepth 1 -type f -print 2>/dev/null
```

**Change, only after verifying the distro's admin group:** Create a standard daily account through your graphical Users settings or the distribution's documented `useradd`/`adduser` flow. Remove unnecessary admin membership using the distribution's supported account-management tool. Use `visudo` to modify sudoers rather than editing it blindly.

**Verify:** Daily actions work without elevation; privileged actions require intentional authorization. **Risk:** Removing the final working administrator or misconfiguring PAM/sudo can lock you out. A normal user session can still access everything that user owns, so an admin separation does not fully contain malicious apps.

## 51. Passwords, local sign-in and security keys

**How to:**

1. During Linux desktop installation create a **local account**, which normally requires no Microsoft, Google or distro-vendor email.
2. Prefer a long, unique login passphrase and an encrypted password manager with separate recovery material.
3. Use FIDO2/WebAuthn security keys for websites that support phishing-resistant authentication.
4. Treat PAM hardware-token login as an advanced change: confirm distro-specific module ordering and preserve password/recovery access first.

**Inspect:**

```bash
passwd -S "$USER"             # Password status (format varies)
loginctl list-sessions
getent passwd "$USER"
```

**Verify:** Screen-unlock, fresh desktop login and recovery login each work after a reboot. **Risk:** A FIDO2 key used for web passkeys is not automatically configured for the Linux greeter or disk unlock; those are separate integrations.

## 52. Audit POSIX file permissions, ACLs and inherited risk

**How to — inspect:**

```bash
umask
stat -c '%a %U:%G %n' "$HOME" "$HOME/.ssh" 2>/dev/null
getfacl "$HOME" 2>/dev/null
find "$HOME" -xdev -type f -perm /002 -print 2>/dev/null
```

**Change:** Use `chmod` only on the **specific** file or directory whose permissions you understand. Private files often need owner-only access, but execute bits and ACLs differ for directories and application data. Never recursively run `chmod -R 700 ~` or `chown -R` on system directories: this breaks software and may conceal the actual policy problem.

**Verify:** `stat`/`getfacl` show the intended owner, group and additional ACL entries. **Risk:** A user-owned executable launched by that same user can usually read user-owned secrets unless application confinement blocks it.

## 53. Identify surprising SUID/SGID binaries and capabilities

**How to — inspect:**

```bash
find /usr /opt -xdev \( -perm -4000 -o -perm -2000 \) -type f -print 2>/dev/null
getcap -r /usr /opt 2>/dev/null
```

**Interpretation:** SUID allows execution with the file owner's effective privileges; SGID changes the effective group. File capabilities grant narrower privileges such as network binding. Both can be intentional. **Verify:** Compare each binary and capability with your distro's package database (`dpkg -S`, `rpm -qf`, or `pacman -Qo` depending on distro), then assess whether it is expected. **Risk:** Blanket removal of SUID bits/capabilities can break authentication, networking and sandbox functionality.

## 54. Make SELinux/AppArmor enforcement observable

**How to — inspect:**

```bash
command -v getenforce && getenforce       # SELinux, common on Fedora
command -v sestatus && sestatus
command -v aa-status && sudo aa-status    # AppArmor, common on Ubuntu
cat /sys/kernel/security/lsm 2>/dev/null  # Active Linux Security Modules
```

**Verify:** Confirm the chosen framework is **enforcing**, not merely installed. Identify whether the specific high-risk application has a policy; the existence of SELinux/AppArmor does not imply every application is fully confined. **Risk:** Disabling enforcement to fix a blocked application removes a protection boundary. Investigate denial logs, fix labels or adjust narrowly scoped profiles instead.

## 55. Evaluate Flatpak permissions rather than trusting the label

**How to — inspect:**

```bash
flatpak list --app
flatpak info --show-permissions APP_ID
flatpak override --user --show APP_ID
```

**Interpretation:** Broad `home`/`host` filesystem access, X11 sockets, arbitrary D-Bus access, or device permissions can materially weaken confinement. Portals can grant selected files without permanent home-directory access. **Change:** Prefer the application's own permission UI or a well-understood `flatpak override --user` adjustment after confirming it will not break necessary functionality.

**Verify:** Relaunch the app and repeat `flatpak info --show-permissions` plus `flatpak override --user --show`. **Risk:** A Flatpak package is **not necessarily** more trustworthy than a distro package; source reputation, granted permissions, packaging provenance and update cadence still matter.

## 56. Wayland, X11, accessibility services and screen capture

**How to — inspect:**

```bash
echo "$XDG_SESSION_TYPE"
loginctl show-session "$XDG_SESSION_ID" -p Type -p Remote
systemctl --user list-units --type=service --state=running
```

**Interpretation:** Wayland can reduce some traditional X11 cross-application input/screen observation, but compositor portals and accessibility permissions still matter. Prefer a well-maintained Wayland desktop session when your applications support it; verify actual portal prompts for screen sharing and remote control. **Risk:** Unsupported workflows sometimes silently fall back to X11/XWayland; no graphical display system makes malicious software harmless after you grant it broad access.

## 57. Use a real application trust workflow

**How to:**

1. Prefer official distro repositories for core software and security-sensitive packages.
2. When using Flatpak, validate publisher, remote, sandbox permissions, and update policy.
3. Avoid `curl URL | sudo sh`; download, inspect and authenticate installers first.
4. Investigate vendor signature verification and reproducible builds where available.
5. Remove abandoned repositories or PPAs; they retain software-delivery authority.

**Inspect:**

```bash
# Debian/Ubuntu:
apt-cache policy firefox 2>/dev/null
find /etc/apt/sources.list.d -maxdepth 1 -type f -print 2>/dev/null
# Fedora:
dnf repolist 2>/dev/null
# Arch:
pacman -Qm 2>/dev/null
```

**Verify:** Every installed tool has a trusted source, known support window and plan for security updates. **Risk:** A successful package signature proves provenance from a key, not that the publisher is trustworthy or the program is vulnerability-free.

## 58. Firewall policy: inventory first, then test on the real interface

**How to — inspect:**

```bash
ss -tulpen
sudo nft list ruleset
sudo ufw status verbose 2>/dev/null
sudo firewall-cmd --get-active-zones 2>/dev/null
```

**Interpretation:** `ss` shows listeners and binding addresses; `nft list ruleset` shows the kernel's actual netfilter configuration. UFW and firewalld are *frontends*, not separate guarantees. A service bound to `127.0.0.1` is not directly listening on a network interface. A firewall does not stop a malicious permitted application from making outbound connections unless egress is explicitly constrained.

**Safe how-to:** Identify your active firewall manager → review active zones/interfaces → define the desired inbound policy → apply one controlled change → test from another authorized device on the same network. **Risk:** Enabling conflicting firewall managers or applying rules over SSH can disconnect your access.

## 59. Check DNS resolver behavior and VPN leakage assumptions

**How to — inspect:**

```bash
resolvectl status 2>/dev/null
ip route
ip -6 route
nmcli connection show --active 2>/dev/null
```

**Interpretation:** DNS-over-HTTPS or DNS-over-TLS protects certain resolver queries in transit; it does not conceal all visited websites or traffic metadata. A VPN changes which network sees your traffic, not your identity on websites where you log in. IPv6, split-tunnel rules, browser DNS configuration and VPN disconnection can affect routing.

**Verify:** With the VPN disconnected and connected, compare default routes, DNS resolvers and IP addresses using a trusted leak-test service. Test both IPv4 and IPv6. **Risk:** A remote “what is my IP” service learns your test traffic; choose it knowingly. Never assume “VPN connected” means every application is tunneled.

## 60. Configure browser profiles according to the threat

**How to:**

- **Exploit resistance:** Keep the browser current, limit extensions, enable relevant browser security features and restrict dangerous downloads.
- **Everyday tracking reduction:** Use tracker blocking, site permission limits and separate profiles for distinct online activities.
- **Anonymity:** Use the **official Tor Browser** as intended; do not add fingerprint-uniquifying extensions or log into identifying accounts if anonymity is the objective.
- **Compartmentalization:** Use separate browser profiles or separate OS user accounts for personal, professional and research contexts. A profile alone is not a hardened process boundary.

**Verify:** Inspect per-site permissions for camera/microphone/location, extension inventory, profile storage and saved login state. **Risk:** Private browsing is not anonymous; custom browser tweak collections can increase fingerprint uniqueness or weaken site isolation. Browser user-agent spoofing is not a complete privacy strategy.

## 61. Audit local communication and data leakage pathways

**How to — inspect:**

```bash
systemctl --user list-units --type=service --state=running
ss -xap 2>/dev/null | head -n 50
ps -eo user,pid,ppid,comm,args --sort=user | head -n 60
find "$HOME/.config/autostart" -maxdepth 1 -type f -print 2>/dev/null
```

**Interpretation:** D-Bus services, clipboard managers, screenshot portals, desktop search indexing and secret-service keyrings can expose information within the login session if access controls are too broad. **How to:** Review running user services and application autostart entries; disable only programs you understand and no longer need. **Risk:** Removing the desktop keyring can cause applications to store secrets less safely or prompt repeatedly.

## 62. Investigate USB, Thunderbolt and Bluetooth exposure

**How to — inspect:**

```bash
lsusb
command -v boltctl && boltctl list
rfkill list
bluetoothctl show 2>/dev/null
```

**How to:** Keep firmware updated; disable Bluetooth when not needed; review pairing history; inspect Thunderbolt/USB4 authorization and IOMMU configuration on supported hardware; avoid plugging unknown devices into a sensitive workstation. USBGuard is an option for allowlisting on compatible distributions, but requires a recovery plan for keyboard and mouse access.

**Verify:** New peripheral authorization behaves as expected, and legitimate recovery input devices still work. **Risk:** Aggressive USB policies can lock you out of a laptop at login or during emergency recovery.

## 63. Inspect user services and persistence without assuming malware

**How to — inspect:**

```bash
systemctl --user list-unit-files
systemctl --user list-timers --all
systemctl list-timers --all
find "$HOME/.config/systemd/user" "$HOME/.config/autostart" -maxdepth 2 -type f -print 2>/dev/null
crontab -l 2>/dev/null
```

**Interpretation:** Timers, autostart files and user unit files are normal mechanisms that can also be abused for persistence. **Verify:** For unexpected entries, inspect their contents, package ownership and binary path before taking action. **Risk:** Deleting unfamiliar units may break software updates, file synchronization, desktop portals or backups; preserve evidence before modifying a suspected compromise.

## 64. Harden shells and secrets handling

**How to:**

1. Never place password values, token strings or recovery keys directly into shell commands when an interactive input or secret store is available; command histories and process lists can disclose them.
2. Use strict file creation defaults where appropriate: `umask 077` in a sensitive shell session.
3. Keep private SSH keys protected by appropriate file permissions and, where practical, a passphrase/hardware-backed key.
4. Use `sudo` for narrowly scoped commands; avoid a permanently running root shell for daily tasks.
5. Review shell profiles and plugin managers before installing third-party shell code.

**Inspect:**

```bash
umask
stat -c '%a %n' "$HOME/.ssh" "$HOME/.ssh/config" 2>/dev/null
history | tail -n 10   # Inspect locally; do not publish history
```

**Verify:** Secrets are absent from repository history, terminal transcripts, screenshots and support bundles. **Risk:** Changing shell history settings is not a substitute for avoiding secret exposure in the first place.

## 65. Security logs, audit trails and privacy trade-offs

**How to — inspect:**

```bash
journalctl -b -p warning --no-pager | tail -n 80
journalctl --user -b --no-pager | tail -n 50
systemctl status auditd --no-pager 2>/dev/null
loginctl list-sessions
last -n 10 2>/dev/null
```

**Interpretation:** Journald helps investigate service and kernel failures; auditd can provide more detailed event auditing when explicitly configured. More logs improve forensics but retain more personal activity metadata. **How to:** Define retention goals; protect logs from casual local access; collect baseline activity; test whether logs survive reboot if that matters.

**Verify:** A harmless test event appears where expected. **Risk:** Never publish raw logs with hostnames, usernames, IP addresses, tokens, or file paths into a public repository.

## 66. Use snapshots, encrypted backups and restores as separate controls

**How to:**

1. Maintain at least one offline or otherwise ransomware-resistant backup.
2. Encrypt off-device backups, with a recovery secret stored separately from the backup hardware.
3. Keep backup credentials separate from daily-use credentials when practical.
4. Verify file recovery routinely and perform a full-device restore rehearsal when feasible.
5. Check that browser profiles, password-manager recovery, dotfiles and LUKS header backups are covered as intended.

**Example — inspection only:**

```bash
lsblk -f
findmnt -t btrfs
command -v restic && restic version
command -v borg && borg --version
```

**Verify:** Restore one sample file to a temporary directory and compare its content with the original. **Risk:** A backup encryption password held only inside the encrypted computer creates a circular recovery dependency.

## 67. Secure deletion on SSDs: what is actually possible

**Principle:** `shred` and repeated overwrite passes do not reliably erase all prior versions of data on modern SSDs, copy-on-write filesystems, snapshots or encrypted storage because wear leveling and remapping may preserve old blocks. For a lost-device threat, enabling whole-disk encryption **before** sensitive data is written is more dependable than retrospective overwrites.

**How to:** For decommissioning, first ensure data is backed up, then use the storage vendor's supported secure erase or sanitization mechanism, or retire the encryption keys under a verified full-disk encryption scheme. **Verify:** Validate the drive identity and vendor procedure; retain proof of sanitization where required. **Risk:** Destructive erase commands are intentionally omitted here because selecting the wrong device irreversibly destroys data.

## 68. Incident-response decision tree for a personal Linux workstation

1. **Suspicion, no immediate harm:** Record time, observed symptoms and recent changes. Collect read-only indicators before modifying anything.
2. **Suspected active credential theft or ransomware:** Isolate the device from the network using a trusted mechanism; avoid further logins on that system.
3. **Preserve evidence:** Keep relevant logs and file hashes. Do not upload unredacted incident data publicly.
4. **Use a different trusted device** to revoke exposed sessions/tokens and rotate affected passwords.
5. **Restore confidence:** For substantial compromise, rebuilding from verified installation media and restoring trusted data may be safer than attempting ad hoc cleanup.
6. **Post-incident:** Identify entry point, affected accounts, update controls, test recovery and document lessons learned.

**Inspect:**

```bash
journalctl -b -p err --no-pager
ss -tupn
systemctl --failed
ps auxww --sort=-%cpu | head -n 25
```

**Risk:** These commands provide context, not proof of compromise. Disconnecting or shutting down can lose volatile evidence; a professional forensic case may require a different acquisition procedure.

## 69. Three desktop configurations with explicit trade-offs

| Profile | Protection goal | Recommended focus | Cost / limitation |
|---|---|---|---|
| **Balanced daily desktop** | Theft, commodity malware, routine tracking | Supported distro, updates, LUKS, strong login, backups, least privilege, browser isolation | Most practical; does not defeat a targeted attacker with an unlocked session |
| **Security-research workstation** | Untrusted tools and files | Separate research user or VM, strict artifact handling, MAC auditing, sandbox inspection, dedicated browser profile, rollback | VM escape and shared clipboard/folders remain possible; tool isolation requires design |
| **High-risk travel/privacy setup** | Device seizure and identity linkage | Strong disk-unlock secret, shutdown discipline, minimal installed apps, Tor Browser for anonymous activity, no cross-identity logins, backups stored elsewhere | Inconvenience; behavioral correlation and targeted hardware/firmware attacks remain possible |

**Operational rule:** Select one configuration based on real risks rather than stacking every available tweak. Every hardening change should have an owner, expected benefit, test, and rollback.

## 70. Verification checklist for a real desktop assessment

Use this as a repository issue template or periodic self-audit.

- [ ] OS release is supported; kernel, firmware, packages and browsers are updated.
- [ ] Installation media and package repositories have trustworthy provenance.
- [ ] Root/user data, swap and hibernation paths have been evaluated for encryption.
- [ ] LUKS recovery material is separate, protected, and verified through a recovery test.
- [ ] Boot-chain protection is validated rather than inferred from a single flag.
- [ ] A standard user handles everyday activity; admin elevation is intentional.
- [ ] PAM/login and hardware-key changes retain an independently tested recovery path.
- [ ] Unexpected privileged groups, SUID/SGID binaries and capabilities have been investigated.
- [ ] SELinux/AppArmor status and relevant application confinement are verified.
- [ ] Flatpak permissions and software provenance have been reviewed.
- [ ] The firewall's actual kernel rules and reachable listeners match the desired policy.
- [ ] VPN/DNS behavior has been checked for IPv4, IPv6, and split-tunnel exceptions.
- [ ] Browser profiles, extensions, permission prompts and anonymity practices match the intended threat model.
- [ ] Autostart, user services, peripheral authorizations and local secret stores were reviewed.
- [ ] Backups are encrypted, independent of the laptop, and actually restorable.
- [ ] Incident-response actions and trusted recovery media are ready.

## 71. Further primary references for these playbooks

- [cryptsetup manual](https://gitlab.com/cryptsetup/cryptsetup/-/wikis/home)
- [systemd-cryptenroll manual](https://www.freedesktop.org/software/systemd/man/latest/systemd-cryptenroll.html)
- [ArchWiki: Encrypting an entire system](https://wiki.archlinux.org/title/dm-crypt/Encrypting_an_entire_system)
- [Linux kernel security documentation](https://docs.kernel.org/security/index.html)
- [Linux kernel admin guide](https://docs.kernel.org/admin-guide/index.html)
- [fwupd documentation](https://fwupd.github.io/libfwupdplugin/)
- [SELinux project](https://selinuxproject.org/page/Main_Page)
- [AppArmor documentation](https://apparmor.net/)
- [Flatpak sandbox permissions](https://docs.flatpak.org/en/latest/sandbox-permissions.html)
- [Flatpak sandbox permissions reference](https://docs.flatpak.org/en/latest/sandbox-permissions-reference.html)
- [nftables wiki](https://wiki.nftables.org/wiki-nftables/index.php/Main_Page)
- [NetworkManager documentation](https://networkmanager.dev/docs/)
- [Tor Browser support](https://support.torproject.org/tor-browser/)
- [Qubes OS security guidance](https://www.qubes-os.org/doc/)
- [Ubuntu security updates](https://documentation.ubuntu.com/security/security-updates/)
- [Fedora security guide](https://docs.fedoraproject.org/en-US/quick-docs/selinux-getting-started/)

**Maintenance:** Commands must be tested against the named distro release; not every Linux desktop exposes every command, security feature or service. Prefer official vendor documentation over decade-old hardening gists or one-size-fits-all sysctl collections.


---

# Part IV — Kali Linux and BlackArch: advanced security engineering and pentesting workstations

**Audience:** Security engineers, penetration testers, malware analysts, forensic practitioners and advanced Linux operators working within written authorization. **This part extends the earlier desktop-hardening chapters; it is not a separate enterprise/server guide.**

**Important distinction:** Kali and BlackArch are *tool-oriented operating environments*, not intrinsically hardened or anonymous distributions. Their security posture comes from the host architecture, package trust, isolation, operator discipline, test scope and evidence management. The presence of a tool does not establish a valid finding.

## 72. Kali versus BlackArch: architecture and operational trade-offs

| Dimension | Kali Linux | BlackArch |
|---|---|---|
| Base | Debian-derived Kali rolling distribution | Arch Linux plus a separate security-tools repository |
| Package format | `.deb` via APT/dpkg | Arch packages via pacman |
| Release behavior | Rolling repository with integrated Kali packaging | Arch rolling plus the BlackArch package ecosystem |
| Repository trust | APT-signed repository metadata; Kali archive keyring and `Signed-By` | Pacman signature verification and Arch/BlackArch keyrings |
| Configuration paradigm | Debian filesystem conventions; `systemd` | Arch conventions; `systemd`; more deliberate assembly |
| Typical strength | More consistent ready-made pentesting environment, curated metapackages | High package breadth and granular Arch customization |
| Operational risk | Mixing Debian/Ubuntu repositories, stale keyrings, untested upgrades | Partial upgrades, AUR trust mistakes, keyring/repository issues |
| Recommended use | Controlled engagement VM, dedicated field machine | Controlled specialist VM, deliberately maintained Arch-based field machine |

**How to choose:** Select Kali if repeatable lab deployment, team onboarding and reliable tool packaging are the primary requirements. Select BlackArch if you already understand Arch package management, rolling-release breakage and its added repository trust surface. For either, prefer a dedicated security VM over running intrusive tools on your ordinary personal desktop.

**Verify identity (Inspect):**
```bash
cat /etc/os-release
uname -r
systemd-detect-virt
findmnt -no SOURCE,FSTYPE,OPTIONS /
```
- `os-release`: distribution and release identification.
- `uname -r`: running kernel, *not* proof of patch status.
- `systemd-detect-virt`: indicates common VM/container environments.
- `findmnt`: identifies the actual root filesystem and mount options.

## 73. Threat model a security-testing workstation, not just its target

Treat **six separate data classes** as potentially sensitive: authorization documents, tool configurations, target identifiers, session tokens/credentials, raw captures, and report-ready evidence. Consider an attacker who compromises the browser, a malicious package, a target-controlled file, a peripheral, or the test VM itself.

**Boundaries:**
1. **Host  testing VM:** VM compromise must not automatically imply host compromise.
2. **Operator identity  research identity:** browser profiles, logins and credentials must not mix accidentally.
3. **Engagement A  engagement B:** separate networks, workspaces, secrets and evidence.
4. **Untrusted artifact  analyst system:** captured scripts, documents, packet captures and binaries may be malicious.
5. **Lab  external network:** avoid bridged networking unless it is explicitly necessary.
6. **Temporary working data  durable evidence:** preserve chain of custody without exposing private data in Git.

**How to — engagement workspace:**
```bash
umask 077
mkdir -p "$HOME/assessments/ENG-001"/{scope,notes,evidence,tools,output}
chmod 700 "$HOME/assessments/ENG-001"
find "$HOME/assessments/ENG-001" -maxdepth 1 -type d -printf '%m %p\n'
```
`umask 077` makes newly created files private by default in this shell; the final command verifies directory permission modes. Do **not** save real client material into a public repository.

**Avoid:** reusing VPN configurations, browser cookies or SSH agents across unrelated clients; storing passwords in shell arguments/history; copying findings to a personal cloud folder without approval.

## 74. Acquire and validate official installation media

**Do not trust a search-result advertisement or a third-party ISO mirror.** Start from the project website, use the official download link, and compare the downloaded checksum with a value obtained from an authenticated official source. A checksum shown on the *same compromised page* does not by itself authenticate the publisher.

**How to (Inspect):**
```bash
sha256sum kali-installer.iso
sha256sum blackarch-installer.iso
file kali-installer.iso
ls -lh ./*.iso
```
Replace placeholder filenames with the actual downloads. Check the current upstream signatures/checksums and release notes. Where the vendor provides a detached cryptographic signature, validate it against a separately verified signing key. Do not claim checksum matching is equivalent to signature verification.

**Suggested build model:** host with maintained firmware + LUKS2; testing distribution in a VM; snapshots before major tool upgrades; one VM clone per engagement. Use full-disk encryption on physical installs; VM storage encryption inherits limits from its host.

References:
- Kali: https://www.kali.org/get-kali/
- Kali documentation: https://www.kali.org/docs/
- BlackArch downloads: https://blackarch.org/downloads.html

## 75. Kali APT trust chain and the 2026 repository layout

On current Kali installations (since Kali 2026.2), the documented repository lives in `/etc/apt/sources.list.d/kali.sources`. Older installations may use `/etc/apt/sources.list`. The `Signed-By` field narrows which keyring authenticates that repository's metadata. The official example uses the Kali archive keyring at `/usr/share/keyrings/kali-archive-keyring.gpg`. `http://http.kali.org/kali/` is an official mirror redirector; authenticity depends on verified signed APT metadata, not plain HTTP alone.

**Inspect:**
```bash
cat /etc/apt/sources.list.d/kali.sources 2>/dev/null
grep -RhsE '^(deb |URIs:|Suites:|Signed-By:)' \
  /etc/apt/sources.list /etc/apt/sources.list.d/ 2>/dev/null
apt-cache policy
dpkg -l kali-archive-keyring
```
Review every active source. An unexpected `trusted=yes`, third-party source, inappropriate release or globally trusted arbitrary key changes the supply-chain boundary.

**How to — safe update (Change):**
```bash
sudo apt update
apt list --upgradable
sudo apt full-upgrade
```
Review the proposed removals and kernel changes before approving an upgrade. Create a VM snapshot beforehand. `full-upgrade` may remove packages when needed to resolve dependencies.

**Do not:** add arbitrary Ubuntu/Debian sources to “fix” a Kali dependency; run `curl | bash` as root; blindly accept invalid signatures; disable APT signature checks.

Official references:
- https://www.kali.org/docs/general-use/kali-apt-sources/
- https://www.kali.org/docs/general-use/kali-branches/

## 76. Kali metapackages, selective tooling and provenance

Metapackages collect tool dependencies. Installing everything produces a large attack surface, increases upgrade time and complicates reproducibility; more tools ≠ better methodology.

**Inspect:**
```bash
apt-cache show kali-linux-default
apt-cache depends kali-tools-information-gathering
apt-cache policy nmap
dpkg -S "$(command -v nmap)"
dpkg-query -W -f='${Package}\t${Version}\n' | sort
```
`dpkg -S` asks which installed package owns an executable; locally compiled tools may not be owned by a package.

**How to — select tools (Change):**
```bash
sudo apt update
sudo apt install --no-install-recommends nmap tcpdump jq
```
Install only what a scoped engagement requires. Use `apt-mark showmanual` and the installed package list to audit intentional additions. Preserve exact versions in the engagement manifest.

**Be careful with** `kali-linux-everything`: it is a convenience for lab breadth, not a hardening target.

Reference: https://www.kali.org/docs/general-use/metapackages/

## 77. BlackArch repository trust and installer-script review

BlackArch is an **additional repository layered over Arch**. Its upstream install instructions offer `strap.sh`; running an internet-fetched script with root privileges is a high-trust action. The website publishes a SHA-1 example for its bootstrap script, but SHA-1 is legacy and a checksum on the same page is not independent publisher authentication. Do not copy a frozen checksum into long-lived documentation.

**How to — inspect before execution (Inspect):**
```bash
curl -fL --proto '=https' --tlsv1.2 -o strap.sh \
  https://blackarch.org/strap.sh
sha256sum strap.sh
file strap.sh
less strap.sh
grep -nE 'pacman|keyring|curl|wget|mirror|SigLevel|sudo|rm ' strap.sh
```
Read the entire script, verify upstream provenance and a current vendor-published digest/signature through a trustworthy channel, and understand which pacman keys and repository entries it changes. A TLS connection is not enough to make arbitrary root scripts safe.

**After controlled installation (Inspect):**
```bash
grep -nE '^\[blackarch\]|^Include|^SigLevel' /etc/pacman.conf
pacman -Sl blackarch | head
pacman -Q blackarch-keyring 2>/dev/null
pacman-key --list-keys | less
```
Do not globally weaken signature verification or overwrite unrelated packages to silence an integrity problem. Diagnose it.

Reference: https://blackarch.org/downloads.html

## 78. BlackArch/Arch updates: no unsupported partial upgrades

Arch's package ecosystem assumes coordinated rolling updates. `pacman -Sy <package>` refreshes indexes and installs a package without upgrading the rest of the system, creating an unsupported partial-upgrade state.

**Inspect:**
```bash
pacman -Qqe | sort
pacman -Qm
pacman -Qkk
pacman -Qii pacman
```
- `-Qqe`: explicitly installed packages.
- `-Qm`: foreign packages (often AUR or locally built); review these separately.
- `-Qkk`: checks available installed-file metadata; it is **not** a malware scan.
- `-Qii`: package details and local metadata.

**How to — coordinated upgrade (Change):**
```bash
sudo pacman -Syu
```
Read `pacman` output, Arch News and relevant manual interventions first. Keep a bootable rescue environment and known-good snapshot. Do not blindly use `--overwrite '*'`, `--nodeps`, `--nosignature` or destructive keyring resets when troubleshooting.

Official reference: https://wiki.archlinux.org/title/System_maintenance

## 79. BlackArch tool categories and minimal installation strategy

Avoid installing every BlackArch group on a day-to-day machine. Discover a category and its members first, then install only explicit packages needed for the engagement.

**Inspect:**
```bash
pacman -Sg | grep '^blackarch-'
pacman -Ss '^nmap$'
pacman -Si nmap
pacman -Ql nmap | head
```
The exact group/package names change over time; inspect current metadata rather than relying on old blog posts.

**How to — install a reviewed tool (Change):**
```bash
sudo pacman -Syu nmap
```
Record package name, version, repository origin, checksum (for independent artifacts), intended use, test scope and rollback.

**AUR caution:** AUR `PKGBUILD`s are user-contributed recipes, not automatically trusted because they live on an Arch-related domain. Read `PKGBUILD`, `*.install`, sources, patches and build instructions before executing. Build as an unprivileged user, not as root.

References:
- https://blackarch.org/tools.html
- https://wiki.archlinux.org/title/Arch_User_Repository

## 80. Dedicated testing VM: network placement and isolation

Virtualization is a risk-reduction boundary, **not a guaranteed containment mechanism**.

| Network mode | Use | Important exposure |
|---|---|---|
| NAT | Package updates and limited authorized external access | VM may reach other hosts via routing; still enforce scope |
| Host-only | Controlled lab between host and guest | Guest can reach host-side services |
| Internal/isolated | Dedicated target VMs and reproducible exercises | No automatic Internet connectivity |
| Bridged | Explicitly authorized layer-2 testing | Guest appears on the real LAN; scanning mistakes have real consequences |

**How to:** create a separate VM per client; disable shared clipboard and shared folders by default; do not pass through host SSH agents or personal browser profiles; give the VM only the necessary network interface; store a clean baseline snapshot; assign isolated lab subnets in RFC 5737/1918 ranges as appropriate.

**Inspect in guest:**
```bash
ip -brief addr
ip route show
ss -lntup
systemd-detect-virt
```
No open listening socket is automatically a vulnerability. Judge exposure by interface, firewall, privilege, version and business need.

## 81. Desktop firmware, disk encryption and lock-state limitations

Kali and BlackArch inherit the same fundamental physical-attacker risks as other Linux desktops. LUKS2 protects an **offline encrypted disk**; it does not protect data from malware running after unlock. Secure Boot, TPM-based measurements, verified boot artifacts, protected recovery keys, a locked screen and a reliable shutdown policy address different attack surfaces.

**Inspect:**
```bash
lsblk -o NAME,FSTYPE,TYPE,MOUNTPOINTS
sudo cryptsetup status cryptroot   # Replace with your actual mapper name
sudo cryptsetup luksDump /dev/DEVICE   # Inspect the correct LUKS device
bootctl status 2>/dev/null
mokutil --sb-state 2>/dev/null
```
The device path is intentionally a placeholder: never run cryptsetup against an assumed disk.

**How to:** capture a tested LUKS2 header backup to encrypted offline media; enroll recovery credentials intentionally; document Secure Boot trust and custom kernel/module signing if used; never confuse a TPM unlock convenience with guaranteed pre-boot integrity.

References:
- https://gitlab.com/cryptsetup/cryptsetup/-/wikis/home
- https://www.freedesktop.org/software/systemd/man/latest/systemd-cryptenroll.html

## 82. Audit capabilities, service privileges and local attack surface

Large tool bundles may include services, capabilities, SUID utilities and network listeners. Audit **what is actually installed and enabled**, not folklore about what the distro “normally” runs.

**Inspect:**
```bash
systemctl --type=service --state=running
systemctl list-unit-files --state=enabled
systemctl --user list-unit-files --state=enabled
sudo ss -lntup
sudo getcap -r /usr /opt 2>/dev/null
find /usr/local /opt -xdev -type f -perm /6000 -print 2>/dev/null
```
- `getcap` inventories extended binary privileges.
- `find ... -perm /6000` finds SUID/SGID mode bits in selected trees.
- Both are **review starting points**, not proof of exploitability.

**How to:** remove unnecessary services, verify their owning packages, document the reason for any security-relevant capability, and prefer explicit narrowly scoped permissions over making every assessment command run as root. Preserve packet-capture capabilities only where needed.

## 83. Firewall, network services and DNS visibility

Treat the tester laptop as a **potential target** too. A network tool may bind a listener to `0.0.0.0`, while mDNS, SSH or remote desktop services may be reachable on untrusted Wi-Fi.

**Inspect:**
```bash
sudo ss -lntup
sudo nft list ruleset
ip route get 1.1.1.1
resolvectl status 2>/dev/null
nmcli -f GENERAL,IP4,IP6 device show 2>/dev/null
```
Distinguish rules on the host and in the guest. `nft list ruleset` may show policy managed by UFW, firewalld or another controller; avoid having competing managers overwrite one another.

**How to:** default-deny unsolicited inbound traffic on untrusted networks, permit only necessary lab listeners on specified interfaces, and **test the effective result** from another permitted lab host. DNS-over-HTTPS or a VPN alone does not guarantee anonymity or prevent every metadata leak.

## 84. Anonymity versus operational confidentiality

Three different goals require different designs:
- **Host confidentiality:** LUKS2, secure login, hardware protection and protected backups.
- **Engagement confidentiality:** scope discipline, separation of client evidence, secure reporting and audited communication.
- **Online anonymity/pseudonymity:** identity separation, Tor Browser when appropriate, tracking controls and avoiding cross-profile logins.

Do not use Tor merely to disguise unauthorized testing. Many client networks explicitly disallow anonymous egress, and Tor circuits may be blocked or rate-limited. Obtain approval before introducing privacy-routing tools into an engagement.

**Short how-to:** keep a research browser separate from an authenticated client-work browser; use a clean browser profile per engagement; turn off personal sync; check extension permissions; avoid uploading real target artifacts to online “analyzers”; do not mistake private browsing for anonymity.

References:
- https://support.torproject.org/
- https://mullvad.net/en/browser

## 85. Safer handling of potentially malicious evidence

Captured documents, browser exports, Office files, binaries and archives can exploit the machine used to inspect them.

**Inspect file properties without executing them:**
```bash
file suspicious-sample.bin
sha256sum suspicious-sample.bin
stat suspicious-sample.bin
unzip -l suspicious-archive.zip
```
`unzip -l` lists archive entries without extracting them, but even parsers have vulnerabilities; inspect truly untrusted evidence in an isolated VM, ideally without network access. Never `source` or execute an unreviewed sample.

**How to:** copy data to a disposable isolated analysis VM; disable shared folders, clipboard and drag-and-drop; use non-root viewers; maintain a hash and acquisition log; check archive paths before extraction; treat metadata and filesystem timestamps as imperfect, context-dependent evidence.

## 86. Reproducible tool execution, versions and evidence

A professional assessment must remain comprehensible after the tool and distro have upgraded.

**Inspect / record:**
```bash
date -u +%FT%TZ
uname -a
cat /etc/os-release
command -v nmap
nmap --version
sha256sum /usr/bin/nmap
```
The executable hash identifies the installed bytes; it does not establish that those bytes are safe.

**How to — minimal engagement manifest:**
```text
Engagement ID:
Written scope / exclusions:
Window and timezone:
VM image / snapshot ID:
Distribution and kernel:
Tool executable and version:
Command and configuration:
Operator and approval:
Output location and SHA-256:
Observed limitations:
```
Prefer deterministic, non-destructive verification before intrusive tests. Preserve raw outputs separately from analyst interpretations. Use UTC timestamps when correlating evidence across machines.

## 87. Reconnaissance is methodology, not a command dump

For authorized testing, the sequence is:

1. Define exact target identifiers, IP ranges, exclusions, allowed methods and maintenance windows.
2. Establish expected connectivity using permitted network diagnostics.
3. Inventory reachable services and their exposure under the authorized rate/traffic constraints.
4. Identify technologies using multiple corroborating sources.
5. Map potential vulnerabilities to exact versions and configuration evidence.
6. Reproduce only the minimum safe proof needed for a finding.
7. Document uncertainty, compensating controls, impact and remediation.
8. Re-test after changes without changing the agreed scope.

**Safe baseline (authorized single lab host):**
```bash
ip route get 192.0.2.10
ping -c 2 192.0.2.10
nmap -sT -Pn -p 22,80,443 --reason 192.0.2.10
```
`192.0.2.10` is a documentation-only example; replace it with an explicitly authorized endpoint. `-sT` uses TCP connect, `-Pn` omits the discovery stage, `-p` limits ports, and `--reason` explains port-state judgments. A SYN timeout, filtered result or missing response does **not** prove a service is absent.

**Do not:** use Internet-wide scans, broad brute force, spoofing or disruptive techniques simply because Kali/BlackArch ships a tool for them.

## 88. Fuzzing and exploit-development environments without collateral damage

Software testing can crash the target, fill disks, corrupt state or leak captured data. Use deliberately constructed lab targets or approved non-production systems.

**How to:**
1. Write a test objective, crash criteria, stop conditions and expected output format.
2. Clone the test VM and save a known-good snapshot.
3. Remove unrelated secrets, credentials and production data.
4. Enforce CPU, memory, file size and runtime limits.
5. Enable debugging/symbols for your own target build; log exact versions.
6. Reproduce crashes under controlled conditions and distinguish a crash from confirmed exploitability.
7. Restore from the snapshot before a new test iteration.

**Inspect resource limits:**
```bash
ulimit -a
df -h
free -h
journalctl -k -b --no-pager | tail -80
```
Use the environment's official debugger/compiler/ASan documentation; do not equate a failed automated exploit with proof that the target is secure.

## 89. Troubleshooting without turning off security controls

| Symptom | Investigate first | Unsafe shortcut to avoid |
|---|---|---|
| Kali `NO_PUBKEY` or invalid APT signature | Official archive keyring, configured source, clock, repository identity | `trusted=yes` or disabling verification |
| Kali dependency conflicts | Mixed repositories, held packages, branch mismatch, upgrade proposal | Random `.deb` files or force-installing dependencies |
| BlackArch keyring errors | Clock, mirror, official keyring, repo configuration, trust anchors | Disabling `SigLevel` |
| Arch package won't launch | Partial upgrade, library ABI changes, foreign/AUR packages | Unverified symlink hacks or blind library overwrites |
| Tool cannot open raw socket | Privileges/capabilities, policy, required operation | Running the entire desktop as root |
| VM network unreachable | VM adapter mode, route, firewall, target state, scope | Switching to bridged mode without approval |
| Captures show unexpected traffic | Interface, offloading, capture filter, VPN, DNS path | Concluding attribution from one packet |

**Diagnostic commands:**
```bash
# Kali
apt-cache policy
sudo apt update
journalctl -b -p warning --no-pager

# BlackArch
pacman -Qkk
pacman -Qm
journalctl -b -p warning --no-pager
```
Resolve root causes and test a reversible fix; record changes. Security controls are not obstacles to be globally disabled for convenience.

## 90. Three operational profiles

### A. Kali engagement VM
- Minimal metapackages; signed official repositories.
- NAT or isolated interface, with bridged access only when scoped.
- No personal browser session, SSH agent forwarding or shared clipboard.
- Time-bounded working data, private per-client workspace and encrypted evidence storage.
- Clean snapshot + tested rollback; exact versions recorded.

### B. BlackArch research VM
- Lean Arch base with deliberate BlackArch repository trust.
- Avoid unsupported partial upgrades and routine use of unreviewed AUR recipes.
- Select packages individually rather than by giant categories.
- Read package build scripts and maintain a minimal package manifest.
- Keep risky binaries and untrusted samples in additional disposable test VMs.

### C. Dedicated physical field laptop
- Verified boot chain appropriate to hardware; LUKS2 with recovery strategy.
- Firmware password and external boot controls as appropriate.
- Separate non-admin user and carefully limited elevation.
- Strict unsolicited-inbound firewall policy on external networks.
- Offline backup, recovery media, incident plan and clear data-retention policy.

## 91. Advanced operator checklists

### Pre-engagement
- [ ] Signed scope, explicit authorization, exclusions and safe-test conditions recorded.
- [ ] Host, VM and firmware are updated with known-good rollback.
- [ ] Kali sources or Arch/BlackArch repositories and signing keys are validated.
- [ ] Only the required tools and network interfaces are enabled.
- [ ] Browser profiles, client credentials and evidence paths are isolated.
- [ ] VPN routing/DNS behavior and source addresses are checked if contractually required.
- [ ] Log collection, UTC timestamps and output retention rules are defined.

### During engagement
- [ ] Every target and method remains within scope.
- [ ] Intrusive or disruptive checks follow agreed approval gates.
- [ ] Tool version, exact command and output hash are recorded.
- [ ] Findings are validated independently; scanner output alone is not evidence.
- [ ] Unexpected exposure, credential discovery or instability triggers the agreed escalation procedure.

### Close-out
- [ ] Temporary listeners, test accounts and artifacts are removed where authorized and documented.
- [ ] Sensitive captures are encrypted, minimized and retained only as agreed.
- [ ] Evidence integrity and report claims are checked.
- [ ] Disposable VMs are destroyed or securely archived per data-retention terms.
- [ ] Remediation verification and unresolved risks are recorded.

## 92. Authoritative sources and update policy

**Kali Linux**
- [Official downloads](https://www.kali.org/get-kali/)
- [Kali documentation](https://www.kali.org/docs/)
- [APT repositories and signing layout](https://www.kali.org/docs/general-use/kali-apt-sources/)
- [Kali branches](https://www.kali.org/docs/general-use/kali-branches/)
- [Kali metapackages](https://www.kali.org/docs/general-use/metapackages/)
- [Kali tools catalogue](https://www.kali.org/tools/)

**BlackArch / Arch**
- [BlackArch downloads and installation guidance](https://blackarch.org/downloads.html)
- [BlackArch tools](https://blackarch.org/tools.html)
- [BlackArch FAQ](https://blackarch.org/faq.html)
- [ArchWiki system maintenance](https://wiki.archlinux.org/title/System_maintenance)
- [ArchWiki pacman](https://wiki.archlinux.org/title/Pacman)
- [ArchWiki AUR](https://wiki.archlinux.org/title/Arch_User_Repository)
- [Arch security](https://security.archlinux.org/)

**Operational security**
- [Nmap reference guide](https://nmap.org/book/man.html)
- [Linux kernel security](https://docs.kernel.org/security/index.html)
- [cryptsetup](https://gitlab.com/cryptsetup/cryptsetup/-/wikis/home)
- [Tor Project support](https://support.torproject.org/)

**Maintenance rule:** Re-check installer hashes, key fingerprints, package names, signing keys, repository layout, distro releases, and command syntax immediately before operational use. A command that was correct on one release or virtualized environment may be harmful or nonfunctional on another.

**Author**  
Developed by Gresa Hisa (@gresium) — AI & Cybersecurity Engineer | AI & Machine Learning Specialist  
GitHub: https://github.com/gresium
