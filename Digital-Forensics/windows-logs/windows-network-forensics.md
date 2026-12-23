# Windows Network Forensics — Where Your PC Has Been

## Why This Matters

Every time a Windows machine connects to a network, boots up, or a user logs in, the OS writes event logs. These logs are digital breadcrumbs: they record which Wi-Fi networks the device joined, when it received an IP address, and when a user authenticated. In practice this means your laptop carries a partial record of everywhere it's been — useful for proving you were at a location, investigating unauthorized access, or auditing your own network history.

The catch: Windows doesn't keep these logs forever. Each log channel has a maximum size, and once full, the oldest entries get overwritten. How far back you can look depends on the log type, how busy the system is, and whether anyone increased the default sizes.

---

## The Log Hierarchy

Windows stores network-related events across several log channels. Each one captures a different layer of the connection process, and they rotate at different rates.

### Layer 1: WLAN AutoConfig (Wi-Fi connections)

**What it records:** Which Wi-Fi SSID the adapter connected to and disconnected from, authentication success/failure, signal quality issues.

**Why it's valuable:** This is the only log that names the specific Wi-Fi network (e.g. "Benedict Education Group", "eduroam", "Starbucks WiFi"). It directly ties your device to a physical location's network.

**The problem:** This log is small by default (1 MB) and rotates fast — often only days to weeks of history. On a busy machine connecting/disconnecting frequently, entries from a month ago are likely gone.

**Log path:** `Microsoft-Windows-WLAN-AutoConfig/Operational`

```powershell
# View all WLAN events
Get-WinEvent -LogName Microsoft-Windows-WLAN-AutoConfig/Operational

# Filter by network name
Get-WinEvent -LogName Microsoft-Windows-WLAN-AutoConfig/Operational | Where-Object {$_.Message -match "NETWORK_NAME"}
```

### Layer 2: Network Profile

**What it records:** When the system identified a connected network and assigned it a profile (Domain, Private, Public). Contains the network name.

**Why it's valuable:** Also names the network, and sometimes retains data slightly longer than the WLAN log since it generates fewer events.

**Log path:** `Microsoft-Windows-NetworkProfile/Operational`

```powershell
Get-WinEvent -LogName Microsoft-Windows-NetworkProfile/Operational | Where-Object {$_.Message -match "NETWORK_NAME"}
```

### Layer 3: DHCP Client (IP address assignment)

**What it records:** When the machine requested and received an IP address via DHCP, lease renewals, and lease expirations.

**Why it's valuable:** Goes back further than WLAN logs since it lives in the larger System log. Shows the machine was on a network and communicating.

**The limitation:** Does not record the SSID/network name. It shows IP activity but not which Wi-Fi you were on. Useful as corroborating evidence (the machine was active at this time) but not as standalone proof of location.

**Log path:** System log, source `Dhcp-Client`

```powershell
Get-WinEvent -LogName System | Where-Object {$_.ProviderName -match "Dhcp"}
```

### Layer 4: Security Log (Logon Events)

**What it records:** Every user authentication — interactive logon, network logon, unlock, service logon. Includes timestamp, account name, logon type, and sometimes source IP.

**Why it's valuable:** The Security log is usually the largest and retains data the longest — often months. On a school or work PC that only gets used on-site, a logon event on a specific date proves the machine was booted and someone authenticated that day.

**Key Event IDs:**
- **4624** — Successful logon
- **4625** — Failed logon attempt
- **4634** — Logoff
- **4648** — Logon with explicit credentials

**The limitation:** Doesn't name the Wi-Fi network. Proves the machine was used, not where it was.

```powershell
# Logons on a specific date
Get-WinEvent -FilterHashtable @{LogName='Security'; Id=4624; StartTime="2026-11-24"; EndTime="2026-11-25"}
```

### Layer 5: Filesystem Artifacts

When all event logs have rotated, the filesystem itself still holds traces.

**Prefetch files** (`C:\Windows\Prefetch`): Windows records which executables ran and when. If prefetch files were last written on a specific date, the machine was in use.

**Recent files** (`%APPDATA%\Microsoft\Windows\Recent`): Shortcuts to recently opened documents, timestamped.

**File metadata**: Any file created or modified on the target date proves the machine was active.

```powershell
# Prefetch activity on a specific date
Get-ChildItem C:\Windows\Prefetch | Where-Object {$_.LastWriteTime.Date -eq "2026-11-24"}

# Files modified on a specific date (user profile)
Get-ChildItem ~ -Recurse -ErrorAction SilentlyContinue | Where-Object {$_.LastWriteTime.Date -eq "2026-11-24"}

# Recent file shortcuts
Get-ChildItem ~\AppData\Roaming\Microsoft\Windows\Recent | Where-Object {$_.LastWriteTime.Date -eq "2026-11-24"}
```

---

## Log Retention — Why Data Disappears

Windows event logs are circular buffers with a maximum size. Once full, new events overwrite the oldest ones.

| Log | Default Max Size | Typical Retention |
|-----|-----------------|-------------------|
| WLAN AutoConfig | 1 MB | Days to weeks |
| NetworkProfile | 1 MB | Days to weeks |
| System (DHCP) | 20 MB | Weeks to months |
| Security | 20-128 MB | Weeks to months |
| Prefetch | 1024 files | Months |

The WLAN log is the most useful but disappears the fastest. The Security log is the least specific but lasts the longest.

### How to increase log sizes (proactive)

```powershell
# Increase WLAN log to 10 MB (requires Admin)
wevtutil sl Microsoft-Windows-WLAN-AutoConfig/Operational /ms:10485760

# Increase Security log to 256 MB
wevtutil sl Security /ms:268435456
```

This doesn't recover lost data, but prevents future loss.

---

## When Local Logs Fail

If the target date has already been overwritten locally, the data may still exist elsewhere:

1. **Network infrastructure logs** — Wi-Fi access points, RADIUS servers, and DHCP servers on the network side keep their own records of which devices connected. A school or company IT admin can pull these.

2. **Mobile device location history** — If your phone was also on the same network, check:
   - iPhone: Settings → Privacy → Location Services → System Services → Significant Locations
   - Android/Google: timeline.google.com
   - Both show where you were and when.

3. **Browser history** — Timestamps on browsing activity prove device usage at specific times.

4. **Cloud service logs** — Microsoft 365, Google Workspace, and similar platforms log sign-ins with IP addresses and timestamps.

5. **Active Directory / RADIUS logs** — If the network uses enterprise authentication (802.1X), the authentication server logs every device that connected, with MAC address and timestamp. This is the gold standard for proof.

---

## Export Commands Reference

All commands require **PowerShell (Admin)**.

### Export as HTML (viewable in browser, printable as PDF)
```powershell
<EVENTS> | Select-Object TimeCreated, Message | ConvertTo-Html -Title "TITLE" | Out-File ~\Desktop\output.html
start ~\Desktop\output.html
```

### Export as plain text
```powershell
<EVENTS> | Select-Object TimeCreated, Message | Out-File ~\Desktop\output.txt
```

### CMD alternative (wevtutil)
```cmd
wevtutil qe <LOG_NAME> /f:text > %USERPROFILE%\Desktop\output.txt
```

### Built-in WLAN report (graphical, last 3 days)
```powershell
netsh wlan show wlanreport
start C:\ProgramData\Microsoft\Windows\WlanReport\wlan-report-latest.html
```

---

## Key Takeaways

- The most specific evidence (SSID name) lives in the smallest, fastest-rotating log
- Plan ahead: increase log sizes before you need the data
- When local logs are gone, the network infrastructure is your best source
- Layer your evidence: combine logon times + DHCP activity + file timestamps for a stronger case
- Always export and save logs as PDF/HTML when you find what you need — they won't be there forever

---

<div align="center">

**Author | Gresa Hisa**

</div>
