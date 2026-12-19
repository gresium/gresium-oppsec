# Windows Network Forensics — Where Your PC Has Been

A deep dive into how Windows logs network activity, what each log captures, why evidence disappears, and how to extract and preserve it. Written from a forensic and cybersecurity perspective.

---

## 1. Why This Matters

Every time a Windows machine connects to a network, boots up, shuts down, or a user logs in, the operating system silently writes entries into its event log system. These entries are timestamped, structured records — digital breadcrumbs that document the machine's life: which Wi-Fi networks it joined, when it got an IP address, which user authenticated, and what programs ran.

This matters in several real-world scenarios:

- **Proving physical presence:** You need to show you were at a specific location on a specific date — a school, an office, a client site. If your device connected to that location's network, the log entry is your evidence.
- **Incident response:** A machine was compromised. Investigators need to reconstruct the timeline — when was it online, what networks did it touch, who logged in?
- **Unauthorized access detection:** Someone logged into a workstation at 3 AM on a Sunday. The Security log recorded it.
- **Compliance and auditing:** Regulations (GDPR, HIPAA, SOX) require organizations to track who accessed what and when.
- **Personal OPSEC:** Understanding what traces your own machine leaves helps you manage your digital footprint.

The fundamental problem: **Windows doesn't keep these logs forever.** Each log channel has a maximum file size. Once full, new events silently overwrite the oldest ones. The most useful logs (the ones that name specific Wi-Fi networks) are also the smallest and disappear the fastest. By the time you realize you need a specific entry, it may already be gone.

---

## 2. How Windows Event Logging Works

### 2.1 The Architecture

Windows uses the **Windows Event Log** service (`EventLog`) to manage all system logging. Events are written to `.evtx` files stored in `C:\Windows\System32\winevt\Logs\`. Each log channel (Security, System, Application, and hundreds of operational logs) has its own `.evtx` file.

The key components:

- **Event sources (providers):** Services, drivers, and applications that generate events. For example, the `Microsoft-Windows-WLAN-AutoConfig` provider writes Wi-Fi events, `Microsoft-Windows-Security-Auditing` writes logon events.
- **Event channels (logs):** Named destinations where events land. The main ones are Security, System, Application, and hundreds of `Microsoft-Windows-*` operational logs.
- **Event IDs:** Each type of event has a numeric ID. Event ID 4624 always means "successful logon." Event ID 11001 always means "wireless network association." These IDs are consistent across all Windows installations.
- **Event Viewer (`eventvwr.msc`):** The built-in GUI for browsing logs. Useful for manual inspection but inefficient for bulk extraction.
- **PowerShell (`Get-WinEvent`):** The command-line interface. Far more powerful for filtering, exporting, and automating log analysis.
- **`wevtutil`:** A lightweight CMD tool for querying and managing logs, useful when PowerShell isn't available.

### 2.2 Circular Buffer Model

Each log channel has a configured maximum size (in bytes). When a log reaches its max, Windows uses a **circular buffer** strategy: the oldest events are silently overwritten by new ones. There is no warning, no archive, no notification. The data is simply gone.

This is the core tension of Windows forensics: **the most granular, most useful logs are the smallest and rotate the fastest.** The WLAN log that names your Wi-Fi network? 1 MB by default — a few days of history. The Security log that records every logon? 20-128 MB — potentially months. But the Security log doesn't name Wi-Fi networks.

### 2.3 Timestamps and Time Zones

All Windows event log timestamps are stored in **UTC** internally. When displayed in Event Viewer, they're converted to the local time zone of the machine viewing them. When exported via PowerShell's `Get-WinEvent`, the `TimeCreated` property returns a `DateTime` object in the local time zone.

This matters for forensics: if you're correlating logs from multiple machines or comparing with server-side logs (which are often in UTC), you need to account for the offset. Switzerland is UTC+1 (CET) or UTC+2 (CEST during summer).

```powershell
# See event time in both local and UTC
Get-WinEvent -LogName Security -MaxEvents 1 | Select-Object TimeCreated, @{N='UTC';E={$_.TimeCreated.ToUniversalTime()}}
```

---

## 3. The Log Hierarchy — Layer by Layer

Windows stores network-related events across several log channels. Each captures a different layer of the connection process. Think of it as an onion: the outer layers are the most specific (they name the network) but the thinnest (they rotate fastest). The inner layers last longer but contain less identifying information.

### Layer 1: WLAN AutoConfig — The Wi-Fi Connection Log

**Log path:** `Microsoft-Windows-WLAN-AutoConfig/Operational`  
**File location:** `C:\Windows\System32\winevt\Logs\Microsoft-Windows-WLAN-AutoConfig%4Operational.evtx`  
**Default size:** 1 MB  
**Typical retention:** Days to weeks

#### What it captures

This log records the full lifecycle of every Wi-Fi connection:

1. **Scanning:** The adapter scans for available networks
2. **Association:** The adapter associates with a specific SSID (network name)
3. **Authentication:** 802.1X/WPA/WPA2/WPA3 authentication begins
4. **Connection success/failure:** Final result with the SSID name
5. **Disconnection:** When and why the connection ended (user action, signal loss, roaming)

#### Key Event IDs

| Event ID | Meaning |
|----------|---------|
| 8000 | Successfully connected to wireless network |
| 8001 | Successfully connected (with profile details) |
| 8002 | Failed to connect |
| 8003 | Disconnected from wireless network |
| 8004 | Wireless security authentication started |
| 8005 | Wireless security authentication succeeded |
| 8006 | Wireless security authentication failed |
| 11000 | Wireless network association started |
| 11001 | Wireless network association succeeded |
| 11002 | Wireless network association failed |
| 11004 | Wireless 802.1X authentication started |
| 11005 | Wireless 802.1X authentication succeeded |
| 11006 | Wireless 802.1X authentication failed |
| 11010 | Wireless network connection started |

#### Why it's the most valuable

This is the **only Windows log that consistently names the specific SSID** you connected to. An entry saying you connected to "Benedict Education Group" at 08:15 on November 24th directly ties your device to that physical location's Wi-Fi infrastructure at that specific time.

#### Why it disappears

At 1 MB default, this log holds roughly 500-2000 events depending on message size. A machine that connects and disconnects daily generates 10-30 WLAN events per day. That means roughly 2-8 weeks of history before rotation — but on a machine that roams between networks frequently, it can be as little as a few days.

#### Commands

```powershell
# All WLAN events
Get-WinEvent -LogName Microsoft-Windows-WLAN-AutoConfig/Operational

# Filter by SSID
Get-WinEvent -LogName Microsoft-Windows-WLAN-AutoConfig/Operational | Where-Object {$_.Message -match "NETWORK_NAME"}

# Only successful connections
Get-WinEvent -LogName Microsoft-Windows-WLAN-AutoConfig/Operational | Where-Object {$_.Id -eq 8001}

# Export filtered results as HTML
Get-WinEvent -LogName Microsoft-Windows-WLAN-AutoConfig/Operational | Where-Object {$_.Message -match "NETWORK_NAME"} | Select-Object TimeCreated, Id, Message | ConvertTo-Html -Title "WLAN Filter" | Out-File ~\Desktop\wlan-filtered.html

# Check current log size and max
wevtutil gl Microsoft-Windows-WLAN-AutoConfig/Operational
```

#### How to increase the log size (preventive)

```powershell
# Increase to 10 MB (10x default)
wevtutil sl Microsoft-Windows-WLAN-AutoConfig/Operational /ms:10485760

# Increase to 50 MB (months of retention)
wevtutil sl Microsoft-Windows-WLAN-AutoConfig/Operational /ms:52428800
```

---

### Layer 2: Network Profile — Network Identification

**Log path:** `Microsoft-Windows-NetworkProfile/Operational`  
**Default size:** 1 MB  
**Typical retention:** Days to weeks

#### What it captures

After a network connection is established (at any layer — Wi-Fi, Ethernet, VPN), Windows identifies the network and assigns it a category:

- **Domain:** The machine detected a domain controller → it's on the corporate/school network
- **Private:** The user marked this as a trusted home/work network
- **Public:** Default for unknown networks → more restrictive firewall rules

The log records the network name, category assignment, and any changes.

#### Why it matters

This log also contains the **network name** and can serve as a backup to the WLAN log. It generates fewer events (one per connection rather than multiple per connection lifecycle), so it sometimes retains data slightly longer. The category can also be useful: if the machine identified a "Domain" network, it was likely on the organization's managed network with a domain controller present.

#### Commands

```powershell
Get-WinEvent -LogName Microsoft-Windows-NetworkProfile/Operational

# Filter by network name
Get-WinEvent -LogName Microsoft-Windows-NetworkProfile/Operational | Where-Object {$_.Message -match "NETWORK_NAME"}

# Export
Get-WinEvent -LogName Microsoft-Windows-NetworkProfile/Operational | Where-Object {$_.Message -match "NETWORK_NAME"} | Select-Object TimeCreated, Message | ConvertTo-Html -Title "Network Profile" | Out-File ~\Desktop\netzwerk.html
```

---

### Layer 3: DHCP Client — IP Address Assignment

**Log path:** System log, provider `Microsoft-Windows-Dhcp-Client`  
**Default size:** 20 MB (shared with all System events)  
**Typical retention:** Weeks to months

#### What it captures

When a device connects to a network, it typically requests an IP address via DHCP (Dynamic Host Configuration Protocol). The DHCP client on the Windows machine logs:

- **Lease acquisition:** "I received IP address 10.0.1.42 from DHCP server 10.0.1.1 for a lease of 8 hours"
- **Lease renewal:** Periodic renewals while connected
- **Lease expiration:** When the lease wasn't renewed
- **Service start/stop:** When the DHCP client service started (boot) or stopped (shutdown)
- **Errors:** Failed to obtain an address, duplicate IP detected, etc.

#### Key Event IDs (DHCP Client)

| Event ID | Meaning |
|----------|---------|
| 50001 | DHCP client service started |
| 50002 | DHCP client service stopped |
| 50003 | DHCP client obtained an IP address |
| 50006 | DHCP client lease expired |
| 1001 | IP address lease obtained (older format) |
| 1002 | IP address lease renewed |
| 1005 | DHCP lease of IP expired |
| 1006 | IP address lease attempt failed |

#### The critical limitation

DHCP events **do not record the SSID/network name.** They record IP addresses, DHCP server addresses, and lease durations. This tells you the machine was on *a* network and communicating, but not *which* Wi-Fi network specifically.

However, if you know the IP range of the target network (e.g., the school uses 10.20.30.x), and the DHCP log shows your machine received an IP in that range, it's circumstantial evidence of being on that network.

#### Why it lasts longer

DHCP events are written to the **System log**, which has a 20 MB default size and is shared with hundreds of other system events (driver loads, service starts, hardware changes). Because the System log is much larger than the WLAN log, DHCP entries typically survive for weeks to months.

#### Commands

```powershell
# All DHCP events
Get-WinEvent -LogName System | Where-Object {$_.ProviderName -match "Dhcp"}

# DHCP events on a specific date
Get-WinEvent -LogName System | Where-Object {$_.ProviderName -match "Dhcp" -and $_.TimeCreated.Date -eq "2026-11-24"}

# Export
Get-WinEvent -LogName System | Where-Object {$_.ProviderName -match "Dhcp"} | Select-Object TimeCreated, Id, Message | ConvertTo-Html -Title "DHCP Events" | Out-File ~\Desktop\dhcp.html
```

---

### Layer 4: Security Log — Authentication Events

**Log path:** Security  
**File location:** `C:\Windows\System32\winevt\Logs\Security.evtx`  
**Default size:** 20-128 MB (varies by Windows edition and configuration)  
**Typical retention:** Weeks to months (sometimes up to a year on quiet machines)

#### What it captures

The Security log is Windows' primary audit trail. It records every authentication event on the machine:

- **Interactive logon (Type 2):** Someone sat down and typed a password or PIN
- **Network logon (Type 3):** A remote machine accessed a shared resource
- **Batch logon (Type 4):** A scheduled task ran under a user account
- **Service logon (Type 5):** A Windows service started under a service account
- **Unlock (Type 7):** Someone unlocked a locked workstation
- **RemoteInteractive (Type 10):** Remote Desktop session
- **CachedInteractive (Type 11):** Logon using cached domain credentials (offline)

#### Key Event IDs — Detailed

**Event ID 4624 — Successful Logon**

This is the most important event for proving machine usage. Each 4624 event contains:

- `TimeCreated`: Exact timestamp
- `TargetUserName`: Which user account logged in
- `TargetDomainName`: Domain or machine name
- `LogonType`: How they logged in (see types above)
- `IpAddress`: Source IP for network logons (may be `-` or `127.0.0.1` for local)
- `WorkstationName`: Name of the source machine
- `LogonProcessName`: Which process handled the authentication (e.g., `User32` for interactive, `NtLmSsp` for network)
- `AuthenticationPackageName`: Which protocol (Kerberos, NTLM, Negotiate)

**Event ID 4625 — Failed Logon**

Same fields as 4624 plus:
- `FailureReason`: Why it failed
- `Status` and `SubStatus`: Hex error codes identifying the specific failure (wrong password, account locked, expired, etc.)

Common SubStatus codes:
| SubStatus | Meaning |
|-----------|---------|
| 0xC000006A | Wrong password |
| 0xC0000064 | Account doesn't exist |
| 0xC0000234 | Account locked out |
| 0xC0000072 | Account disabled |
| 0xC0000071 | Password expired |
| 0xC000006F | Outside allowed logon hours |

**Event ID 4634 / 4647 — Logoff**

Records when a session ended. 4634 is system-triggered logoff, 4647 is user-initiated.

**Event ID 4648 — Logon with Explicit Credentials**

Occurs when a user provides credentials different from their current session — running a program as a different user, mapping a network drive with alternate credentials, etc. Contains both the current user and the target credentials.

**Event ID 4672 — Special Privileges Assigned**

Logged when an admin account logs in. The event lists which privileges were granted (SeDebugPrivilege, SeBackupPrivilege, etc.).

#### Why it's the longest-lasting

The Security log is typically the largest event log on a Windows machine. On domain-joined machines (like school or corporate PCs), it's often configured to 128 MB or more. It generates events steadily but not overwhelmingly (a machine used by one person generates maybe 50-200 security events per day), so retention of months is common.

#### The limitation for location proof

The Security log **does not record which Wi-Fi network** the machine was on. It proves the machine was powered on and a user authenticated, but not where the machine physically was. On a laptop that travels, a logon could have happened anywhere. On a **fixed desktop or a school PC that never leaves the building**, a logon timestamp is effectively proof of presence at that location.

#### Commands

```powershell
# All successful logons
Get-WinEvent -FilterHashtable @{LogName='Security'; Id=4624}

# Logons on a specific date
Get-WinEvent -FilterHashtable @{LogName='Security'; Id=4624; StartTime="2026-11-24"; EndTime="2026-11-25"}

# Only interactive logons (someone physically at the machine)
Get-WinEvent -FilterHashtable @{LogName='Security'; Id=4624} | Where-Object {$_.Message -match "Logon Type:\s+2"}

# Failed logon attempts
Get-WinEvent -FilterHashtable @{LogName='Security'; Id=4625}

# Export logons as HTML
Get-WinEvent -FilterHashtable @{LogName='Security'; Id=4624} -MaxEvents 5000 | Select-Object TimeCreated, Message | ConvertTo-Html -Title "Logon Events" | Out-File ~\Desktop\logons.html

# Check Security log size
wevtutil gl Security
```

---

### Layer 5: Filesystem Artifacts — When All Logs Are Gone

When event logs have rotated past your target date, the filesystem itself may still hold evidence that the machine was in use.

#### 5.1 Prefetch Files

**Location:** `C:\Windows\Prefetch\`

Windows Prefetch is a performance optimization: when a program runs, Windows creates a `.pf` file that maps out which files the program needs to load, so subsequent launches are faster. Each `.pf` file has a **last-modified timestamp** that shows when that program was last run.

The Prefetch folder holds up to **1024 entries** (Windows 10/11). Since most machines run fewer than 1024 unique executables over several months, Prefetch often retains data for a long time.

Limitations:
- Prefetch can be disabled (rare on client machines, common on SSDs in older Windows versions, but enabled by default on Windows 10/11)
- Shows which programs ran, not which network was connected
- Timestamps only show the last run, not every run

```powershell
# Programs that ran on a specific date
Get-ChildItem C:\Windows\Prefetch | Where-Object {$_.LastWriteTime.Date -eq "2026-11-24"} | Select-Object Name, LastWriteTime | Sort-Object LastWriteTime

# Export
Get-ChildItem C:\Windows\Prefetch | Where-Object {$_.LastWriteTime.Date -eq "2026-11-24"} | Select-Object Name, LastWriteTime | ConvertTo-Html -Title "Prefetch 24 Nov" | Out-File ~\Desktop\prefetch.html
```

#### 5.2 Recent Files (Jump Lists / LNK files)

**Location:** `%APPDATA%\Microsoft\Windows\Recent\`

Every time a user opens a document, Windows creates a shortcut (`.lnk` file) in the Recent folder. These shortcuts have creation and modification timestamps.

```powershell
# Recent files from a specific date
Get-ChildItem ~\AppData\Roaming\Microsoft\Windows\Recent | Where-Object {$_.LastWriteTime.Date -eq "2026-11-24"} | Select-Object Name, LastWriteTime
```

#### 5.3 File System Timestamps ($MFT)

Every file on an NTFS volume has four timestamps in its Master File Table ($MFT) entry:

- **Created:** When the file was first created
- **Modified:** When the file content was last written
- **Accessed:** When the file was last read (often disabled for performance)
- **Entry Modified:** When the MFT record itself was last changed (metadata change)

If documents were created or modified on your target date, those timestamps survive indefinitely (until the file is deleted or the timestamp is intentionally altered).

```powershell
# All files modified on a specific date in the user profile
Get-ChildItem ~ -Recurse -ErrorAction SilentlyContinue | Where-Object {$_.LastWriteTime.Date -eq "2026-11-24"} | Select-Object FullName, LastWriteTime, Length | Sort-Object LastWriteTime

# Same but for the entire C: drive (slow, requires admin)
Get-ChildItem C:\ -Recurse -ErrorAction SilentlyContinue | Where-Object {$_.LastWriteTime.Date -eq "2026-11-24"} | Select-Object FullName, LastWriteTime | Out-File ~\Desktop\files-24nov.txt
```

#### 5.4 Windows Timeline / Activity History

**Location:** `%LocalAppData%\ConnectedDevicesPlatform\`

Windows 10/11 tracks user activities (apps opened, documents viewed, websites visited) in a SQLite database. This can survive for months. Requires specialized tools to read (e.g., `WxTCmd` from Eric Zimmerman's tools, or manual SQLite queries).

#### 5.5 Browser History

Browser history is stored in SQLite databases by each browser:

- **Chrome:** `%LocalAppData%\Google\Chrome\User Data\Default\History`
- **Edge:** `%LocalAppData%\Microsoft\Edge\User Data\Default\History`
- **Firefox:** `%AppData%\Mozilla\Firefox\Profiles\<profile>\places.sqlite`

Each entry has a precise timestamp. Browsing activity on your target date proves the machine was in use at those times.

```powershell
# Quick check: does Chrome history exist?
Test-Path "$env:LOCALAPPDATA\Google\Chrome\User Data\Default\History"
```

#### 5.6 Shellbags

Windows stores folder view preferences (window position, sort order, view type) in the registry every time you open a folder in Explorer. These registry entries include timestamps. Shellbags persist even after the folder is deleted, making them valuable for forensic timeline reconstruction. Reading them requires tools like `ShellBagsExplorer` or registry parsing.

**Registry locations:**
- `HKCU\Software\Microsoft\Windows\Shell\BagMRU`
- `HKCU\Software\Microsoft\Windows\Shell\Bags`
- `HKCU\Software\Classes\Local Settings\Software\Microsoft\Windows\Shell\BagMRU`

---

## 4. Log Retention — Why Data Disappears

### Default Log Sizes

| Log Channel | Default Max Size | Events per Day (typical) | Approximate Retention |
|-------------|-----------------|--------------------------|----------------------|
| WLAN AutoConfig | 1 MB | 10-30 | 1-4 weeks |
| NetworkProfile | 1 MB | 2-5 | 2-8 weeks |
| System (incl. DHCP) | 20 MB | 100-500 | 1-3 months |
| Security | 20-128 MB | 50-200 | 1-6 months |
| Prefetch folder | 1024 files max | 10-50 unique apps | 3-12 months |
| Browser history | Unlimited* | Varies | Months to years |

*Browser history grows until the user or browser clears it.

### The Irony

The most forensically valuable log (WLAN AutoConfig — it names the network) has the smallest default allocation and the shortest retention. The least specific log (Security — it only shows "someone logged in") lasts the longest. This is because Microsoft designed these logs for real-time monitoring and troubleshooting, not for forensic evidence preservation.

### How to Increase Log Sizes

```powershell
# Check current size of any log
wevtutil gl <LogName>

# Set new maximum size (in bytes)
wevtutil sl <LogName> /ms:<SizeInBytes>

# Recommended sizes for forensic retention:
wevtutil sl Microsoft-Windows-WLAN-AutoConfig/Operational /ms:52428800   # 50 MB
wevtutil sl Microsoft-Windows-NetworkProfile/Operational /ms:10485760    # 10 MB
wevtutil sl Security /ms:268435456                                       # 256 MB
wevtutil sl System /ms:104857600                                         # 100 MB
```

### Automated Log Backup

For critical logs, you can set up a scheduled task to periodically export and archive:

```powershell
# Export current WLAN log to timestamped file
$date = Get-Date -Format "yyyy-MM-dd"
wevtutil epl Microsoft-Windows-WLAN-AutoConfig/Operational "C:\LogArchive\WLAN-$date.evtx"
```

---

## 5. When Local Logs Fail — External Sources

If the target date has already been overwritten locally, the data may still exist in external systems.

### 5.1 Network Infrastructure Logs (Best Source)

The network itself keeps records. Wi-Fi access points, RADIUS/NPS servers, and enterprise DHCP servers log which devices connected, authenticated, and received IP addresses — with MAC addresses, timestamps, and usernames.

**What to ask the IT admin for:**
- RADIUS/NPS authentication logs for your device's MAC address or username on the target date
- DHCP server lease history for your device's MAC address
- Wi-Fi controller connection logs (Cisco WLC, Aruba, UniFi, etc.)

These server-side logs are often retained for months or years and are considered authoritative evidence since they're controlled by the organization, not the end user.

### 5.2 Mobile Device Location History

If your phone was with you:

- **iPhone:** Settings → Privacy & Security → Location Services → System Services → Significant Locations
  - Shows locations with dates and times, stored locally on the device
  - Encrypted and requires device passcode to view

- **Google Maps Timeline:** [timeline.google.com](https://timeline.google.com)
  - Requires Location History to have been enabled
  - Shows a map with your movements for any given day

- **Apple Maps:** No equivalent web timeline, but significant locations on the device serve a similar purpose

### 5.3 Cloud Service Logs

If you used cloud services while at the location:

- **Microsoft 365 / Azure AD:** Sign-in logs show IP address, location (geo-IP), device, and timestamp. Admins can pull these from the Azure portal.
- **Google Workspace:** Login activity under myaccount.google.com → Security → Recent security activity
- **Any web app with login history:** GitHub, Slack, Teams — most SaaS platforms log sign-in events

### 5.4 Active Directory / RADIUS Authentication Logs

For enterprise networks using 802.1X authentication (common in schools and corporations):

The **NPS (Network Policy Server)** or **RADIUS server** logs every authentication attempt. These logs contain:
- Timestamp
- Username
- MAC address of the connecting device
- SSID (network name)
- Authentication result (accept/reject)
- NAS identifier (which access point)

This is the **gold standard** for proving network presence. It's server-side, tamper-resistant, and contains both the network name and the user identity.

### 5.5 Browser History (External Verification)

Websites you visited may also have server-side logs showing your IP address and access time. Combined with knowing the IP range of the school network, this creates another chain of evidence.

---

## 6. Building a Strong Evidence Package

When you need to prove you were at a location on a specific date, combine multiple sources for the strongest case:

### Tier 1 — Direct Evidence (proves network + time)
- WLAN AutoConfig log entry showing SSID connection
- RADIUS/NPS server log showing your authentication
- Network controller log showing your device's MAC address

### Tier 2 — Strong Circumstantial Evidence
- Security log showing interactive logon on a machine that doesn't leave the location
- DHCP log showing IP assignment from the location's subnet
- Cloud service sign-in from an IP in the location's range

### Tier 3 — Supporting Evidence
- Prefetch files showing program execution on the date
- Files created/modified on the date
- Browser history showing activity during school/work hours
- Mobile location history showing you at the address
- Recent files list showing documents opened

### Presentation

Export all evidence as PDF:
1. Run the PowerShell commands to generate HTML files
2. Open each HTML in a browser
3. Ctrl+P → Save as PDF
4. Combine into a single document with dates highlighted

---

## 7. Preventive Measures — Don't Lose This Data Again

### Increase log sizes now

```powershell
# Run once as admin — survives reboots
wevtutil sl Microsoft-Windows-WLAN-AutoConfig/Operational /ms:52428800
wevtutil sl Microsoft-Windows-NetworkProfile/Operational /ms:10485760
wevtutil sl Security /ms:268435456
wevtutil sl System /ms:104857600
```

### Enable Windows Firewall logging

```powershell
# Log successful connections
netsh advfirewall set allprofiles logging allowedconnections enable
netsh advfirewall set allprofiles logging droppedconnections enable
netsh advfirewall set allprofiles logging maxfilesize 32767
```

Log file: `C:\Windows\System32\LogFiles\Firewall\pfirewall.log`

This creates a separate text-based log of all network connections with timestamps, source/destination IPs and ports. It doesn't rotate the same way as event logs and can grow much larger.

### Scheduled log export

Create a weekly backup of critical logs:

```powershell
# Save as a .ps1 script and schedule via Task Scheduler
$date = Get-Date -Format "yyyy-MM-dd"
$path = "C:\LogArchive"
if (!(Test-Path $path)) { New-Item -Path $path -ItemType Directory }
wevtutil epl Microsoft-Windows-WLAN-AutoConfig/Operational "$path\WLAN-$date.evtx"
wevtutil epl Microsoft-Windows-NetworkProfile/Operational "$path\NetProfile-$date.evtx"
wevtutil epl Security "$path\Security-$date.evtx"
```

---

## 8. How to Open These Tools

Windows has multiple ways to open every tool. If one method is blocked or the address bar in Explorer doesn't accept typed paths, use an alternative.

### Opening PowerShell (Admin)

| Method | Steps |
|--------|-------|
| Start menu | Click Start → type `powershell` → right-click "Windows PowerShell" → "Run as administrator" |
| Win+X menu | Press `Win+X` → click "Windows PowerShell (Admin)" or "Terminal (Admin)" |
| Task Manager | Ctrl+Shift+Esc → File → Run new task → type `powershell` → check "Create this task with administrative privileges" → OK |
| CMD escalation | Open any CMD → type `powershell` to switch (not admin, but works for read-only queries) |

### Opening Event Viewer

| Method | Steps |
|--------|-------|
| Start menu | Click Start → type `event` → click "Event Viewer" |
| Run dialog | Press `Win+R` → type `eventvwr.msc` → Enter |
| CMD/PowerShell | Type `eventvwr.msc` and press Enter |
| Control Panel | Control Panel → Administrative Tools → Event Viewer |
| Computer Management | Right-click Start → Computer Management → expand "Event Viewer" in the left panel |

### Opening the .evtx log files directly

If you want to browse the raw log files in Explorer:

1. Open Explorer (Win+E)
2. Click in the address bar and paste: `C:\Windows\System32\winevt\Logs`
3. Find the `.evtx` file you want (e.g., `Microsoft-Windows-WLAN-AutoConfig%4Operational.evtx`)
4. Double-click it → it opens in Event Viewer

**If the Explorer address bar doesn't accept typed paths:**

1. Press `Win+R` (Run dialog)
2. Paste the path there: `C:\Windows\System32\winevt\Logs`
3. Press Enter — Explorer opens at that location

Or via CMD/PowerShell:
```powershell
explorer "C:\Windows\System32\winevt\Logs"
```

### Opening exported HTML/TXT files

After running any export command, the files land on the Desktop. To open them:

| Method | Steps |
|--------|-------|
| PowerShell | `start ~\Desktop\filename.html` |
| Run dialog | Win+R → type the full path → Enter |
| Explorer | Navigate to Desktop → double-click the file |
| CMD | `start %USERPROFILE%\Desktop\filename.html` |

If the file doesn't appear on the Desktop:
1. The command may have failed silently — re-run it and watch for red error text
2. The `~` shortcut may not resolve — use the full path instead:
```powershell
$env:USERPROFILE + "\Desktop"    # Shows the actual path
```
3. Try exporting to `C:\temp\` instead:
```powershell
New-Item -Path C:\temp -ItemType Directory -Force
# Then change Out-File path to C:\temp\output.html
```

### Opening the WLAN Report

The built-in `netsh wlan show wlanreport` saves to a system folder. To open it:

| Method | Steps |
|--------|-------|
| PowerShell | `start C:\ProgramData\Microsoft\Windows\WlanReport\wlan-report-latest.html` |
| Run dialog | Win+R → paste `C:\ProgramData\Microsoft\Windows\WlanReport\wlan-report-latest.html` → Enter |
| Explorer | Paste `C:\ProgramData\Microsoft\Windows\WlanReport` in the address bar |
| CMD | `start C:\ProgramData\Microsoft\Windows\WlanReport\wlan-report-latest.html` |

**Note:** `C:\ProgramData` is a hidden folder. If you navigate manually in Explorer, you won't see it unless you enable "Show hidden files" (View tab → check "Hidden items"). Using the address bar or Run dialog bypasses this.

---

## 9. Tools Reference

### Built-in Windows tools

| Tool | Purpose |
|------|---------|
| `eventvwr.msc` | GUI log viewer |
| `Get-WinEvent` | PowerShell log query (most powerful) |
| `wevtutil` | CMD log query and management |
| `netsh wlan show wlanreport` | Built-in Wi-Fi HTML report (3 days) |
| `netsh wlan show profiles` | List saved Wi-Fi networks |
| `ipconfig /all` | Current network config |

### Export patterns

```powershell
# As HTML (best for printing/PDF)
<events> | Select-Object TimeCreated, Id, Message | ConvertTo-Html -Title "TITLE" | Out-File ~\Desktop\output.html
start ~\Desktop\output.html

# As plain text
<events> | Select-Object TimeCreated, Message | Out-File ~\Desktop\output.txt

# As CSV (for Excel/analysis)
<events> | Select-Object TimeCreated, Id, LevelDisplayName, Message | Export-Csv ~\Desktop\output.csv -NoTypeInformation

# As native .evtx (can be opened in Event Viewer on any Windows machine)
wevtutil epl <LogName> ~\Desktop\output.evtx
```

### CMD alternatives (when PowerShell is unavailable)

```cmd
:: Export WLAN events as text
wevtutil qe Microsoft-Windows-WLAN-AutoConfig/Operational /f:text > %USERPROFILE%\Desktop\wlan.txt

:: Export network profile events
wevtutil qe Microsoft-Windows-NetworkProfile/Operational /f:text > %USERPROFILE%\Desktop\netz.txt

:: Export security logon events
wevtutil qe Security /q:"*[System[EventID=4624]]" /f:text > %USERPROFILE%\Desktop\logon.txt

:: Export with date filter (XML query)
wevtutil qe Security /q:"*[System[EventID=4624 and TimeCreated[@SystemTime>='2026-11-24T00:00:00Z' and @SystemTime<='2026-11-25T00:00:00Z']]]" /f:text > %USERPROFILE%\Desktop\logon-24nov.txt
```

---

## 10. Key Takeaways

1. **The most specific evidence (SSID name) lives in the smallest, fastest-rotating log.** By the time you need it, it may already be gone.

2. **Layer your evidence.** No single source tells the whole story. Combine WLAN logs + Security logs + DHCP + file timestamps + mobile location for the strongest case.

3. **The network knows more than your laptop.** Server-side logs (RADIUS, DHCP server, Wi-Fi controller) retain data much longer and are considered more authoritative. When local logs fail, ask the network admin.

4. **Prevention beats recovery.** Increase log sizes now. Set up automated exports. The 30 seconds it takes to run the `wevtutil sl` commands can save you hours of forensic work later.

5. **Timestamps are everything.** Always note whether times are local or UTC. When presenting evidence, state the timezone explicitly.

6. **Export early, export often.** Logs don't wait for you. If you find something relevant, export it immediately — as PDF, HTML, and `.evtx` — because tomorrow it might be overwritten.

---

<div align="center">

**Author / Gresa Hisa**

</div>
