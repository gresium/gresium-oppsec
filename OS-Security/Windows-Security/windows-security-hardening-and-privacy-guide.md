# Windows Security, Privacy & Domain Hardening — Comprehensive Field Guide

**Scope:** Windows 11 desktops, laptops, personal security engineering and authorized assessment workstations. Domain/enterprise references remain contextual; production server administration belongs in a separate guide.  
**Updated:** 4 November 2026  
**Audience:** defenders, administrators, security engineers, and authorized penetration testers.  
**Author:** Gresa Hisa (@gresium) — AI & Cybersecurity Engineer | AI & Machine Learning Specialist  
**GitHub:** https://github.com/gresium

> **Operational rule:** Establish an evidence-backed baseline before changing settings. Features vary by Windows edition, build, device hardware, licensing, and management policy. Domain policies can override local preferences. Test high-impact changes on a pilot group and have a documented rollback and recovery procedure.

## Contents

1. Security model and threat assessment
2. Windows edition, patching, firmware, and boot chain
3. Local accounts, cloud accounts, and signing in without email
4. Passwords, Windows Hello PINs, passkeys, and MFA
5. Privilege management, user rights, UAC, and NTFS permissions
6. BitLocker, Device Encryption, key management, and data protection
7. Microsoft Defender, ransomware controls, and application security
8. Windows Defender Firewall, network profiles, and remote access
9. Browser security, tracking prevention, and safer browsers
10. Anonymity, VPNs, Tor, DNS, and identity separation
11. Privacy controls, telemetry, app permissions, and data minimization
12. Windows networking and service exposure
13. Active Directory, Group Policy, and Microsoft Entra hardening
14. Secure administration, PowerShell, and execution controls
15. Logs, auditing, incident response, and backup strategy
16. Configuration baselines: personal, advanced, and enterprise
17. Read-only PowerShell audit commands
18. Common security misconceptions and failure modes
19. Official references and further reading

---

## 1. Security model and threat assessment

A secure Windows configuration is not a single toggle. It is a **defense-in-depth architecture** containing identity protection, OS integrity, least privilege, encrypted data at rest, controlled network access, application trust, detection, and recoverability. A privacy-focused setup adds data minimization, reduced cross-site tracking, and identity separation. Anonymity is a different goal: limiting the ability of other parties to associate activity with a real-world identity.

### 1.1 Define the threat before picking settings

| Threat | Relevant controls | What they do not solve |
|---|---|---|
| Stolen laptop | BitLocker/Device Encryption, strong sign-in, secure boot, fast lock | Malware while already unlocked, compromised cloud account |
| Password phishing | Passkeys/FIDO2, phishing-resistant MFA, unique passwords | Malicious browser extensions, social engineering of recovery flow |
| Commodity malware | Updates, Defender, SmartScreen, restricted user, application controls | All zero-days, malicious authorized applications |
| Ransomware | Least privilege, Defender, Controlled Folder Access, versioned offline backups | Guarantee of prevention; cloud sync may replicate corruption |
| Rogue device on LAN | Firewall, Wi-Fi protections, segmentation, disabled sharing | Compromised trusted endpoints |
| Domain compromise | Tiered privileged access, LAPS, strong MFA, Kerberos, auditing | Poor application permissions or delegated access mistakes |
| Web tracking | Tracker blocking, compartmentalized profiles, privacy settings | Sites where you directly identify yourself |
| Network observability | TLS, trusted DNS, VPN or Tor where appropriate | Visibility to destination sites or malware running locally |

**Prioritization:** keep Windows updated; protect accounts with MFA/passkeys; enable and verify full-disk encryption; use a standard account for daily work; leave built-in defenses enabled; maintain tested backups. Then tune advanced policy.

### 1.2 Secure does not mean anonymous

- **Security:** reduces unauthorized access, tampering, malware, and data loss.
- **Privacy:** reduces disclosure and collection of personal information.
- **Anonymity:** reduces linkability between actions and identity.
- **Confidentiality:** data is readable only by authorized parties.
- **Integrity:** data has not been silently modified.
- **Availability:** services and data can be recovered when needed.

A VPN does not grant anonymity by default. Incognito mode does not hide traffic from a workplace network or ISP. BitLocker does not encrypt a document after you upload it to a cloud service.

---

## 2. Windows edition, patching, firmware, and boot chain

### 2.1 Identify the build and support lifecycle

1. Open **Settings → System → About** to inspect Windows edition, version, OS build, CPU and RAM.
2. Use **Settings → Windows Update** to install supported security and quality updates; include trusted device firmware and driver updates.
3. Check feature availability on the exact build rather than assuming all Windows 11 systems are identical.
4. Maintain an inventory of third-party applications, browser extensions, drivers, VPN clients, and virtualization products; they are part of the attack surface.
5. Remove software and services that no longer have a legitimate owner or update path.

**Lifecycle:** standard Windows 10 support ended on 14 October 2025. Systems still running it need a supported Extended Security Updates arrangement or a migration plan. Windows 11 security baselines are version-specific, including 26H2; use the matching Microsoft Security Compliance Toolkit baseline.

### 2.2 Hardware-backed trust

- **UEFI Secure Boot:** reduces the risk of unauthorized pre-OS boot components. Verify it is enabled in System Information (`msinfo32`).
- **TPM 2.0:** safeguards keys and enables hardware-bound features such as Windows Hello and TPM-backed BitLocker protection; TPM does not replace good key recovery practices.
- **Virtualization-Based Security (VBS):** isolates sensitive processes and integrity enforcement from the normal Windows kernel.
- **Memory Integrity / HVCI:** uses virtualization-based isolation for kernel-mode code integrity. Find it under **Windows Security → Device security → Core isolation → Memory integrity**. Check driver compatibility before enabling it on legacy hardware.
- **Credential Guard:** helps protect designated domain credentials, including Kerberos and NTLM-related secrets, by using VBS. Applicability and default-on behavior depend on build, edition, and hardware.
- **LSA protection:** reduces the ability of untrusted code to load into or tamper with the Local Security Authority process. Do not confuse LSA protection with Credential Guard; they are complementary.
- **Firmware and boot security:** set firmware administrator controls where appropriate, restrict unauthorized USB boot, use signed firmware updates, and protect device physical access. A firmware password is not a substitute for disk encryption.

**Audit:** `msinfo32`, Windows Security → Device security, and `Get-CimInstance Win32_DeviceGuard` (where supported) provide useful evidence. Do not disable VBS or Secure Boot to make a testing tool run on a production machine.

---

## 3. Local accounts, cloud accounts, and signing in without email

### 3.1 Three identity models

| Account | Where identity lives | Main advantage | Trade-off |
|---|---|---|---|
| Local Windows account | On one machine | Can sign in without a Microsoft email address or internet connection | No automatic cloud identity recovery or sync; must handle recovery locally |
| Microsoft personal account | Microsoft's consumer identity platform | Sync, account-based recovery, integrated Microsoft services | Additional cloud linkage and account attack surface |
| Work/school account | Microsoft Entra ID and/or on-premises Active Directory | Centralized policies, access management, device compliance | Organization may administer, audit, or restrict device settings |

### 3.2 Use a local account without an email address

For an existing **personal, non-managed** Windows installation:

1. Open **Settings → Accounts → Your info**.
2. If available, select **Sign in with a local account instead**.
3. Follow the prompts to set a local username, a strong password and recovery information.
4. Sign out and back in; verify access to files, installed applications and encrypted-drive recovery options.
5. Review OneDrive, Microsoft Store, Microsoft 365 and other apps independently; a local Windows account does not automatically sign out of individual cloud applications.

For another local user: **Settings → Accounts → Other users → Add account**, then select the options for adding a user without a Microsoft account if they are available on your build. Windows setup (OOBE) account choices vary by edition/version and may require online activation or account-based onboarding. Do not depend on undocumented setup bypass tricks; they can break across updates and should not be used to circumvent an organization's device enrollment.

**Important:** Windows **Device Encryption** is not necessarily enabled automatically when a local account is used. Explicitly verify encryption and store the recovery key before switching identities or resetting the machine.

### 3.3 Operational account separation

- Maintain one **standard user** for daily browsing and office work.
- Maintain a distinct **administrator** identity for authorized elevation.
- On enterprise devices, use separate standard and privileged accounts, managed privileged access workflows, and emergency access accounts with strong logging and controls.
- Avoid shared accounts; they destroy attribution and complicate revocation.
- A pseudonymous username is not a substitute for permissions, encryption, or account recovery.

---

## 4. Passwords, Windows Hello PINs, passkeys, and MFA

### 4.1 Password principles

Use unique, high-entropy passwords or passphrases for each account. A password manager can generate, store, and autofill distinct credentials. Avoid predictable patterns, password reuse, keyboard sequences, and sharing passwords through chat or unencrypted documents.

**Password manager protection:** use a strong master passphrase, protect its recovery method, enable MFA on the vault where supported, keep trusted devices updated, and maintain a tested emergency recovery plan. A cloud vault improves synchronization but becomes a high-value account; a local vault requires more backup discipline.

### 4.2 Windows Hello PIN is not a conventional cloud password

A Windows Hello PIN is typically **device-bound**, used to unlock a locally protected credential, and is not simply a shorter replacement for the same reusable account password. Where hardware-backed, it benefits from TPM-based protections. However, short, guessable PINs and unattended unlocked sessions still create risk.

Path: **Settings → Accounts → Sign-in options**.

Recommendations:
- Prefer Windows Hello face/fingerprint or a sufficiently strong PIN on supported hardware.
- Configure a password or other supported recovery method and verify it.
- Enable automatic screen locking; use **Win + L** whenever leaving the workstation.
- Do not share PINs, store them on the device, or assume biometrics make account recovery unnecessary.

### 4.3 Passkeys, MFA, and security keys

- **Passkeys** use public-key cryptography and are generally phishing-resistant when implemented with proper origin binding.
- **FIDO2 security keys** are especially useful for privileged and high-risk accounts; keep a spare key enrolled and stored securely.
- **Authenticator app TOTP** is stronger than password-only but less phishing-resistant than FIDO2.
- **SMS codes** improve on password-only in many cases but are vulnerable to SIM-swap and telecom account abuse.
- **Recovery codes** need offline or securely encrypted storage. Test account recovery before an emergency.

**Do not confuse:** choosing a passkey for a web account with enabling Windows Hello as the Windows sign-in method; they can interact, but protect different sign-in flows.

### 4.4 Lockout and brute-force policy

For workstations and domains, use organization-approved account lockout thresholds and MFA protections. Extremely aggressive lockouts can cause account-denial-of-service. Prefer rate limiting and risk-based controls where supported. Monitor unusual sign-in geography, device enrollment, password reset, and MFA recovery activity.

---

## 5. Privilege management, user rights, UAC, and NTFS permissions

### 5.1 Principle of least privilege

A user should only have permissions needed for their actual tasks, for the required period. Normal browsing and documents should not run with local administrator rights. Privileges can be temporary, scoped to a resource, logged, and removed after the task.

- **Local Administrators** can change system-wide settings; membership should be minimal.
- **SYSTEM** has extensive local privileges; do not run ordinary applications as SYSTEM.
- **Service accounts** should be non-interactive and scoped to the particular service.
- **Domain Admins / Enterprise Admins** are high-impact identities and should not be used for email or routine workstation management.
- **UAC (User Account Control)** adds an elevation boundary and consent/credential prompt, but is not a complete security boundary against all threats.

### 5.2 Understand permissions and rights

**NTFS ACLs** determine access to files and folders (read, write, modify, execute, delete, owner and permission changes). **Share permissions** apply to SMB network shares; both share and NTFS permissions must be considered when access is remote. **User rights assignments** control capabilities such as logon locally, logon as a service, backup files, debugging programs and remote interactive logon.

Best practice:
- Grant access to groups, not individual users, where maintainable.
- Avoid `Everyone: Full Control` on sensitive directories or file shares.
- Review inherited permissions and privileged owner rights.
- Use dedicated data directories instead of granting broad writes to `C:\Windows` or application installation folders.
- Audit folders that hold credentials, scripts executed by scheduled tasks, service configuration and backups.
- Do not change Windows system ACLs without a documented change plan; blanket `icacls` modifications can break Windows security and servicing.

### 5.3 Where to inspect

- **Computer Management → Local Users and Groups** (`lusrmgr.msc`, unavailable in some Home configurations).
- **Settings → Accounts → Other users**.
- **Local Security Policy** (`secpol.msc`, edition-dependent) → Local Policies → User Rights Assignment.
- **File/folder → Properties → Security → Advanced** for NTFS permissions and inheritance.
- **Group Policy Management** (`gpmc.msc`) for domain-enforced user rights and group membership.

### 5.4 Privilege hygiene

Review administrator membership quarterly and after staff departures; disable obsolete accounts. Restrict remote admin paths. Never reuse the same local admin password across a fleet. Use Windows LAPS for managed local admin passwords and ensure recovery-secret read access is tightly restricted.

---

## 6. BitLocker, Device Encryption, key management, and data protection

### 6.1 What is encrypted

**Full-volume encryption** protects data stored on a drive when the system is turned off or the protected volume is locked. It is especially valuable against offline access to a stolen laptop or removed SSD. It does not protect against a malicious process reading files after an authorized user has unlocked them, and it does not replace backups.

- **Device Encryption:** streamlined Windows encryption available on qualifying devices, including certain Home edition configurations.
- **BitLocker Drive Encryption:** richer management, policy and protector options on supported Pro/Enterprise/Education editions.
- **BitLocker To Go:** removable-drive encryption on supported editions.
- **EFS:** per-file Windows encryption; not a substitute for full-disk encryption and requires distinct certificate backup discipline.
- **Application encryption:** protects particular vaults/documents and may protect data after it leaves the local disk, depending on the application and key management.

### 6.2 Turn on and verify encryption

**Device Encryption:** Settings → Privacy & security → Device encryption (only if available).  
**BitLocker management:** search for **Manage BitLocker** or use Control Panel → System and Security → BitLocker Drive Encryption (edition-dependent).

Before enabling:
1. Back up critical files to a separate destination.
2. Check firmware, TPM and Secure Boot health.
3. Record which volumes need encryption: OS, internal data drives, and removable drives.
4. Choose recovery-key custody, including an offline or secure administrative escrow mechanism.
5. Confirm that the recovery key can actually be found and used.
6. Enable protection, allow completion, and verify **Protection On** rather than assuming the presence of encryption implies active protectors.

Read-only inspection:

```powershell
Get-BitLockerVolume | Select-Object MountPoint, VolumeStatus, ProtectionStatus, EncryptionPercentage
```

Or in an elevated command prompt:

```text
manage-bde -status
```

### 6.3 TPM-only vs TPM + startup PIN

- **TPM-only:** convenient for fleet deployment; boot integrity is measured and volume keys are protected by TPM policy.
- **TPM + pre-boot PIN:** adds a factor before volume unlock and can improve resistance to some physical-access scenarios; it also increases operational complexity and the risk of lockouts.
- **Recovery password:** a sensitive emergency unlock secret; control its storage and access. **Do not publish recovery keys** in scripts, tickets visible to unauthorized staff, screenshots or GitHub.

A Windows Hello PIN is **not** the same as a BitLocker startup PIN. The former unlocks Windows sign-in credentials; the latter is entered before the OS volume is unlocked.

### 6.4 Recovery key custody

BitLocker may escrow recovery keys to a Microsoft personal account, Microsoft Entra ID, Active Directory, or another approved enterprise recovery system depending on configuration. Verify actual escrow, not just intended policy. For individually managed devices, keep an additional offline copy in a physically secure place. Avoid relying on the encrypted machine as the only location of its own recovery key.

Inventory should include device identity, encryption state, protector type, key escrow confirmation, custodian/access policy, rotation after exposure, and recovery test evidence. Do not collect raw recovery keys in ordinary security reports.

### 6.5 Encryption design caveats

- Hibernation, sleep, boot flow and DMA protections affect physical-attack assumptions; define a realistic lost-device response.
- Software-based encryption and hardware self-encrypting drives have different trust and firmware dependencies; follow your supported Windows policy.
- Encrypt backups and USB drives separately where warranted.
- A password-protected ZIP is not automatically equivalent to modern authenticated encryption; verify the actual encryption method and key exchange.
- Cloud synchronization or sharing can bypass local disk protections from a confidentiality perspective.

Official guide: https://learn.microsoft.com/en-us/windows/security/operating-system-security/data-protection/bitlocker/planning-guide

---

## 7. Microsoft Defender, ransomware controls, and application security

### 7.1 Core Windows Security areas

Open **Windows Security** from Start or **Settings → Privacy & security → Windows Security**. Review:

- **Virus & threat protection:** antivirus, protection updates, scans, tamper protection, exclusions.
- **Account protection:** Windows Hello and sign-in configuration.
- **Firewall & network protection:** active profiles and allowed apps.
- **App & browser control:** SmartScreen, reputation checks, and Smart App Control where supported.
- **Device security:** Secure Boot, hardware security, memory integrity, supported VBS features.
- **Device performance & health:** health notices; do not confuse this panel with an independent security audit.

### 7.2 Defender configuration principles

Keep real-time protection, threat intelligence updates, cloud-delivered protection and tamper protection enabled where appropriate. Review security alerts rather than mass-clearing detections. Use exclusions **only** for documented compatibility requirements: excessive exclusions create malware hiding places.

**Controlled Folder Access** can help block unauthorized processes from modifying selected protected folders. It may interfere with legitimate apps; start with an audit/validation process where supported and allow only trusted applications when necessary. Do not treat it as a substitute for versioned, isolated backups.

**SmartScreen and reputation-based protection** can help warn against malicious downloads and phishing. **Smart App Control** is a Windows 11 application trust feature but may not be available or switchable on every installation; managed enterprise deployments generally use **App Control for Business** for explicit policies.

### 7.3 Application allowlisting and isolation

For enterprises, consider **App Control for Business / WDAC** and, where applicable, **AppLocker** with tested policy design. Policies must cover executable files, scripts, installers, DLLs where configured, and signer trust. Start in audit mode where supported; poorly tested allowlists can block business-critical software or prevent recovery tools from running.

For high-risk workflows, use separate VMs or sandboxed environments, patched browsers, and minimal extensions. Windows Sandbox availability depends on edition and features. A sandbox reduces the blast radius but is not an invulnerable environment.

### 7.4 Driver and kernel protection

Enable memory integrity if supported and stable, keep the Microsoft vulnerable driver blocklist enabled where applicable, and obtain drivers from Windows Update or known vendors. Unsigned drivers and “optimizer” utilities that disable security features should be treated with skepticism.

---

## 8. Windows Defender Firewall, network profiles, and remote access

### 8.1 Inbound and outbound traffic

A **stateful firewall** tracks allowed connections and their responses. A strong workstation default is to block unsolicited inbound connections, then allow the few explicitly needed services. Windows often allows outbound traffic by default; changing outbound to default-deny requires extensive application inventory and staged testing.

Review **Windows Security → Firewall & network protection** for **Domain**, **Private**, and **Public** profiles:

| Profile | Typical use | Recommended posture |
|---|---|---|
| Public | Café, hotel, unfamiliar LAN | Block unsolicited inbound; no unnecessary discovery or file sharing |
| Private | Known home LAN | Allow only necessary local discovery/sharing; never assume every LAN device is trustworthy |
| Domain | Managed organizational network | Enforce centrally approved inbound/outbound rules and monitor deviations |

Do not disable the firewall as a “quick fix” for blocked applications; identify the exact executable, protocol, direction, port and trusted network scope.

### 8.2 Understand firewall rule quality

A rule consists of: direction, action, program/service identity, protocol, local/remote address, port, profile and sometimes user/service constraints. A rule allowing inbound TCP 3389 from **anywhere** is riskier than a rule limiting approved RDP access to a managed subnet or a remote access gateway.

Review with:

```powershell
Get-NetFirewallProfile | Select-Object Name, Enabled, DefaultInboundAction, DefaultOutboundAction
Get-NetFirewallRule -Enabled True | Select-Object DisplayName, Direction, Action, Profile
```

These commands **inspect** configuration; they do not modify it. For a particular rule, inspect its related address, application and port filters with `Get-NetFirewallAddressFilter`, `Get-NetFirewallApplicationFilter`, and `Get-NetFirewallPortFilter`.

### 8.3 Remote Desktop and remote administration

- Disable RDP when not needed.
- If required, prefer an approved VPN or zero-trust access gateway, strong MFA upstream, restricted source networks, Network Level Authentication and logging.
- Do not expose RDP/SMB/WinRM directly to the public internet without an explicitly designed and reviewed access architecture.
- Limit WinRM listeners and management permissions; encrypt/authenticate connections appropriately and audit administrative activity.
- Disable unused **Remote Assistance**, remote registry services, legacy sharing and discovery protocols where not required.
- Use distinct admin accounts and protected admin workstations for sensitive systems.

### 8.4 Home router and Wi-Fi

Use WPA3-Personal where supported, or WPA2-AES on older compatible equipment; avoid obsolete WEP/WPA and weak Wi-Fi passphrases. Update router firmware, disable unneeded UPnP and remote management, change default admin credentials, and isolate guest/IoT devices where possible. Your Windows firewall remains important even on a trusted home network.

---

## 9. Browser security, tracking prevention, and safer browsers

### 9.1 Pick based on a threat model

| Browser | Good fit | Security/privacy notes |
|---|---|---|
| Microsoft Edge | Windows integration and enterprise policy | Keep SmartScreen and updates enabled; review account sync, tracking prevention and extensions |
| Firefox | General-purpose browser with configurable privacy | Total Cookie Protection and Enhanced Tracking Protection; Strict may break some sites |
| Brave | Chromium compatibility with strong default blocking | Review Shields, sync, built-in optional services and extensions |
| Mullvad Browser | Low-fingerprint browsing without Tor routing | Avoid customization; **not** an anonymity network by itself |
| Tor Browser | Higher-anonymity web browsing | Routes browser traffic via Tor; different sites and sign-ins can still identify you |

No browser guarantees safety from all web exploits, phishing, malicious extensions or data the user willingly provides. Prefer an actively maintained browser with rapid security patching over an obscure “anonymous” browser making unverifiable promises.

### 9.2 Baseline browser configuration

1. Enable automatic browser and extension updates.
2. Set phishing/malware protection and HTTPS-only/HTTPS-first where supported.
3. Block third-party tracking cookies or use partitioning features; verify the browser's actual model.
4. Disable unnecessary camera, microphone, location, notification and clipboard permissions.
5. Remove redundant or untrusted extensions. Extensions can often read or modify the pages you visit.
6. Configure downloads to ask before execution; inspect file type, digital signature, reputation and source.
7. Use separate browser profiles for work, personal and research activities; for stronger separation use different Windows accounts, containers or VMs as appropriate.
8. Review password saving and sync: choose a dedicated manager or managed browser vault according to your threat model.
9. Clear site permissions and stored data periodically, with awareness of recovery/access consequences.
10. Keep browser security protections enabled; do not globally weaken them to accommodate one site.

### 9.3 Firefox guidance

**Settings → Privacy & Security → Enhanced Tracking Protection**. Standard enables protections including Total Cookie Protection; Strict adds stronger blocking but may break certain page features. Firefox's permission settings allow you to review location, camera, microphone, autoplay and notifications. Use per-site exceptions sparingly. See Mozilla's documentation before modifying undocumented `about:config` values.

### 9.4 Fingerprinting caveat

Sites can combine browser version, fonts, screen characteristics, language, rendering behavior and other signals into a fingerprint. Installing many unusual privacy extensions or randomly changing user-agent strings can **increase uniqueness**. Browsers designed for anti-fingerprinting often rely on large groups presenting similar fingerprints; avoid unnecessary modifications to Tor Browser or Mullvad Browser.

---

## 10. Anonymity, VPNs, Tor, DNS, and identity separation

### 10.1 Anonymous browsing is a workflow, not a browser label

A site can link you to a real identity if you sign into an existing account, reveal identifying information in a form, upload metadata-rich documents, reuse usernames, or interact in ways strongly tied to a known identity. Tor Browser cannot prevent voluntary identity disclosure or a compromised endpoint.

**Practical separation model:** separate personal browsing, work/admin browsing, and privacy-sensitive research; minimize account reuse; protect documents' metadata; avoid sharing unique identifiers across personas; and do not install random browser plugins claiming anonymity benefits.

### 10.2 What a VPN does—and does not do

A VPN typically encrypts traffic between your device and a VPN endpoint, changing which party can observe parts of the connection and often which public IP a destination sees. The VPN operator can become a trusted intermediary. A VPN does **not** stop browser fingerprinting, cookies, sign-ins, device compromise or site-side tracking.

Assess a VPN provider by technical transparency, independent audits, clear jurisdiction and logging policies, secure protocols, leak protection, client update history, and whether it actually addresses your threat model. Be skeptical of “100% anonymous” marketing.

### 10.3 Tor Browser

Tor Browser is designed to reduce tracking and linkability by routing its configured browser traffic through the Tor network and providing anti-fingerprinting protections. It does not automatically route every Windows application through Tor. Use Tor Browser downloaded from the official Tor Project. Avoid logging into identifying accounts if the goal is anonymity from the site. Read the Tor Project's safety guidance before changing defaults.

### 10.4 DNS and encrypted DNS

**DNS** translates names to IP addresses. Standard DNS queries may be visible to a local network or DNS operator. **DNS over HTTPS (DoH)** or **DNS over TLS (DoT)** can encrypt the DNS transport to a resolver, but do not hide every destination from all observers or make you anonymous.

- Select a resolver with a clear security/privacy policy.
- In managed environments, coordinate DoH with split DNS, threat filtering and domain services; overriding organizational DNS can break internal service discovery.
- DNS filtering can help block known malicious domains but is not a replacement for endpoint protection.
- Consider encrypted client-to-service protocols and the wider metadata visible beyond DNS.

### 10.5 Web account registration without revealing your primary email

Some legitimate services offer username-only accounts, federated identities, passkeys, or optional email registration. Many others require a verified email or phone for account integrity, recovery and abuse prevention; there is **no universal setting** that removes these requirements.

Privacy-preserving options include:
- Use an **email alias** or relay address when the service permits it, keeping the underlying inbox private.
- Use a dedicated email address for a particular purpose or compartment.
- Prefer sign-in with passkeys when supported, instead of reusable passwords.
- Avoid social login when it would unnecessarily link identities.
- Review whether a phone number is mandatory or optional and whether account recovery works without it.
- Use pseudonymous profile information where lawful and consistent with the site's terms; do not falsify identity where verification is legally required.

An alias still belongs to an underlying account; it is a data-minimization tool, not a guarantee of anonymity. Do not depend on disposable inboxes for important long-term accounts: losing the inbox may mean permanent account loss.

---

## 11. Privacy controls, telemetry, app permissions, and data minimization

### 11.1 Review Windows Settings

At **Settings → Privacy & security**, review:

- **General:** advertising ID and suggested content where available.
- **Diagnostics & feedback:** required vs optional diagnostic data; feedback and diagnostic data options vary by edition and management.
- **Activity/history and search permissions:** review search/indexing scopes and account-linked features on your build.
- **Location:** turn off for applications that do not need it; use per-app permission controls where available.
- **Camera, microphone, contacts, calendar, notifications:** permit on a need-to-use basis.
- **App permissions:** review background activity and startup apps.
- **Speech, typing and personalization features:** examine what is processed locally versus online.
- **Clipboard and sync:** consider whether clipboard history and cross-device sync are appropriate for sensitive content.

Also inspect **Settings → Apps → Startup**, **Accounts → Windows backup**, browser sync, OneDrive sync, and Microsoft account privacy dashboard if applicable.

### 11.2 Avoid blanket “debloat” scripts

Many aggressive privacy scripts disable Windows Update, security services, scheduled maintenance, Defender, SmartScreen or important event logging. They can reduce protection and break future feature updates. Prefer reversible configuration changes, audited policy, and vendor-supported controls rather than undocumented registry tweaks.

### 11.3 Protect document metadata

Office files, PDFs, photos and archives can contain author names, paths, timestamps, camera GPS, software versions, revision history, or embedded comments. Review **File → Info → Check for Issues / Inspect Document** where supported, PDF metadata tools, and image EXIF before public sharing. Removing visible text may not remove metadata, thumbnails, embedded attachments or historical revisions. For public release, verify exported/redacted files carefully.

---

## 12. Windows networking and service exposure

### 12.1 Attack-surface inventory

Inventory listening TCP/UDP ports, running services, user-installed remote access tools, RDP, SMB shares, printers, Bluetooth, wireless profiles, network adapters and virtual network bridges. A service listening on `127.0.0.1` has a different exposure profile from one listening on all interfaces; firewall rules and network path still matter.

Useful read-only commands:

```powershell
Get-NetTCPConnection -State Listen | Sort-Object LocalPort
Get-NetUDPEndpoint | Sort-Object LocalPort
Get-SmbShare
Get-NetAdapter
Get-DnsClientServerAddress
Get-NetConnectionProfile
```

### 12.2 SMB security

- Disable the **SMB1** protocol unless an exceptional, documented legacy need exists; plan replacement.
- Use SMB signing and, for sensitive use cases, SMB encryption where compatible.
- Avoid unauthenticated guest access and unnecessary open shares.
- Limit access by both share and NTFS ACLs.
- Use Kerberos in domain environments and review legacy NTLM dependency.
- Modern Windows 11 builds (notably 24H2 Pro/Enterprise/Education) have stronger SMB signing defaults; verify your edition and effective configuration.

Inspect:

```powershell
Get-SmbClientConfiguration | Select-Object RequireSecuritySignature, EnableInsecureGuestLogons
Get-SmbServerConfiguration | Select-Object RequireSecuritySignature, EnableSMB1Protocol
```

Do not disable SMB signing to resolve a broken NAS connection without first investigating its compatibility and firmware support.

### 12.3 DNS, DHCP, and segmentation

Use a controlled DNS service; avoid unmanaged DNS changes on domain clients. Segment production workloads, admin management interfaces, guest networks, IoT, and test labs. Host-based firewalls enforce boundaries **within** a subnet where VLANs alone may not suffice. Inventory the effect of IPv6: disabling IPv6 globally is generally not a sound Windows-hardening shortcut.

---

## 13. Active Directory, Group Policy, and Microsoft Entra hardening

### 13.1 Domain architecture

Active Directory Domain Services (AD DS) centralizes authentication, policy, authorization and directory services. Its security depends on domain controllers, privileged identities, Kerberos, DNS, SYSVOL, GPO delegation, endpoints, certificate services and identity synchronization. A hardened workstation does not compensate for a compromised domain administrator.

**Primary principles:** isolate privileged roles, restrict delegation, patch DCs, monitor authentication, minimize standing privilege, validate backups, and control GPO changes.

### 13.2 Group Policy design

Group Policy applies settings according to site, domain, OU, inheritance, security filtering, WMI filters and policy precedence. Design OUs around administrative responsibility and security needs—not solely organizational charts.

Suggested policy categories:

| GPO domain | Example controls |
|---|---|
| Account security | Password and lockout policy, Kerberos rules, audit configuration |
| Workstation baseline | Firewall, Defender, SmartScreen, BitLocker, removable-device policy |
| Privilege controls | User rights assignments, local admin membership, UAC, RDP restrictions |
| Credential security | LSA, Credential Guard, Windows Hello for Business |
| Network | SMB signing, firewall policy, permitted management protocols |
| Application control | App Control for Business / AppLocker |
| Logging | Advanced audit policy, event log size, central collection |
| Administrative workstations | Stronger network isolation and privilege limitations |

**Change discipline:** maintain GPO backups, change tickets, pilot OUs, defined rollback, and drift reports. Track GPO editors and delegations. A Group Policy object in the wrong OU or filtered incorrectly can leave hosts unprotected.

### 13.3 Windows LAPS

Windows Local Administrator Password Solution (Windows LAPS) manages designated local admin passwords and stores or backs up passwords according to configured policy, including supported AD and Entra scenarios. Use unique randomized per-device passwords and restrict who can retrieve them. Review password rotation, expiration, administrative access, and post-authentication actions. LAPS must actually be configured: the presence of Windows LAPS components does not mean a device is enrolled.

**Risk:** overly broad AD extended-rights permissions can expose LAPS secrets. Review who can read password attributes, not just who can change them.

### 13.4 Domain privileged accounts

- Keep Domain Admins and Enterprise Admins membership exceptionally small.
- Avoid routine workstation logons with domain-wide admin accounts.
- Use dedicated privileged access devices or hardened admin sessions.
- Require phishing-resistant MFA wherever supported, especially for cloud control planes.
- Limit remote logon rights and lateral administrative reach.
- Review nested groups, delegated OU ACLs, service account rights, old GPOs, and forgotten administrative tools.
- Keep **break-glass** access documented and strongly controlled; test recovery without exposing credentials.

### 13.5 Kerberos, NTLM, LDAP, and SMB

Prefer modern Kerberos-authenticated workflows where supported. Audit use of NTLM before changing or restricting it, since old applications may depend on it. Protect LDAP authentication with signing and channel binding as supported and required; test domain-controller and application compatibility. Require SMB signing and block unneeded guest access; avoid blanket compatibility workarounds that weaken authentication integrity.

### 13.6 Active Directory Certificate Services (AD CS)

Treat enterprise PKI as a privileged infrastructure service. Audit certificate templates, enrollment permissions, issuance requirements, CA administration, key protection, certificate lifetimes and revocation. Unsafe certificate enrollment and authentication mappings can create domain compromise paths even with otherwise reasonable password policy.

### 13.7 Microsoft Entra and hybrid identity

- Enforce conditional access policies suitable to user risk and device compliance.
- Require phishing-resistant authentication for administrators and high-risk access where feasible.
- Restrict application consent and inspect overly broad OAuth permissions.
- Review guest access, dormant accounts, privileged role eligibility and device registration rights.
- Use managed identity or scoped service principals instead of reusable secrets where supported.
- Treat hybrid synchronization, federation and identity recovery as critical trust boundaries.

Do not assume that joining a device to a domain or Entra automatically turns on all desired protections: verify policy compliance and actual effective settings.

---

## 14. Secure administration, PowerShell, and execution controls

### 14.1 PowerShell trust model

PowerShell is a legitimate administrative platform and a common dual-use tool. Treat downloaded scripts as untrusted code until reviewed. Prefer signed, versioned scripts from reputable sources; inspect dependencies, network operations, file writes, secret access and required privilege before execution.

**Execution Policy** is an administrative convenience and safety mechanism, **not a true security boundary**. A setting such as `RemoteSigned` cannot by itself stop a determined adversary or malicious executable. Use App Control for Business, Defender, EDR, privilege management, attack-surface reduction, and logging for actual defense-in-depth.

### 14.2 Auditing and script logs

For managed environments, consider **PowerShell Script Block Logging**, **Module Logging**, and appropriate transcription policies. Logging may capture secrets or sensitive operational data; define retention, access control, redaction and central collection accordingly. Do not indiscriminately enable maximum logging with no capacity or privacy plan.

### 14.3 Secure script development

- Use `Set-StrictMode`, explicit parameters, error handling and clear exit codes where appropriate.
- Avoid concatenating untrusted input into shell commands.
- Never hardcode passwords, API tokens, recovery keys or certificates into scripts.
- Prefer least-privileged service identities and managed secret stores.
- Separate **audit-only** and **change/apply** modes.
- Record exact versions, tested Windows builds, required modules and reversible behavior.
- Do not pipe unreviewed web content directly into an elevated PowerShell interpreter.

### 14.4 Remote management

Prefer managed administrative endpoints, authenticated encrypted remoting, constrained privilege and logging. Define which devices may administer which other devices. Avoid broad wildcard host-trust changes, unencrypted protocols, and exposed internet-facing management ports.

---

## 15. Logs, auditing, incident response, and backup strategy

### 15.1 Windows event logs

Key locations:
- **Windows Logs → Security:** logon, privilege, account-management and policy events (depending on audit policy).
- **Windows Logs → System:** service, driver and startup issues.
- **Applications and Services Logs → Microsoft → Windows → PowerShell:** PowerShell operational events where configured.
- **Microsoft-Windows-Windows Defender/Operational:** antivirus/security events.
- **Microsoft-Windows-Sysmon/Operational:** when Sysmon has been deliberately installed and configured.

Example events that may aid investigations: **4624** successful logon, **4625** failed logon, **4672** special privileges assigned to new logon, **4720** local/domain user account created, and **4688** process creation if relevant audit settings are enabled. Event interpretation requires logon types, subject/target fields, machine role and surrounding context; one event ID is not proof of compromise.

### 15.2 Detection engineering

Centralize logs in a managed SIEM or log platform, protect timestamps and log integrity, and alert on high-value changes: privileged group additions, new logon mechanisms, suspicious services, security configuration changes, unusual remote administration and anomalous account recovery. Tune alerts to reduce noise and validate them using authorized simulations.

### 15.3 Backups and ransomware recovery

Follow a versioned, segregated backup strategy: multiple copies, different media, and at least one offline or logically isolated copy. Encrypt backups with separately protected keys. Test restores—including application consistency and bare-metal recovery—not merely whether a backup job reports success.

Backups should cover: business data, recovery keys, certificates, configuration, necessary software versions, AD system-state recovery plans where relevant, and incident-response contact documentation. Restrict backup operators and ensure the backup management plane is not trivially reachable from ordinary user sessions.

### 15.4 Incident procedure

If compromise is suspected: preserve available evidence; use the organization's incident-response process; isolate affected endpoints if appropriate; assess scope; rotate affected secrets from a trusted device; remediate persistence; recover from known-good sources; and monitor for recurrence. Avoid randomly running cleanup scripts that destroy forensic artifacts before the incident is scoped.

---

## 16. Configuration baselines

### 16.1 Personal Windows 11 laptop

- [ ] Supported Windows build and current patches
- [ ] Secure Boot and TPM enabled where supported
- [ ] Disk encryption enabled; recovery key backed up and verified
- [ ] Standard daily user; separate admin account
- [ ] Windows Hello plus secure account recovery
- [ ] Strong unique passwords/passkeys and MFA for critical accounts
- [ ] Defender real-time protection, SmartScreen and firewall on
- [ ] Memory Integrity enabled where compatible
- [ ] Automatic locking and safe screen timeout
- [ ] Unneeded RDP, sharing and network discovery disabled
- [ ] Browser updated; tracker protection and permissions reviewed
- [ ] Third-party apps and extensions audited
- [ ] Private data / cloud sync / document metadata reviewed
- [ ] Encrypted, versioned and tested backup

### 16.2 Privacy-focused workstation

All personal controls, plus:
- [ ] Local Windows sign-in account if cloud identity independence is a goal
- [ ] Explicitly verified encryption after local-account setup/switch
- [ ] Separate browser profiles, Windows accounts or VMs for distinct activities
- [ ] Firefox/Brave for everyday privacy, or Mullvad Browser for anti-fingerprinting goals
- [ ] Tor Browser for appropriately scoped anonymity goals
- [ ] Minimal extensions and tracking permissions
- [ ] Purpose-specific email aliases where allowed
- [ ] Review telemetry, optional sync and online processing features
- [ ] Understand VPN and DNS provider trust boundaries
- [ ] Inspect metadata before sharing public files

### 16.3 Managed enterprise endpoint

All applicable workstation controls, plus:
- [ ] Current Microsoft Security Compliance Toolkit baseline evaluated
- [ ] Centralized configuration and drift management
- [ ] MFA/passkeys for enterprise identity and administrators
- [ ] LAPS deployed and verified
- [ ] Credential Guard / LSA protection evaluated and enabled where supported
- [ ] App Control for Business or suitable allowlisting policy
- [ ] Defender/EDR centrally monitored
- [ ] Segmented remote management with privileged-access controls
- [ ] SMB/NTLM/LDAP posture assessed and hardened
- [ ] GPO ownership, delegation and rollback documented
- [ ] AD CS certificates and enrollment rules reviewed if in use
- [ ] Centralized audit logging and alert response ownership
- [ ] Recovery, backup and disaster-recovery exercises performed

---

## 17. Read-only PowerShell audit commands

> Run only on devices you own or administer. Some commands require administrator rights, Windows PowerShell 5.1, relevant modules, or a managed/domain context. Outputs may contain private hostnames, account names, internal IP addresses and other sensitive configuration; do not commit raw audit output to a public repository.

```powershell
# OS edition, version and build
Get-ComputerInfo | Select-Object CsName, WindowsProductName, WindowsVersion, OsBuildNumber

# Local accounts and local Administrators group (built-in group SID)
Get-LocalUser | Select-Object Name, Enabled, LastLogon
Get-LocalGroupMember -SID 'S-1-5-32-544'

# Updates, installed hotfix inventory
Get-HotFix | Sort-Object InstalledOn -Descending | Select-Object -First 15

# BitLocker status (do not export recovery secrets)
Get-BitLockerVolume | Select-Object MountPoint, VolumeStatus, ProtectionStatus, EncryptionPercentage

# Defender status and policy
Get-MpComputerStatus | Select-Object AntivirusEnabled, RealTimeProtectionEnabled, AMServiceEnabled
Get-MpPreference | Select-Object DisableRealtimeMonitoring, EnableControlledFolderAccess

# Firewall profiles and enabled rules
Get-NetFirewallProfile | Select-Object Name, Enabled, DefaultInboundAction, DefaultOutboundAction
Get-NetFirewallRule -Enabled True | Select-Object DisplayName, Direction, Action, Profile

# Ports and network configuration
Get-NetTCPConnection -State Listen | Select-Object LocalAddress, LocalPort, OwningProcess
Get-NetUDPEndpoint | Select-Object LocalAddress, LocalPort, OwningProcess
Get-DnsClientServerAddress
Get-NetConnectionProfile

# Services and scheduled tasks
Get-CimInstance Win32_Service | Select-Object Name, State, StartMode, StartName, PathName
Get-ScheduledTask | Select-Object TaskName, TaskPath, State

# PowerShell execution-policy visibility (not a security boundary)
Get-ExecutionPolicy -List

# SMB configuration
Get-SmbClientConfiguration | Select-Object RequireSecuritySignature, EnableInsecureGuestLogons
Get-SmbServerConfiguration | Select-Object RequireSecuritySignature, EnableSMB1Protocol

# Recent authentication failures (subject to audit policy and permission)
Get-WinEvent -FilterHashtable @{ LogName='Security'; Id=4625 } -MaxEvents 10 |
    Select-Object TimeCreated, Id, ProviderName, Message
```

### Domain-only audit examples

Requires a domain-connected context and the ActiveDirectory module (RSAT on clients); permissions and module availability vary.

```powershell
Import-Module ActiveDirectory

# Domain identification and password policy
Get-ADDomain | Select-Object DNSRoot, DomainMode, PDCEmulator
Get-ADDefaultDomainPasswordPolicy

# Review privileged group membership
Get-ADGroupMember -Identity 'Domain Admins' |
    Select-Object Name, ObjectClass, DistinguishedName

# Effective policy sources on this machine
gpresult /r
```

**Interpretation:** these checks provide inventory, not a security verdict. For example, a listening port does not prove internet exposure, and Defender reporting enabled does not prove that alerts are monitored. Correlate findings with policy and actual reachability.

---

## 18. Common security misconceptions and failure modes

1. **“I use Incognito, so I am anonymous.”** Private windows mainly reduce certain local browser history/cookie persistence; networks and websites can still observe relevant activity.
2. **“My drive is encrypted, so malware cannot read my files.”** Once you unlock it, processes with appropriate permissions can access files. Encryption at rest mitigates a different threat.
3. **“A 4-digit Windows Hello PIN is equivalent to a 4-digit internet password.”** Hello credentials are usually device-bound and can rely on TPM protections; nevertheless, choose a suitable PIN and protect the machine physically.
4. **“Disabling telemetry improves security.”** Blindly disabling services can remove patching, antimalware or detection capabilities. Configure privacy separately from safety-critical components.
5. **“PowerShell execution policy prevents malicious scripts.”** It is not a security boundary.
6. **“VPN = anonymity.”** A VPN changes network trust and public IP exposure but not account identification, tracking cookies or device malware.
7. **“I can turn off the firewall because the router has one.”** Lateral movement and untrusted local networks remain relevant.
8. **“Local account = automatically more secure.”** It may improve independence and limit certain cloud links, but loses some integrated identity and recovery capabilities. Threat model and operational discipline matter.
9. **“Domain joined = hardened.”** Actual GPO application, privileges, endpoint state, delegation and monitoring must be verified.
10. **“A backup exists, so recovery is assured.”** Unrestored, untested or unprotected backups may fail during an incident.
11. **“More privacy extensions always improve anonymity.”** Unusual combinations can make a browser easier to fingerprint.
12. **“One scanner output proves compromise.”** Security findings require validation, context, severity assessment and reproducible evidence.

---

## 19. Official references and further reading

**Microsoft — device security and configuration**

- Windows Security configuration framework and supported security baselines: https://learn.microsoft.com/en-us/windows/security/operating-system-security/device-management/windows-security-configuration-framework/get-support-for-security-baselines
- Microsoft Security Compliance Toolkit: https://learn.microsoft.com/en-us/windows/security/operating-system-security/device-management/windows-security-configuration-framework/security-compliance-toolkit-10
- BitLocker planning guide: https://learn.microsoft.com/en-us/windows/security/operating-system-security/data-protection/bitlocker/planning-guide
- Windows Device Encryption: https://support.microsoft.com/en-us/windows/security/encryption/device-encryption-in-windows
- Memory Integrity: https://learn.microsoft.com/en-us/windows/security/hardware-security/enable-virtualization-based-protection-of-code-integrity
- Credential Guard: https://learn.microsoft.com/en-us/windows/security/identity-protection/credential-guard/
- Advanced credential protection and LSA: https://learn.microsoft.com/en-us/windows/security/book/identity-protection-advanced-credential-protection
- Windows 11 application and driver control: https://learn.microsoft.com/en-us/windows/security/book/application-security-application-and-driver-control
- Microsoft Defender PowerShell cmdlets: https://learn.microsoft.com/en-us/powershell/module/defender/
- Windows account options and local account: https://support.microsoft.com/en-gb/accounts-billing/manage/change-from-a-local-account-to-a-microsoft-account-in-windows
- Windows passwords, Windows Hello and passkeys: https://support.microsoft.com/en-us/windows/security/identity-signin/help-for-accounts-in-windows

**Microsoft — domain and enterprise**

- Windows LAPS overview: https://learn.microsoft.com/en-us/windows-server/identity/laps/laps-overview
- Windows LAPS configuration: https://learn.microsoft.com/en-us/windows-server/identity/laps/laps-management-policy-settings
- SMB signing: https://learn.microsoft.com/en-us/windows-server/storage/file-server/smb-signing
- SMB security hardening: https://learn.microsoft.com/en-us/windows-server/storage/file-server/smb-security-hardening
- Windows passwordless experience: https://learn.microsoft.com/en-us/windows/security/identity-protection/passwordless-experience/
- Microsoft Learn security portal: https://learn.microsoft.com/en-us/security/

**Browsers, privacy and anonymity**

- Mozilla Enhanced Tracking Protection: https://support.mozilla.org/en-US/kb/enhanced-tracking-protection-firefox-desktop
- Tor Project browser safety: https://support.torproject.org/tor-browser/security/using-tb-safely/
- Privacy Guides desktop browser comparison (independent community recommendations; review their assumptions): https://www.privacyguides.org/en/desktop-browsers/
- Tor Project: https://www.torproject.org/
- Firefox: https://www.mozilla.org/firefox/
- Brave: https://brave.com/
- Mullvad Browser: https://mullvad.net/browser

**How to use this document:** Treat links as starting points, revalidate settings against the exact Windows release and organization policy, and never copy production secrets, credential material, internal topology or recovery keys into a public Git repository.


---

# Part IV — Advanced Windows desktop security engineering (2026 edition)

**Read before changing anything:** Commands marked **Inspect** do not intentionally alter configuration; **Change** commands do. Administrator rights, device edition, hardware, current build and organizational policy materially change the results. Save your BitLocker recovery key, verified backup and bootable recovery media before modifying the boot chain, disk encryption, credential providers or application-control policy. Windows 10 Home/Pro standard support ended on 14 October 2025; an enrolled ESU device is not equivalent to a fully supported Windows 11 build.

## 20. Establish a verifiable Windows security posture

A "secure" checkbox is not evidence. Record the Windows build, installed security updates, firmware posture, domain join, virtualization state, encryption protectors, local principals, exposed interfaces and recovery readiness. Separate **configuration evidence** from **effective enforcement**: a policy entry can exist while a competing policy, pending restart or unsupported hardware prevents enforcement.

**Inspect — PowerShell:**
```powershell
Get-ComputerInfo | Select-Object CsName,WindowsProductName,WindowsVersion,OsBuildNumber,OsArchitecture
Get-CimInstance Win32_ComputerSystem | Select-Object Manufacturer,Model,Domain,PartOfDomain
Get-Tpm
Confirm-SecureBootUEFI
Get-HotFix | Sort-Object InstalledOn -Descending | Select-Object -First 10
```
`Get-Tpm` describes TPM availability, not encryption enforcement. `Confirm-SecureBootUEFI` can fail on legacy BIOS or when the command lacks access. `Get-HotFix` does not enumerate every update package or driver. Check Windows Update history and Windows release-health advisories separately.

**How to:** Capture command output in a protected case folder, log time zone, record OS build and check the vendor's support status. **Verify:** repeat after reboots and feature upgrades. **Risk:** copying device IDs, usernames or BitLocker key protectors into a public GitHub repo can compromise privacy.

## 21. Hardware chain of trust: firmware, Secure Boot, TPM 2.0, DRTM and DMA

The trust path includes UEFI firmware, authenticated boot components, TPM measurements and the Windows kernel. Secure Boot validates allowed boot components; it does not prove every firmware component is benign. TPM-based protection binds secrets to measured platform state. Kernel DMA Protection and modern IOMMU settings reduce certain peripheral DMA threats; support is device dependent. Secure Launch/DRTM is distinct from classic Secure Boot and requires compatible hardware and configuration.

**Inspect:**
```powershell
Get-Tpm | Format-List
Confirm-SecureBootUEFI
Get-CimInstance Win32_DeviceGuard | Format-List *
msinfo32.exe
```
`msinfo32` provides GUI indicators for Secure Boot, virtualization-based security and kernel DMA protection where available. **How to:** update firmware from the OEM; review UEFI administrative password and external boot settings; retain a recovery route; enable available integrity features through supported settings. **Verify:** inspect effective VBS state after reboot. **Risk:** clearing the TPM, changing PCR-relevant firmware state or replacing the motherboard may trigger BitLocker recovery. Never clear a TPM just to silence a warning.

## 22. BitLocker engineering: TPM-only versus TPM+PIN

BitLocker encrypts volume data and protects secrets at rest. TPM-only unlock emphasizes unattended startup; TPM+startup PIN adds a knowledge factor before the OS boots. A *Windows Hello PIN* unlocks the user account after boot and is **not** a BitLocker startup PIN. Recovery keys are extraordinarily sensitive. Device Encryption automates BitLocker on eligible devices but does not expose all Pro/Enterprise management controls in the same way.

**Inspect:**
```powershell
Get-BitLockerVolume | Select-Object MountPoint,VolumeStatus,ProtectionStatus,EncryptionMethod,KeyProtector
manage-bde -status C:
manage-bde -protectors -get C:
```
**Important:** `manage-bde -protectors -get` can show sensitive recovery information; do not publish raw output. **How to:** open *Control Panel → BitLocker Drive Encryption* (where supported); back up and verify the recovery key independently; only then choose supported protectors and encryption policy. Consider TPM+PIN for travel/theft risk after confirming platform capability and recovery procedures. **Verify:** boot twice; confirm protection status is **On** rather than simply that volume conversion completed. **Risk:** never script protector removal or encryption suspension as a default "fix"; recovery-key escrow to a Microsoft or organizational account affects the privacy model.

## 23. BitLocker recovery, PCR changes and encrypted device disposal

A recovery prompt may be legitimate after firmware updates, boot-path changes or hardware replacement; repeated prompts merit investigation. A recovery key does not reveal what caused the state change. **How to:** identify key ID, retrieve the matching recovery key from the designated secure store, record the triggering maintenance, unlock and investigate event logs before resealing. Where using cloud escrow, assess who can access account recovery and whether compromise of that account exposes the key.

**Inspect:**
```powershell
Get-WinEvent -ListLog '*BitLocker*' | Select-Object LogName
Get-Volume | Select-Object DriveLetter,FileSystem,HealthStatus,SizeRemaining
reagentc /info
```
Before resale, use the vendor's supported reset/drive-erase procedure and confirm the device is no longer enrolled or linked to cloud accounts. Cryptographic erasure depends on correct key destruction, SSD controller behavior and prior encryption state; a quick format is not a guaranteed sanitization method. **Risk:** never perform `diskpart clean` or `manage-bde -off` on a device without an independently verified backup and approved disposal plan.

## 24. Local Windows accounts, email-free login and account privacy

A local account can authenticate to Windows without a personal Microsoft email address. However, Windows 11 out-of-box setup options vary by edition, build and deployment type; do not rely on unverified `OOBE\BYPASSNRO`, network tricks, unsupported registry edits or modded ISOs. Device sign-in, software activation, Store purchases, OneDrive and account recovery are independent choices.

**Inspect:**
```powershell
Get-LocalUser | Select-Object Name,Enabled,LastLogon
whoami /user
whoami /groups
Get-CimInstance Win32_ComputerSystem | Select-Object PartOfDomain,Domain
```
**How to:** use the supported local-account option if present during setup, or create a local account afterward via *Settings → Accounts → Other users* (path can vary) and migrate personal files safely. Maintain a separate, strongly protected local administrator account and use a standard user for everyday activity. **Verify:** disconnect from the Internet and sign in to the local profile; verify you can still access offline recovery material. **Risk:** local login alone does not disable all telemetry or make web browsing anonymous.

## 25. Authentication: Hello, passkeys, FIDO2 and account recovery

Windows Hello uses device-bound authentication methods, typically backed by TPM. A Hello PIN is constrained to that device rather than being a reusable cloud-account password. Passkeys rely on authenticator/private-key location and website support; some sync across accounts, others stay hardware-bound. FIDO2 security keys resist phishing better than SMS codes but require a recovery strategy.

**How to:** set a long device password where applicable; configure Hello; enroll two separate hardware keys for important online accounts; store recovery codes offline; review trusted devices and account recovery email/phone. **Verify:** test sign-in and recovery on a second device *without* publishing backup codes. **Risk:** a biometric unlock does not protect an already unlocked malicious session. Password-manager compromise, browser-extension access and session-token theft remain separate threats.

## 26. Token elevation, UAC and privileged desktop sessions

Windows distinguishes access tokens, integrity levels, user rights, NTFS permissions and process privilege. UAC prompts are not a substitute for a standard user account; admin sessions remain higher risk because approved elevation can alter system configuration. The built-in Administrators group membership is not a complete audit of effective privilege, since services and scheduled tasks may run as `SYSTEM` or other identities.

**Inspect:**
```powershell
whoami /priv
whoami /groups
Get-LocalGroupMember -SID 'S-1-5-32-544'
Get-CimInstance Win32_Service | Select-Object Name,StartName,State,PathName
```
**How to:** use a daily standard account; use a separate administrator identity only for maintenance; inspect service accounts and scheduled-task principals; keep UAC enabled. **Verify:** attempt an administrator-only configuration task and confirm elevation is required. **Risk:** disabling UAC, enabling permanent built-in Administrator sign-in or auto-elevating arbitrary downloaded scripts defeats the intended boundary.

## 27. NTFS, inheritance, alternate streams and executable exposure

NTFS ACLs decide file access by SID, not by display name. Inherited permissions, owner privileges, file shares, alternate data streams and reparse points complicate effective access reviews. Share permissions and NTFS permissions interact; the most restrictive effective combination often determines network access.

**Inspect:**
```powershell
Get-Acl "$env:USERPROFILE\Documents" | Format-List
icacls "$env:USERPROFILE\Documents"
Get-SmbShare | Select-Object Name,Path,Description
Get-ChildItem "$env:TEMP" -Force | Select-Object -First 10 Name,Attributes
```
**How to:** identify the actual SID/identity and required access; make narrowly scoped changes through the Security GUI or controlled `icacls` invocation; document inheritance before modifying it. **Verify:** check effective access from a separate non-admin account. **Risk:** recursively replacing ownership or denying `SYSTEM` can prevent backup, repair and ordinary app execution.

## 28. Device Guard, HVCI, vulnerable drivers and isolation

Virtualization-based security (VBS) and hypervisor-protected code integrity (HVCI, also called Memory Integrity) isolate security-critical functions. Kernel driver trust is a distinct control; a signed but vulnerable driver can still expose kernel privileges. Credential Guard protects some authentication secrets in supported configurations; it is not a universal shield against phishing or session abuse.

**Inspect:**
```powershell
Get-CimInstance Win32_DeviceGuard | Select-Object -ExpandProperty SecurityServicesRunning
Get-MpComputerStatus | Select-Object AMServiceEnabled,RealTimeProtectionEnabled
Get-CimInstance Win32_SystemDriver | Select-Object Name,State,PathName
```
**How to:** inspect *Windows Security → Device security → Core isolation* and review incompatible drivers before enabling relevant options. **Verify:** reboot and check actual running state plus event logs. **Risk:** forcing these settings via copied registry snippets can break device drivers or hide the fact that hardware requirements are unmet.

## 29. Smart App Control, reputation, WDAC and software trust

Smart App Control is a Windows 11 consumer application-control feature with evaluation and enforcement states and eligibility constraints. App Control for Business / WDAC is a more granular policy system; policy design requires audit-mode testing. Microsoft Defender SmartScreen addresses reputation and malicious downloads, but an apparently signed app is not necessarily trustworthy.

**Inspect:**
```powershell
Get-MpPreference | Select-Object PUAProtection,EnableControlledFolderAccess
Get-AuthenticodeSignature 'C:\Windows\System32\notepad.exe' | Format-List Status,SignerCertificate
Get-FileHash 'C:\Windows\System32\notepad.exe' -Algorithm SHA256
```
**How to:** retain SmartScreen and reputation-based protection, test trusted software in a Sandbox/VM, download from primary publishers, verify signatures and publisher identities, and restrict auto-start. **Verify:** check Windows Security effective Smart App Control mode and event logs. **Risk:** setting WDAC into enforcement without a pilot and rollback can lock you out of legitimate administrative utilities.

## 30. Microsoft Defender layered review: tamper protection, ASR, ransomware

Real-time antivirus, cloud-delivered protection, potentially unwanted application blocking, attack surface reduction (ASR), tamper protection and Controlled Folder Access serve different functions. ASR can prevent risky process behaviors but needs per-rule testing. Controlled Folder Access can interrupt legitimate applications if configured without review.

**Inspect:**
```powershell
Get-MpComputerStatus | Select-Object AntivirusEnabled,RealTimeProtectionEnabled,AntivirusSignatureVersion,AntivirusSignatureLastUpdated
Get-MpPreference | Select-Object PUAProtection,EnableControlledFolderAccess,AttackSurfaceReductionRules_Ids,AttackSurfaceReductionRules_Actions
Get-MpThreatDetection | Select-Object -First 10
```
**How to:** review Defender configuration, enable supported safeguards through Windows Security, maintain signatures, and assess controlled-folder exceptions individually. **Verify:** review Defender operational logs and a non-malicious validation scenario. **Risk:** disabling Defender for testing while connected to the Internet is not a professional baseline; use isolated VMs and explicit approved exceptions.

## 31. PowerShell trust: execution policies are not a security boundary

`Get-ExecutionPolicy` describes a scripting policy, not a containment mechanism. A downloaded `.ps1` still executes with the caller's authority, and untrusted helper functions can steal credentials or modify startup items. Script signing, policy, constrained environments and auditing are different controls.

**Inspect:**
```powershell
Get-ExecutionPolicy -List
$PSVersionTable
Get-AuthenticodeSignature '.\reviewed-script.ps1'
Get-FileHash '.\reviewed-script.ps1' -Algorithm SHA256
```
The filename is a placeholder. **How to:** review the source, dependencies, remote downloads and elevated actions; run scoped code inside a disposable VM as a standard user; record hashes; do not blindly use `Invoke-Expression` on downloaded content. **Verify:** inspect process and PowerShell operational logs where configured. **Risk:** `Set-ExecutionPolicy Bypass` is not remediation; it simply changes a policy setting and offers no proof of safety.

## 32. Windows Firewall: effective rules, profiles and egress

Windows Firewall rules can be scoped by network profile, local and remote address, protocol, port, service, interface and application path. A firewall rule existing does not prove a connection is reachable: routing, profiles, network isolation and other filters matter. Network location settings must reflect the actual trust level of the connected Wi-Fi/LAN.

**Inspect:**
```powershell
Get-NetFirewallProfile | Select-Object Name,Enabled,DefaultInboundAction,DefaultOutboundAction
Get-NetConnectionProfile
Get-NetTCPConnection -State Listen | Sort-Object LocalPort
Get-NetFirewallRule -Enabled True -Direction Inbound | Select-Object -First 30 DisplayName,Profile,Action
```
**How to:** keep unsolicited inbound traffic blocked by default; use Public profile on unfamiliar networks; limit legitimate inbound exceptions to intended apps/interfaces; review egress using application telemetry and DNS logs. **Verify:** test from an approved separate machine. **Risk:** turning on blanket outbound deny can break certificate checks, updates, VPN clients or recovery agents; test before deploying.

## 33. RDP, SMB, WinRM and workstation lateral exposure

Remote Desktop, SMB file sharing and Windows Remote Management can expose sensitive authentication and administrative functions. On a personal desktop, turn them off unless required. RDP network-level authentication and strong credentials reduce risk but do not justify exposing RDP to the public Internet.

**Inspect:**
```powershell
Get-Service TermService,WinRM,LanmanServer -ErrorAction SilentlyContinue | Select-Object Name,Status,StartType
Get-SmbServerConfiguration | Select-Object EnableSMB1Protocol,EnableSMB2Protocol,RequireSecuritySignature
Get-NetTCPConnection -State Listen | Where-Object LocalPort -in 3389,445,5985,5986
```
**How to:** disable unnecessary remote access using supported Windows Settings/Features; when remote access is required, restrict access behind a trusted network or approved VPN with MFA and host firewall scope. **Verify:** conduct an authorized connectivity test and review sign-in logs. **Risk:** unplanned changes can sever your own remote session; preserve local console access.

## 34. DNS, IPv6, WebRTC, browser profiles and tracking

DNS encryption, HTTPS, VPN routing, Tor and tracking protection solve different problems. A VPN hides destination traffic from some local observers but shifts trust to the VPN provider. IPv6 leaks occur when tunnel policy and routing do not agree. WebRTC reveals network-path information under some configurations; browser fingerprinting spans language, fonts, GPU and extensions.

**Inspect:**
```powershell
Get-DnsClientServerAddress
Get-NetRoute -AddressFamily IPv4 | Sort-Object RouteMetric | Select-Object -First 15
Get-NetRoute -AddressFamily IPv6 | Sort-Object RouteMetric | Select-Object -First 15
Get-NetAdapter | Select-Object Name,Status,LinkSpeed
```
**How to:** define the threat model (Wi-Fi observer vs ISP vs website vs account provider), use reputable auto-updated browsers, maintain a distinct browser profile per identity, disable unnecessary extensions and avoid logging into personal accounts from pseudonymous sessions. **Verify:** inspect effective DNS and route paths when connected and after reconnecting. **Risk:** an incognito/private window is not anonymity; some aggressive anti-fingerprinting customizations can make a browser *more* unusual.

## 35. Windows Sandbox, Hyper-V and disposable analysis environments

Windows Sandbox and Hyper-V help isolate untrusted software but depend on edition, CPU virtualization support and host patching. Sandbox sessions may have networking, clipboard and mapped folders depending on configuration. A VM snapshot is a rollback convenience, not a substitute for secure cleanup of exported sensitive data.

**Inspect:**
```powershell
Get-WindowsOptionalFeature -Online -FeatureName Containers-DisposableClientVM,Microsoft-Hyper-V-All -ErrorAction SilentlyContinue
Get-CimInstance Win32_Processor | Select-Object Name,VirtualizationFirmwareEnabled
systeminfo.exe
```
**How to:** use a patched disposable VM; disable host filesystem mappings and clipboard when analyzing unknown samples; separate work network from lab network; document snapshots and virtual adapters. **Verify:** check host listening ports, routes and shared-folder configuration. **Risk:** a bridged pentesting VM becomes a peer on the real network; never bridge into an environment without authorization.

## 36. Persistence auditing: services, tasks, startup, WMI and extensions

Windows auto-start mechanisms include services, scheduled tasks, Run keys, user Startup folders, WMI subscriptions, browser extensions and package-specific update services. Presence alone is not malicious; assess signer, path, timing, parent process, change history and purpose.

**Inspect:**
```powershell
Get-ScheduledTask | Select-Object TaskName,TaskPath,State
Get-CimInstance Win32_Service | Select-Object Name,PathName,StartName,State
Get-ItemProperty 'HKCU:\Software\Microsoft\Windows\CurrentVersion\Run' -ErrorAction SilentlyContinue
Get-ChildItem "$env:APPDATA\Microsoft\Windows\Start Menu\Programs\Startup" -Force -ErrorAction SilentlyContinue
```
**How to:** capture baseline, correlate unexpected entries with installation logs and hashes, inspect the publisher and user context, and use trusted security tooling for deeper analysis. **Verify:** repeat scans after a clean reboot. **Risk:** deleting unknown services or WMI items without attribution can disable backup or security software.

## 37. Event logging, Sysmon and chain of custody

Windows Event Logs can establish login and service activity when auditing is enabled and logs are retained. Sysmon provides additional event types but requires careful configuration to avoid high noise and privacy exposure. Single events rarely establish an entire incident; corroborate with timestamps, user/process identifiers and artifacts.

**Inspect:**
```powershell
Get-WinEvent -ListLog 'Microsoft-Windows-Windows Defender/Operational','Microsoft-Windows-PowerShell/Operational' -ErrorAction SilentlyContinue
Get-WinEvent -FilterHashtable @{LogName='Security';Id=4625,4672,4720} -MaxEvents 20 -ErrorAction SilentlyContinue | Select-Object TimeCreated,Id,ProviderName
wevtutil gli Security
```
**How to:** specify audit questions, tune collection and log size, export in native format where appropriate, hash exported evidence and annotate the source computer and UTC offset. **Verify:** generate benign events in a lab and confirm presence. **Risk:** log exports can contain user names, machine names, internal addresses and sensitive file paths; encrypt and restrict them.

## 38. Backups, ransomware recovery and restore testing

A backup is effective only if it can be restored. A synchronized folder is not inherently a backup because deletions and encryption events may synchronize too. Use versioned, offline or immutable copies where feasible. Record whether BitLocker encryption also protects backups and where backup keys live.

**How to:** adopt 3-2-1-style redundancy suited to your data; protect an offline recovery set; document system-image versus file restore; restore representative files to an isolated device; periodically rehearse recovery from device loss. **Verify:** test checksums, file readability, backup catalog integrity and recovery of MFA/password manager secrets. **Risk:** restoring a compromised profile, browser extension or scheduled task may reintroduce the incident.

## 39. Secure development workstation and credential separation

Separate personal accounts, client work identities and test-lab accounts. Do not run security utilities in your primary browser profile or keep client API keys inside PowerShell history, git commits, screenshots or crash dumps. Watch for `git remote` endpoints, default credential helpers and environment variables inherited into development processes.

**Inspect:**
```powershell
git remote -v
git status --short
Get-ChildItem Env: | Where-Object Name -match 'PROXY|TOKEN|KEY' | Select-Object Name
Get-Command git,ssh -ErrorAction SilentlyContinue | Select-Object Name,Source
```
The environment check intentionally displays **names only**, not secret values. **How to:** use a password manager or supported secret store; choose one identity per engagement; use short-lived keys; configure `.gitignore` for captures, reports and secrets; rotate exposed credentials immediately. **Verify:** inspect staged changes before every commit. **Risk:** private GitHub repositories are access controls, not permission to publish client data.

## 40. Portable security field kit: clean builds and audit evidence

Maintain a known-good Windows recovery drive, vendor firmware source list, verified OS download instructions and signed tool inventory. Use a removable drive with separate encrypted evidence and non-sensitive bootstrap materials; avoid plugging unknown USB devices into both sensitive hosts and lab machines. Document installed tools by exact build rather than assuming `latest` remains reproducible.

**How to:** create a clean VM snapshot before a toolchain update; record OS build, installers, publisher signatures and hashes; label approved test interfaces; test restore and network isolation. **Verify:** compare reinstalled tool binaries and configuration manifests. **Risk:** a trusted digital signature identifies a signer under a PKI policy but does not by itself prove that software is non-malicious.

## 41. Operational profiles and validation matrix

| Profile | Core controls | Additional controls | Main trade-off |
|---|---|---|---|
| Everyday privacy laptop | Supported OS, encryption, local standard user, auto-updates, firewall, Defender, protected backups | Browser profile separation, privacy-permission review, hardware MFA | Some service convenience is lost |
| Travel/high-theft-risk | All baseline controls | TPM+PIN where supported, minimal local data, trusted recovery, shutdown policy, tracking and theft response | More frequent pre-boot prompts and recovery discipline |
| Security researcher VM host | All baseline controls | Host/guest isolation, snapshots, strict shared-folder/clipboard policy, vetted tool supply chain | VM management and hardware resource overhead |
| Disposable test VM | Limited data and identities, controlled network | Snapshots, no personal tokens, separate disk/storage | Not a trustworthy permanent vault |

**Before assessment:** verify signed scope, patch level, recovery readiness, firewall exposure, local admin group, encryption protectors, browser/session separation, VM network mode and evidence storage. **After assessment:** verify data-retention policy, remove approved temporary tools/accounts, archive evidence encrypted, revoke temporary credentials and recheck host baseline.

## 42. Windows advanced references

- [Microsoft Windows security](https://learn.microsoft.com/windows/security/)
- [BitLocker overview and planning](https://learn.microsoft.com/windows/security/operating-system-security/data-protection/bitlocker/)
- [BitLocker recovery](https://learn.microsoft.com/en-us/windows/security/operating-system-security/data-protection/bitlocker/recovery-process)
- [Smart App Control](https://learn.microsoft.com/windows/apps/develop/smart-app-control/overview)
- [Defender PowerShell](https://learn.microsoft.com/powershell/module/defender/)
- [Windows Firewall](https://learn.microsoft.com/windows/security/operating-system-security/network-security/windows-firewall/)
- [Windows 11 release lifecycle](https://learn.microsoft.com/windows/release-health/windows11-release-information)
- [Windows 10 end of support](https://learn.microsoft.com/en-us/lifecycle/announcements/windows-10-end-of-support)
- [NIST SP 800-88 media sanitization](https://csrc.nist.gov/pubs/sp/800/88/r1/final)
- [Microsoft Sysinternals](https://learn.microsoft.com/sysinternals/)
- [Tor Browser](https://www.torproject.org/)

**Author**  
Developed by Gresa Hisa (@gresium) — AI & Cybersecurity Engineer | AI & Machine Learning Specialist  
GitHub: https://github.com/gresium
