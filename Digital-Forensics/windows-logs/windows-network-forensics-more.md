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

Windows uses the **Windows Event Log** service (`EventLog`) to manage all system logging. This service has been the backbone of Windows logging since Vista/Server 2008, replacing the older Event Logging API. Events are written to `.evtx` files (a structured binary XML format) stored in `C:\Windows\System32\winevt\Logs\`. Each log channel has its own `.evtx` file.

The key components:

- **Event sources (providers):** Services, drivers, and applications that generate events. Each provider registers with the Event Log service and is identified by a GUID. For example:
  - `Microsoft-Windows-WLAN-AutoConfig` (GUID: `{9580D7DD-0379-4658-9870-D5BE7D52D6DE}`) writes Wi-Fi events
  - `Microsoft-Windows-Security-Auditing` writes logon events
  - `Microsoft-Windows-Dhcp-Client` writes DHCP lease events
  - `Microsoft-Windows-NetworkProfile` writes network identification events
  - `Microsoft-Windows-Kernel-Power` writes shutdown/boot events

- **Event channels (logs):** Named destinations where events land. They come in four types:
  - **Admin:** Important events for end users and administrators (errors, warnings)
  - **Operational:** Detailed events for diagnosing problems — this is where most forensic data lives
  - **Analytic:** High-volume tracing events (disabled by default, must be enabled explicitly)
  - **Debug:** Developer-level tracing (disabled by default)

  The main channels are Security, System, Application, and hundreds of `Microsoft-Windows-*/Operational` logs.

- **Event IDs:** Each type of event has a numeric ID. Event ID 4624 always means "successful logon." Event ID 11001 always means "wireless network association." These IDs are consistent across all Windows 10/11 installations — Microsoft documents them and they don't change between updates. This consistency is what makes forensic analysis possible across different machines.

- **Event levels:** Each event has a severity level:
  | Level | Value | Meaning |
  |-------|-------|---------|
  | Critical | 1 | System failure, requires immediate attention |
  | Error | 2 | Significant problem, loss of functionality |
  | Warning | 3 | Potential problem, not yet causing failures |
  | Information | 4 | Normal operation, confirming things work |
  | Verbose | 5 | Detailed diagnostic information |

- **Event Viewer (`eventvwr.msc`):** The built-in GUI for browsing logs. Useful for manual inspection but inefficient for bulk extraction. Supports custom views and filters, but cannot export programmatically.

- **PowerShell (`Get-WinEvent`):** The command-line interface. Far more powerful for filtering, exporting, and automating log analysis. Supports hash table filtering (`-FilterHashtable`), XPath queries (`-FilterXPath`), and XML queries (`-FilterXml`) for complex searches.

- **`wevtutil`:** A lightweight CMD tool for querying and managing logs. Useful when PowerShell isn't available or on systems where PowerShell execution is restricted. Supports XPath queries natively.

### 2.2 Circular Buffer Model

Each log channel has a configured maximum size (in bytes). When a log reaches its max, Windows uses a **circular buffer** strategy: the oldest events are silently overwritten by new ones. There is no warning, no archive, no notification. The data is simply gone.

How it works internally:
1. The `.evtx` file grows until it reaches `maxSize`
2. Windows marks the oldest "chunk" (a block of events, typically 64 KB) as reusable
3. New events overwrite that chunk
4. The file size stays constant — it doesn't grow or shrink, it just recycles space

This means:
- You cannot recover overwritten events from the `.evtx` file itself (the binary data is gone)
- The log file always looks "full" once it has been filled for the first time
- The oldest available timestamp in a log tells you how far back your data goes — anything before that is permanently lost
- There is no recycle bin or undo for event log entries

This is the core tension of Windows forensics: **the most granular, most useful logs are the smallest and rotate the fastest.** The WLAN log that names your Wi-Fi network? 1 MB by default — a few days of history. The Security log that records every logon? 20-128 MB — potentially months. But the Security log doesn't name Wi-Fi networks.

```powershell
# Check any log's current size, max size, and retention policy
wevtutil gl Microsoft-Windows-WLAN-AutoConfig/Operational

# Output includes:
#   maxSize: 1048576        (1 MB = 1,048,576 bytes)
#   retention: false        (false = circular/overwrite; true = archive when full)
#   logFileName: ...        (physical file path)
```

### 2.3 Timestamps and Time Zones

All Windows event log timestamps are stored in **UTC** internally. This is crucial for forensics:

- **Event Viewer GUI:** Converts timestamps to the local time zone of the machine viewing the log. If you open an `.evtx` file exported from a machine in Zürich on a machine in New York, Event Viewer shows the events in New York time.
- **PowerShell `Get-WinEvent`:** The `TimeCreated` property returns a `DateTime` object in the **local time zone** of the machine running the command.
- **`wevtutil` with `/f:xml`:** Returns raw UTC timestamps in `SystemTime` attributes.
- **Exported `.evtx` files:** Contain UTC timestamps; the viewing application converts them.

This matters for forensics: if you're correlating logs from multiple machines or comparing with server-side logs (which are often in UTC), you need to account for the offset. Switzerland is UTC+1 (CET) or UTC+2 (CEST during summer, last Sunday of March through last Sunday of October).

```powershell
# See event time in both local and UTC
Get-WinEvent -LogName Security -MaxEvents 1 | Select-Object TimeCreated, @{N='UTC';E={$_.TimeCreated.ToUniversalTime()}}

# Check what timezone the system is set to
[System.TimeZoneInfo]::Local

# Get detailed timezone info
Get-TimeZone
```

### 2.4 The Event Structure — What's Inside an Event

Every Windows event contains a structured XML payload. Understanding this structure helps you write precise queries and interpret raw exports. Here's a real-world example of a successful WLAN connection event:

```xml
<Event xmlns="http://schemas.microsoft.com/win/2004/08/events/event">
  <System>
    <Provider Name="Microsoft-Windows-WLAN-AutoConfig"
              Guid="{9580D7DD-0379-4658-9870-D5BE7D52D6DE}" />
    <EventID>8001</EventID>
    <Version>0</Version>
    <Level>4</Level>                    <!-- 4 = Information -->
    <Task>24010</Task>
    <Opcode>190</Opcode>
    <Keywords>0x8000000000000000</Keywords>
    <TimeCreated SystemTime="2026-11-24T07:15:32.4829174Z" />
    <EventRecordID>1842</EventRecordID>  <!-- Sequential record number -->
    <Channel>Microsoft-Windows-WLAN-AutoConfig/Operational</Channel>
    <Computer>DESKTOP-BRUNNER</Computer> <!-- Machine name -->
    <Security UserID="S-1-5-18" />       <!-- SYSTEM account performed it -->
  </System>
  <EventData>
    <Data Name="InterfaceGuid">{A1B2C3D4-...}</Data>
    <Data Name="InterfaceDescription">Intel Wi-Fi 6 AX201</Data>
    <Data Name="ConnectionMode">Profile</Data>
    <Data Name="ProfileName">NETWORK_NAME</Data>   <!-- THE SSID -->
    <Data Name="SSID">NETWORK_NAME</Data>
    <Data Name="BSSType">Infrastructure</Data>
    <Data Name="PHYType">802.11ac</Data>
    <Data Name="AuthenticationAlgorithm">RSNA_PSK</Data>
    <Data Name="CipherAlgorithm">CCMP</Data>
    <Data Name="ConnectionId">0x1</Data>
  </EventData>
</Event>
```

Key fields for forensics:
- `TimeCreated/@SystemTime`: The exact UTC timestamp (nanosecond precision)
- `Computer`: The machine name — proves which device generated the event
- `EventRecordID`: Sequential — gaps may indicate log tampering or rotation
- `ProfileName` / `SSID`: The network name — your location proof
- `InterfaceDescription`: Which Wi-Fi adapter was used
- `AuthenticationAlgorithm`: How it authenticated (WPA2-Personal = `RSNA_PSK`, WPA2-Enterprise/802.1X = `RSNA`)
- `PHYType`: The wireless standard used (802.11ac, 802.11ax, etc.)

---

## 3. The Log Hierarchy — Layer by Layer

Windows stores network-related events across several log channels. Each captures a different layer of the connection process. Think of it as an onion: the outer layers are the most specific (they name the network) but the thinnest (they rotate fastest). The inner layers last longer but contain less identifying information.

### Layer 1: WLAN AutoConfig — The Wi-Fi Connection Log

**Log path:** `Microsoft-Windows-WLAN-AutoConfig/Operational`  
**File location:** `C:\Windows\System32\winevt\Logs\Microsoft-Windows-WLAN-AutoConfig%4Operational.evtx`  
**Default size:** 1 MB  
**Typical retention:** Days to weeks  
**Provider GUID:** `{9580D7DD-0379-4658-9870-D5BE7D52D6DE}`

#### What it captures

This log records the full lifecycle of every Wi-Fi connection. Each connection generates multiple events in sequence:

1. **Scanning:** The adapter scans for available networks (not always logged at Operational level)
2. **Association (11000-11002):** The adapter associates with a specific BSSID (access point MAC address) on a specific SSID (network name). This is the layer-2 handshake.
3. **Authentication (8004-8006, 11004-11006):** 802.1X/WPA/WPA2/WPA3 authentication. For enterprise networks (like school/corporate), this includes RADIUS authentication with username.
4. **Connection success/failure (8000-8002):** Final result with the SSID name, profile used, authentication method, and cipher suite.
5. **Disconnection (8003):** When and why the connection ended — user action, signal loss, roaming to another AP, adapter disabled, or sleep/hibernate.

#### Key Event IDs — Detailed

| Event ID | Meaning | Forensic Value |
|----------|---------|----------------|
| 8000 | Successfully connected to wireless network | High — contains SSID, proves connection |
| 8001 | Successfully connected (with full profile details) | Highest — SSID + auth method + cipher + adapter |
| 8002 | Failed to connect | Medium — shows attempt, may indicate you were in range |
| 8003 | Disconnected from wireless network | High — shows when you left, plus the reason |
| 8004 | Wireless security authentication started | Medium — indicates connection attempt to secured network |
| 8005 | Wireless security authentication succeeded | High — proves credentials were accepted |
| 8006 | Wireless security authentication failed | Low-Medium — wrong password or cert issue |
| 11000 | Wireless network association started | Medium — shows initial attempt |
| 11001 | Wireless network association succeeded | High — layer-2 association confirmed |
| 11002 | Wireless network association failed | Low — often signal issues |
| 11004 | Wireless 802.1X authentication started | Medium — enterprise auth attempt |
| 11005 | Wireless 802.1X authentication succeeded | Highest — proves username-based auth on enterprise network |
| 11006 | Wireless 802.1X authentication failed | Medium — rejected by RADIUS server |
| 11010 | Wireless network connection started | Medium — initial connection attempt |
| 12011 | Wireless AutoConfig service started | Low — service lifecycle |
| 12012 | Wireless AutoConfig service stopped | Low — service lifecycle |

#### A typical connection sequence in the log

When you connect to a Wi-Fi network, you'll see these events appear in this order (oldest first):

```
1. Event 11010 - Connection to "NETWORK_NAME" started
2. Event 11000 - Association with BSSID AA:BB:CC:DD:EE:FF started
3. Event 11001 - Association with BSSID AA:BB:CC:DD:EE:FF succeeded
4. Event 8004  - Security authentication started (WPA2-Personal or Enterprise)
   [If 802.1X enterprise:]
   4a. Event 11004 - 802.1X authentication started
   4b. Event 11005 - 802.1X authentication succeeded (or 11006 if failed)
5. Event 8005  - Security authentication succeeded
6. Event 8001  - Connected to "NETWORK_NAME" with profile "NETWORK_NAME"
7. Event 8000  - Successfully connected to "NETWORK_NAME"
```

When you disconnect:
```
1. Event 8003  - Disconnected from "NETWORK_NAME", reason: "User disconnected" / 
                 "Roaming" / "Signal quality" / "Entering sleep"
```

#### Why it's the most valuable

This is the **only Windows log that consistently names the specific SSID** you connected to. An entry saying you connected to a specific network at 08:15 on a certain date directly ties your device to that physical location's Wi-Fi infrastructure at that specific time.

Additionally, Event 8001 contains the BSSID (the MAC address of the access point), which can identify not just the network but the **specific access point** in a building. In large environments with multiple APs, this narrows your physical position to a specific floor or wing.

#### Why it disappears

At 1 MB default, this log holds roughly 500-2000 events depending on message size. A machine that connects and disconnects daily generates 10-30 WLAN events per day (more if it roams between access points). That means roughly 2-8 weeks of history before rotation — but on a machine that roams between networks frequently, it can be as little as a few days.

The math:
- Average WLAN event size: ~500-2000 bytes in the .evtx format
- 1 MB = 1,048,576 bytes
- At 1000 bytes/event average: ~1000 events fit
- At 20 events/day: ~50 days retention
- At 50 events/day (heavy roaming): ~20 days retention
- At 100 events/day (enterprise with frequent AP handoffs): ~10 days retention

#### Commands

```powershell
# All WLAN events (most recent first by default)
Get-WinEvent -LogName Microsoft-Windows-WLAN-AutoConfig/Operational

# Count total events in log (tells you how full it is)
(Get-WinEvent -LogName Microsoft-Windows-WLAN-AutoConfig/Operational).Count

# See the oldest and newest event (shows your time window)
$events = Get-WinEvent -LogName Microsoft-Windows-WLAN-AutoConfig/Operational
"Oldest: $($events[-1].TimeCreated)  |  Newest: $($events[0].TimeCreated)"

# Filter by SSID name
Get-WinEvent -LogName Microsoft-Windows-WLAN-AutoConfig/Operational | Where-Object {$_.Message -match "NETWORK_NAME"}

# Only successful connections (Event ID 8001 — most detailed)
Get-WinEvent -LogName Microsoft-Windows-WLAN-AutoConfig/Operational | Where-Object {$_.Id -eq 8001}

# Connections on a specific date
Get-WinEvent -LogName Microsoft-Windows-WLAN-AutoConfig/Operational | Where-Object {$_.TimeCreated.Date -eq "2026-11-24"}

# Connections + disconnections together (the full picture)
Get-WinEvent -LogName Microsoft-Windows-WLAN-AutoConfig/Operational | Where-Object {$_.Id -in 8001,8003} | Select-Object TimeCreated, Id, @{N='Action';E={if($_.Id -eq 8001){'CONNECTED'}else{'DISCONNECTED'}}}, Message

# Export filtered results as HTML
Get-WinEvent -LogName Microsoft-Windows-WLAN-AutoConfig/Operational | Where-Object {$_.Message -match "NETWORK_NAME"} | Select-Object TimeCreated, Id, Message | ConvertTo-Html -Title "WLAN Filter" | Out-File ~\Desktop\wlan-filtered.html

# Export the entire WLAN log as native .evtx (preserves all data, can be opened on any Windows machine)
wevtutil epl Microsoft-Windows-WLAN-AutoConfig/Operational ~\Desktop\wlan-backup.evtx

# XPath query via wevtutil (faster than PowerShell Where-Object for large logs)
wevtutil qe Microsoft-Windows-WLAN-AutoConfig/Operational /q:"*[System[EventID=8001]]" /f:text

# Check current log size and max
wevtutil gl Microsoft-Windows-WLAN-AutoConfig/Operational
```

#### How to increase the log size (preventive)

```powershell
# Check current max size
wevtutil gl Microsoft-Windows-WLAN-AutoConfig/Operational
# Look for "maxSize:" line — default is 1048576 (1 MB)

# Increase to 10 MB (10x default — weeks to months of retention)
wevtutil sl Microsoft-Windows-WLAN-AutoConfig/Operational /ms:10485760

# Increase to 50 MB (months of retention even on busy machines)
wevtutil sl Microsoft-Windows-WLAN-AutoConfig/Operational /ms:52428800

# Verify the change took effect
wevtutil gl Microsoft-Windows-WLAN-AutoConfig/Operational
```

**Note:** Increasing log size does NOT recover already-overwritten events. It only prevents future events from overwriting existing ones as quickly. This is a **preventive** measure.

---

### Layer 2: Network Profile — Network Identification

**Log path:** `Microsoft-Windows-NetworkProfile/Operational`  
**File location:** `C:\Windows\System32\winevt\Logs\Microsoft-Windows-NetworkProfile%4Operational.evtx`  
**Default size:** 1 MB  
**Typical retention:** Days to weeks  
**Provider GUID:** `{FBCFAC3F-8459-419F-8E48-1F0B49CDB85E}`

#### What it captures

After a network connection is established (at any layer — Wi-Fi, Ethernet, VPN), Windows' Network Location Awareness (NLA) service identifies the network and assigns it a category:

- **Domain (1):** The machine detected a domain controller → it's on the corporate/school Active Directory network. This is detected automatically via DNS SRV records for `_ldap._tcp.dc._msdcs.<DomainName>`.
- **Private (0):** The user manually marked this network as trusted (home/work). More permissive firewall rules apply (file sharing, network discovery enabled).
- **Public (2):** Default for unknown networks → restrictive firewall rules (no file sharing, no network discovery). Windows defaults to this for safety.

#### Key Event IDs

| Event ID | Meaning | Forensic Value |
|----------|---------|----------------|
| 10000 | Network connected | High — contains network name and category |
| 10001 | Network disconnected | High — shows when you left the network |

#### Example log entry (what you'll see in the Message field)

```
Network Name:         NETWORK_NAME
Network Category:     Domain
Network Type:         Managed
Description:          NETWORK_NAME identified as a domain network
```

#### Why it matters

This log also contains the **network name** and can serve as a backup to the WLAN log. It generates fewer events (one connect + one disconnect per network session rather than multiple per connection lifecycle), so it sometimes retains data slightly longer than the WLAN log.

The network category is forensically significant:
- **Domain** category means the machine found and authenticated against a domain controller. This strongly indicates the machine was on the organization's managed network — not just a Wi-Fi network with the same name, but one where Active Directory was reachable.
- **Private** vs **Public** shows whether the user had previously trusted this network.

#### Commands

```powershell
# All NetworkProfile events
Get-WinEvent -LogName Microsoft-Windows-NetworkProfile/Operational

# See the time window available
$np = Get-WinEvent -LogName Microsoft-Windows-NetworkProfile/Operational
"Oldest: $($np[-1].TimeCreated)  |  Newest: $($np[0].TimeCreated)"

# Filter by network name
Get-WinEvent -LogName Microsoft-Windows-NetworkProfile/Operational | Where-Object {$_.Message -match "NETWORK_NAME"}

# Only connections (not disconnections)
Get-WinEvent -LogName Microsoft-Windows-NetworkProfile/Operational | Where-Object {$_.Id -eq 10000}

# Show network name + category together
Get-WinEvent -LogName Microsoft-Windows-NetworkProfile/Operational | Where-Object {$_.Id -eq 10000} | Select-Object TimeCreated, Message

# Events on a specific date
Get-WinEvent -LogName Microsoft-Windows-NetworkProfile/Operational | Where-Object {$_.TimeCreated.Date -eq "2026-11-24"}

# Export
Get-WinEvent -LogName Microsoft-Windows-NetworkProfile/Operational | Where-Object {$_.Message -match "NETWORK_NAME"} | Select-Object TimeCreated, Message | ConvertTo-Html -Title "Network Profile" | Out-File ~\Desktop\netzwerk.html

# Increase log size (preventive)
wevtutil sl Microsoft-Windows-NetworkProfile/Operational /ms:10485760
```

---

### Layer 3: DHCP Client — IP Address Assignment

**Log path:** System log, provider `Microsoft-Windows-Dhcp-Client`  
**File location:** `C:\Windows\System32\winevt\Logs\System.evtx` (shared with all System events)  
**Default size:** 20 MB  
**Typical retention:** Weeks to months  
**Provider GUID:** `{15A7A4F8-0072-4EAB-ABDC-1BE4F1A5B4E8}`

#### What it captures

When a device connects to a network, it typically requests an IP address via DHCP (Dynamic Host Configuration Protocol). The DHCP process follows the **DORA** handshake:

1. **Discover:** The client broadcasts "I need an IP address" to the entire subnet
2. **Offer:** A DHCP server responds with an available IP address and configuration
3. **Request:** The client requests that specific IP
4. **Acknowledge:** The server confirms the lease

The Windows DHCP client logs:

- **Lease acquisition:** "I received IP address 10.0.1.42 from DHCP server 10.0.1.1 for a lease of 8 hours"
- **Lease renewal:** Periodic renewals while connected (typically at 50% and 87.5% of lease time)
- **Lease expiration:** When the lease wasn't renewed (device disconnected or moved)
- **Service start/stop:** When the DHCP client service started (boot) or stopped (shutdown)
- **Errors:** Failed to obtain an address, duplicate IP detected, DHCP server unreachable, etc.

#### Key Event IDs (DHCP Client)

| Event ID | Meaning | Forensic Value |
|----------|---------|----------------|
| 50001 | DHCP client service started | Low — correlates with boot time |
| 50002 | DHCP client service stopped | Low — correlates with shutdown |
| 50003 | DHCP client obtained an IP address lease | High — proves network connectivity at specific time |
| 50004 | DHCP client sent a request | Medium — shows renewal activity |
| 50005 | DHCP client released an IP address | Medium — shows voluntary disconnect |
| 50006 | DHCP client lease expired | Medium — shows the connection ended |
| 1001 | IP address lease obtained (older format) | High — same as 50003 on older builds |
| 1002 | IP address lease renewed | Medium — proves ongoing connection |
| 1005 | DHCP lease of IP expired | Medium — connection lost |
| 1006 | IP address lease attempt failed | Low — DHCP server unreachable |

#### Example log entry

```
DHCP client obtained an IP address lease.

  Adapter Name:     Intel(R) Wi-Fi 6 AX201
  IP Address:       10.20.30.42
  DHCP Server:      10.20.30.1
  Lease Duration:   28800 seconds (8 hours)
  Interface GUID:   {A1B2C3D4-...}
```

#### The critical limitation

DHCP events **do not record the SSID/network name.** They record IP addresses, DHCP server addresses, and lease durations. This tells you the machine was on *a* network and communicating, but not *which* Wi-Fi network specifically.

However, circumstantial evidence can bridge this gap:
- If you know the target network uses subnet `10.20.30.0/24`, and the DHCP log shows your machine received `10.20.30.42`, it's strong evidence you were on that specific network
- The DHCP server IP can often be traced to a specific location's infrastructure
- The adapter name (Wi-Fi vs Ethernet) tells you the connection type
- Cross-referencing DHCP timestamps with Security log logon events builds a stronger timeline

#### Why it lasts longer

DHCP events are written to the **System log**, which has a 20 MB default size and is shared with hundreds of other system events (driver loads, service starts, hardware changes, Windows Update, power events). Because the System log is much larger than the WLAN log, DHCP entries typically survive for weeks to months.

The tradeoff: since the System log contains everything, DHCP events are mixed in with thousands of unrelated events. You need to filter by provider name to find them.

#### Commands

```powershell
# All DHCP events from System log
Get-WinEvent -LogName System | Where-Object {$_.ProviderName -match "Dhcp"}

# Count DHCP events (see how many you have)
(Get-WinEvent -LogName System | Where-Object {$_.ProviderName -match "Dhcp"}).Count

# DHCP events on a specific date
Get-WinEvent -LogName System | Where-Object {$_.ProviderName -match "Dhcp" -and $_.TimeCreated.Date -eq "2026-11-24"}

# Only lease acquisitions (IP obtained)
Get-WinEvent -LogName System | Where-Object {$_.ProviderName -match "Dhcp" -and $_.Id -in 50003,1001}

# Show IP addresses obtained (parse from message)
Get-WinEvent -LogName System | Where-Object {$_.ProviderName -match "Dhcp" -and $_.Id -in 50003,1001} | Select-Object TimeCreated, Message

# DHCP events within a date range
Get-WinEvent -FilterHashtable @{LogName='System'; ProviderName='Microsoft-Windows-Dhcp-Client'; StartTime="2026-11-01"; EndTime="2026-11-30"}

# Export all DHCP events as HTML
Get-WinEvent -LogName System | Where-Object {$_.ProviderName -match "Dhcp"} | Select-Object TimeCreated, Id, Message | ConvertTo-Html -Title "DHCP Events" | Out-File ~\Desktop\dhcp.html

# Using FilterHashtable (faster for large System logs)
Get-WinEvent -FilterHashtable @{LogName='System'; ProviderName='Microsoft-Windows-Dhcp-Client'} | Select-Object TimeCreated, Id, Message | ConvertTo-Html -Title "DHCP" | Out-File ~\Desktop\dhcp.html
```

---

### Layer 4: Security Log — Authentication Events

**Log path:** Security  
**File location:** `C:\Windows\System32\winevt\Logs\Security.evtx`  
**Default size:** 20-128 MB (varies by Windows edition and Group Policy configuration)  
**Typical retention:** Weeks to months (sometimes up to a year on quiet machines)  
**Provider:** `Microsoft-Windows-Security-Auditing`

#### What it captures

The Security log is Windows' primary audit trail. It records every authentication event on the machine. What gets logged depends on the **Audit Policy** — a set of Group Policy settings that control which event categories are enabled.

Default audit categories (Windows 10/11):
- **Logon/Logoff:** Enabled by default → generates 4624, 4625, 4634, 4647 events
- **Account Logon:** Kerberos and NTLM authentication attempts
- **Object Access:** File/folder/registry access (usually disabled unless configured)
- **Privilege Use:** Use of sensitive privileges (enabled for some events)
- **System Events:** Security log cleared, audit policy changed
- **Policy Change:** Audit policy modifications

#### Logon Types — Detailed

Each logon event (4624/4625) includes a `Logon Type` field that tells you *how* the user authenticated. This is critical for determining whether someone was physically present.

| Logon Type | Name | What It Means | Physical Presence? |
|-----------|------|---------------|-------------------|
| 2 | Interactive | Keyboard/mouse login at the machine (password, PIN, Windows Hello) | **Yes** — someone sat at the machine |
| 3 | Network | Accessing a shared resource (file share, printer) from another machine | No — remote access |
| 4 | Batch | A scheduled task ran under a user account | No — automated |
| 5 | Service | A Windows service started under a service account | No — automated |
| 7 | Unlock | Someone unlocked a locked workstation (password, PIN, fingerprint) | **Yes** — someone was at the machine |
| 8 | NetworkCleartext | Network logon with password sent in cleartext (rare, IIS basic auth) | No — remote |
| 9 | NewCredentials | RunAs with /netonly flag — local token cloned, new creds used for network | Partial — user was at machine but this is a credential switch |
| 10 | RemoteInteractive | Remote Desktop (RDP) session | No — remote, but proves device was powered on |
| 11 | CachedInteractive | Logon using cached domain credentials (domain controller unreachable) | **Yes** — but couldn't reach DC, may indicate offline or different network |
| 12 | CachedRemoteInteractive | Cached credentials via RDP | No — remote |
| 13 | CachedUnlock | Unlocked with cached credentials | **Yes** — at the machine, DC unreachable |

**For proving physical presence: Logon Types 2, 7, 11, and 13 are the strongest evidence.** These indicate someone physically interacted with the machine.

#### Key Event IDs — Detailed

**Event ID 4624 — Successful Logon**

This is the most important event for proving machine usage. The XML payload contains:

```
Subject:                              (who initiated the logon process)
  Security ID:    SYSTEM              (usually SYSTEM for local logons)
  Account Name:   DESKTOP-BRUNNER$   (machine account)
  
Logon Information:
  Logon Type:     2                  (Interactive = physical presence)
  
New Logon:                            (the actual user who logged in)
  Security ID:    DESKTOP-BRUNNER\username
  Account Name:   username
  Account Domain: DESKTOP-BRUNNER    (or SCHOOL-DOMAIN for domain accounts)
  Logon ID:       0x1A2B3C           (unique session identifier)
  Logon GUID:     {00000000-...}     (Kerberos correlation ID)

Process Information:
  Process Name:   C:\Windows\System32\svchost.exe
  
Network Information:                  (usually empty for local logons)
  Workstation Name: DESKTOP-BRUNNER
  Source Network Address: -           (or 127.0.0.1 for local)
  Source Port:    -
  
Detailed Authentication Information:
  Logon Process:  User32              (User32 = interactive GUI logon)
  Authentication Package: Negotiate   (Negotiate, Kerberos, or NTLM)
  Key Length:     0
```

**Event ID 4625 — Failed Logon**

Same structure as 4624 plus failure details:

| SubStatus Code | Meaning |
|----------------|---------|
| 0xC000006A | Wrong password |
| 0xC0000064 | Account doesn't exist (typo in username) |
| 0xC0000234 | Account locked out (too many failed attempts) |
| 0xC0000072 | Account disabled by administrator |
| 0xC0000071 | Password expired |
| 0xC000006F | Outside allowed logon hours (Group Policy restriction) |
| 0xC0000070 | Workstation restriction (account not allowed on this machine) |
| 0xC0000193 | Account expired |
| 0xC0000413 | Authentication firewall / policy restriction |

**Event ID 4634 — Logoff (system-triggered)**

Records when a session ended due to system action (timeout, forced logoff by admin, session cleanup). Contains the Logon ID that links it to the original 4624 event.

**Event ID 4647 — Logoff (user-initiated)**

Records when the user deliberately signed out (Start → Sign out, shutdown, restart). The distinction between 4634 and 4647 matters: 4647 means the user was actively at the machine and chose to leave.

**Event ID 4648 — Logon with Explicit Credentials**

Occurs when a user provides credentials different from their current session:
- Running a program as a different user (Run as administrator with a different account)
- Mapping a network drive with alternate credentials
- Using `runas` from the command line
- Scheduled tasks running under a specified account

The event contains **both** the current user and the target credentials, making it valuable for detecting lateral movement in security investigations.

**Event ID 4672 — Special Privileges Assigned**

Logged when an admin account logs in. The event lists which elevated privileges were granted:

| Privilege | Meaning |
|-----------|---------|
| SeDebugPrivilege | Can debug any process (used by attackers for credential dumping) |
| SeBackupPrivilege | Can read any file regardless of ACLs |
| SeRestorePrivilege | Can write any file regardless of ACLs |
| SeTakeOwnershipPrivilege | Can take ownership of any object |
| SeSecurityPrivilege | Can manage the Security log |
| SeImpersonatePrivilege | Can impersonate other accounts |

**Event ID 4688 — Process Creation (requires advanced audit policy)**

When enabled, logs every process start with:
- Process name and command line
- Parent process
- User account that started it
- Token elevation type

Extremely useful for incident response but generates massive volumes and is not enabled by default.

**Event ID 1102 — Security Log Cleared**

This event is written when someone clears the Security log. It records **who** cleared it and **when**. This event is written even if the person clearing the log has admin rights. It's one of the few events that survive a log clear (it's the first event written to the freshly cleared log).

#### Why it's the longest-lasting

The Security log is typically the largest event log on a Windows machine. On domain-joined machines (like school or corporate PCs), it's often configured to 128 MB or more by Group Policy. It generates events steadily but not overwhelmingly (a machine used by one person generates maybe 50-200 security events per day), so retention of months is common.

On a quiet machine (single user, few network connections):
- 20 MB Security log at 100 events/day ≈ 3-6 months retention
- 128 MB Security log at 100 events/day ≈ 1-2 years retention

#### The limitation for location proof

The Security log **does not record which Wi-Fi network** the machine was on. It proves the machine was powered on and a user authenticated, but not where the machine physically was.

However, for **stationary machines** (desktops, school PCs, lab workstations), this distinction is irrelevant: if the machine never leaves the building, a logon timestamp is effectively proof of presence at that location. The event proves someone used the machine, and the machine's fixed location proves where.

For **laptops** that travel, a Security log logon alone proves usage, not location. You need to combine it with other evidence (WLAN, DHCP, mobile location) to establish where the laptop was.

#### Commands

```powershell
# All successful logons
Get-WinEvent -FilterHashtable @{LogName='Security'; Id=4624}

# Count total logon events (gauge how much data you have)
(Get-WinEvent -FilterHashtable @{LogName='Security'; Id=4624}).Count

# See the time window (oldest and newest)
$logons = Get-WinEvent -FilterHashtable @{LogName='Security'; Id=4624}
"Oldest: $($logons[-1].TimeCreated)  |  Newest: $($logons[0].TimeCreated)"

# Logons on a specific date
Get-WinEvent -FilterHashtable @{LogName='Security'; Id=4624; StartTime="2026-11-24"; EndTime="2026-11-25"}

# Only INTERACTIVE logons (someone physically at the machine — Types 2, 7, 11)
Get-WinEvent -FilterHashtable @{LogName='Security'; Id=4624} | Where-Object {$_.Message -match "Logon Type:\s+(2|7|11)\b"}

# Logons for a specific username
Get-WinEvent -FilterHashtable @{LogName='Security'; Id=4624} | Where-Object {$_.Message -match "Account Name:\s+targetuser"}

# Failed logon attempts (useful for detecting brute force or showing activity)
Get-WinEvent -FilterHashtable @{LogName='Security'; Id=4625}

# User-initiated logoffs (proves someone deliberately signed out)
Get-WinEvent -FilterHashtable @{LogName='Security'; Id=4647}

# Build a session timeline: logon + logoff + unlock
Get-WinEvent -FilterHashtable @{LogName='Security'; Id=4624,4634,4647} | Where-Object {$_.TimeCreated.Date -eq "2026-11-24"} | Select-Object TimeCreated, Id, @{N='Action';E={switch($_.Id){4624{'LOGON'}4634{'LOGOFF (system)'}4647{'LOGOFF (user)'}default{$_.Id}}}} | Sort-Object TimeCreated

# Export logons as HTML
Get-WinEvent -FilterHashtable @{LogName='Security'; Id=4624} -MaxEvents 5000 | Select-Object TimeCreated, Message | ConvertTo-Html -Title "Logon Events" | Out-File ~\Desktop\logons.html

# Check if the Security log was ever cleared (potential tampering)
Get-WinEvent -FilterHashtable @{LogName='Security'; Id=1102}

# Check Security log size and configuration
wevtutil gl Security
```

---

### Layer 5: System Log — Boot, Shutdown, and Service Events

**Log path:** System  
**File location:** `C:\Windows\System32\winevt\Logs\System.evtx`  
**Default size:** 20 MB  
**Typical retention:** Weeks to months

Beyond DHCP events, the System log contains several other forensically relevant entries:

#### Key Event IDs

| Provider | Event ID | Meaning | Forensic Value |
|----------|----------|---------|----------------|
| Kernel-General | 12 | Operating system started (boot) | High — proves machine was turned on |
| Kernel-General | 13 | Operating system shutdown | High — proves machine was turned off |
| Kernel-Power | 109 | Kernel power transition (sleep/hibernate/shutdown) | Medium — session boundaries |
| Kernel-Power | 42 | System entering sleep | Medium — user stopped working |
| Kernel-Power | 507 | System resumed from sleep | Medium — user resumed working |
| EventLog | 6005 | Event Log service started (boot) | High — alternative boot indicator |
| EventLog | 6006 | Event Log service stopped (clean shutdown) | High — alternative shutdown indicator |
| EventLog | 6008 | Unexpected shutdown (crash, power loss) | Medium — indicates abnormal ending |
| Time-Service | 35 | Time synchronization (NTP) | Low — clock accuracy verification |
| Time-Service | 37 | Time provider detected time difference | Medium — may indicate clock tampering |

#### Why boot/shutdown events matter

Boot and shutdown events bracket the machine's operational periods. Combined with logon events, they build a complete picture:

```
06:45  Event 12   — OS started (machine booted)
06:46  Event 4624 — Interactive logon (user signed in)
...
17:30  Event 4647 — User logoff (user signed out)
17:31  Event 13   — OS shutdown
```

This timeline proves the machine was active from 06:45 to 17:31 on that date.

#### Commands

```powershell
# Boot and shutdown events
Get-WinEvent -FilterHashtable @{LogName='System'; Id=12,13; ProviderName='Microsoft-Windows-Kernel-General'}

# Same for a specific date
Get-WinEvent -FilterHashtable @{LogName='System'; Id=12,13; ProviderName='Microsoft-Windows-Kernel-General'} | Where-Object {$_.TimeCreated.Date -eq "2026-11-24"}

# Sleep and wake events
Get-WinEvent -FilterHashtable @{LogName='System'; ProviderName='Microsoft-Windows-Kernel-Power'} | Where-Object {$_.Id -in 42,507}

# Full system power timeline for a date
Get-WinEvent -FilterHashtable @{LogName='System'; StartTime="2026-11-24"; EndTime="2026-11-25"} | Where-Object {$_.Id -in 12,13,42,507,6005,6006,6008} | Select-Object TimeCreated, Id, ProviderName, Message | Sort-Object TimeCreated
```

---

### Layer 6: Filesystem Artifacts — When All Logs Are Gone

When event logs have rotated past your target date, the filesystem itself may still hold evidence that the machine was in use. These artifacts persist much longer than event logs because they're not subject to circular buffer rotation.

#### 6.1 Prefetch Files

**Location:** `C:\Windows\Prefetch\`  
**Persistence:** Months to years (up to 1024 entries)

Windows Prefetch is a performance optimization: when a program runs, Windows creates or updates a `.pf` file that maps out which files the program needs to load, so subsequent launches are faster.

Each `.pf` file contains:
- **File name:** `<EXENAME>-<HASH>.pf` (e.g., `CHROME.EXE-CCF9E8E2.pf`)
- **Last run time:** Stored in the file's `$STANDARD_INFORMATION` attribute (visible as LastWriteTime)
- **Previous run times:** Up to 8 previous execution timestamps stored inside the .pf file (requires parsing tools like `PECmd` to extract)
- **Run count:** How many times the executable has been run total
- **Files/directories accessed:** Which DLLs and data files the program loaded (useful for understanding what the program did)

The hash in the filename is based on the executable's path, so the same program run from different locations creates different `.pf` files. This means `POWERSHELL.EXE-...` from `System32` and `POWERSHELL.EXE-...` from `SysWOW64` are separate entries.

The Prefetch folder holds up to **1024 entries** (Windows 10/11). Since most machines run fewer than 1024 unique executables over several months, Prefetch often retains data for a long time.

Limitations:
- Prefetch can be disabled (rare on client machines; check `HKLM\SYSTEM\CurrentControlSet\Control\Session Manager\Memory Management\PrefetchParameters` — value `EnablePrefetcher` should be 1 or 3)
- Shows which programs ran, not which network was connected
- `LastWriteTime` only shows the **last** run; previous runs require parsing the .pf file internals
- On SSDs, Windows 10/11 still uses Prefetch (older claims that it's disabled on SSDs are outdated)

```powershell
# Programs that ran on a specific date (by LastWriteTime)
Get-ChildItem C:\Windows\Prefetch\*.pf | Where-Object {$_.LastWriteTime.Date -eq "2026-11-24"} | Select-Object Name, LastWriteTime, Length | Sort-Object LastWriteTime

# All Prefetch files, sorted by recency
Get-ChildItem C:\Windows\Prefetch\*.pf | Sort-Object LastWriteTime -Descending | Select-Object Name, LastWriteTime -First 50

# Count total Prefetch entries (max 1024)
(Get-ChildItem C:\Windows\Prefetch\*.pf).Count

# Check if Prefetch is enabled
Get-ItemProperty "HKLM:\SYSTEM\CurrentControlSet\Control\Session Manager\Memory Management\PrefetchParameters" | Select-Object EnablePrefetcher
# 0=disabled, 1=app only, 2=boot only, 3=both (default)

# Export Prefetch data for a specific date as HTML
Get-ChildItem C:\Windows\Prefetch\*.pf | Where-Object {$_.LastWriteTime.Date -eq "2026-11-24"} | Select-Object Name, LastWriteTime, Length | ConvertTo-Html -Title "Prefetch 24 Nov" | Out-File ~\Desktop\prefetch.html
```

#### 6.2 Recent Files (Jump Lists / LNK files)

**Location:** `%APPDATA%\Microsoft\Windows\Recent\`  
**Additional:** `%APPDATA%\Microsoft\Windows\Recent\AutomaticDestinations\` (Jump Lists)  
**Persistence:** Months (until manually cleared or overwritten)

Every time a user opens a document, Windows creates a shortcut (`.lnk` file) in the Recent folder. These shortcuts have creation and modification timestamps, and they also store:

- **Target path:** The full path to the original file
- **Target timestamps:** Created/modified/accessed times of the target file (at the time the shortcut was created)
- **Volume serial number:** Identifies the specific drive
- **MAC address:** Sometimes embedded in the NetBIOS name within the LNK file (useful for forensic tools)

Jump Lists (`.automaticDestinations-ms` files) are databases that track recently opened files per application. They persist even longer than individual LNK files.

```powershell
# Recent files from a specific date
Get-ChildItem ~\AppData\Roaming\Microsoft\Windows\Recent\*.lnk | Where-Object {$_.LastWriteTime.Date -eq "2026-11-24"} | Select-Object Name, LastWriteTime | Sort-Object LastWriteTime

# Count recent file entries
(Get-ChildItem ~\AppData\Roaming\Microsoft\Windows\Recent\*.lnk).Count

# Check Jump Lists (binary files, but timestamps are visible)
Get-ChildItem ~\AppData\Roaming\Microsoft\Windows\Recent\AutomaticDestinations\* | Select-Object Name, LastWriteTime | Sort-Object LastWriteTime -Descending
```

#### 6.3 File System Timestamps ($MFT)

Every file and folder on an NTFS volume has four timestamps in its Master File Table ($MFT) entry:

| Timestamp | Abbreviation | What Triggers an Update |
|-----------|-------------|------------------------|
| Created (Birth) | B | File first created on this volume (copy = new creation time) |
| Modified | M | File content last written (data changed) |
| Accessed | A | File last read (often disabled for performance since Vista) |
| Entry Modified | E | MFT record changed (permissions, rename, attribute change) |

These are sometimes called **MACE** timestamps (Modified, Accessed, Changed/Entry, Created — note the non-intuitive order is a forensic convention).

Important nuances:
- **Copy vs Move:** Copying a file creates new B and A timestamps but preserves M. Moving within the same volume preserves all timestamps. Moving between volumes is like a copy + delete.
- **Access time disabled:** Since Windows Vista, `NtfsDisableLastAccessUpdate` is enabled by default for performance. This means A timestamps may not update on file reads. Check: `fsutil behavior query disablelastaccess`
- **$STANDARD_INFORMATION vs $FILE_NAME:** Each file has timestamps in two MFT attributes. `$SI` timestamps are easily modified by user tools (timestomping). `$FN` timestamps are harder to modify and can reveal tampering. Forensic tools like `MFTECmd` can extract both.

```powershell
# All files modified on a specific date in the user profile
Get-ChildItem ~\ -Recurse -ErrorAction SilentlyContinue | Where-Object {$_.LastWriteTime.Date -eq "2026-11-24"} | Select-Object FullName, LastWriteTime, Length | Sort-Object LastWriteTime

# Files created on a specific date (new documents, downloads, screenshots)
Get-ChildItem ~\ -Recurse -ErrorAction SilentlyContinue | Where-Object {$_.CreationTime.Date -eq "2026-11-24"} | Select-Object FullName, CreationTime, Length | Sort-Object CreationTime

# Same but for the entire C: drive (slow, requires admin, but comprehensive)
Get-ChildItem C:\ -Recurse -ErrorAction SilentlyContinue | Where-Object {$_.LastWriteTime.Date -eq "2026-11-24"} | Select-Object FullName, LastWriteTime | Out-File ~\Desktop\files-24nov.txt

# Check if last access time updates are disabled
fsutil behavior query disablelastaccess
# 1 = disabled (default), 0 = enabled
```

#### 6.4 SRUM — System Resource Usage Monitor

**Location:** `C:\Windows\System32\sru\SRUDB.dat`  
**Format:** ESE database (Extensible Storage Engine — same as Active Directory)  
**Persistence:** Up to 60 days by default, but entries often survive longer

SRUM is one of the most underused forensic artifacts in Windows. Introduced in Windows 8, it tracks per-application resource usage in hourly buckets:

- **Network usage per app:** Bytes sent/received per application, per network interface, per hour
- **Network connectivity:** Which network interface was active, connection duration, the **network profile name** (yes, the SSID!)
- **CPU usage per app:** CPU time consumed per application
- **Energy usage:** Battery drain per application

The SRUM database contains a table called `{973F5D5C-1D90-4944-BE8E-24B94231A174}` (Network Connectivity) that records:

| Column | Content |
|--------|---------|
| TimeStamp | When the measurement was taken |
| AppId | Application that used the network |
| UserId | SID of the user |
| InterfaceLuid | Network interface identifier |
| L2ProfileId | **The network profile ID → maps to the SSID** |
| ConnectedTime | Duration in seconds |
| ConnectStartTime | When the connection started |

This means SRUM can tell you which SSID was connected **even after the WLAN log has rotated**, because SRUM has its own independent storage and retention.

**Extracting SRUM data** requires specialized tools because the ESE database cannot be read while Windows is running (the database is locked):
- **srum-dump** (Python): `pip install srum-dump` → `srum_dump.exe`
- **SrumECmd** (Eric Zimmerman): Part of the KAPE/EZ tools suite
- **Network Usage View** (NirSoft): GUI tool
- **Manual ESE extraction:** Boot from a forensic image or use `esentutl` to copy

```powershell
# Verify SRUM database exists
Test-Path C:\Windows\System32\sru\SRUDB.dat

# Check database size (larger = more data)
(Get-Item C:\Windows\System32\sru\SRUDB.dat).Length / 1MB
# Output in MB — typical is 10-100 MB

# SRUM can't be read live with PowerShell alone — you need tools.
# Option 1: Copy it for offline analysis (requires stopping the service)
# Stop-Service DPS    # Diagnostic Policy Service (locks the file)
# Copy-Item C:\Windows\System32\sru\SRUDB.dat ~\Desktop\SRUDB.dat
# Start-Service DPS

# Option 2: Use Volume Shadow Copy (non-disruptive)
# vssadmin list shadows  # Check if shadow copies exist
```

#### 6.5 Windows Timeline / Activity History

**Location:** `%LocalAppData%\ConnectedDevicesPlatform\<UserID>\ActivitiesCache.db`  
**Format:** SQLite database  
**Persistence:** Up to 30 days (configurable)

Windows 10/11 tracks user activities in a SQLite database:
- Applications opened (with timestamps)
- Documents viewed
- Websites visited (in Edge)
- Application focus time (how long each app was in the foreground)

```powershell
# Check if the database exists
Get-ChildItem "$env:LOCALAPPDATA\ConnectedDevicesPlatform" -Recurse -Filter "ActivitiesCache.db"

# The database is SQLite — you need a SQLite reader to query it
# Quick check: file size indicates how much data is there
Get-ChildItem "$env:LOCALAPPDATA\ConnectedDevicesPlatform" -Recurse -Filter "ActivitiesCache.db" | Select-Object FullName, Length, LastWriteTime
```

**Note:** Microsoft has been phasing out Timeline in Windows 11. The feature may be disabled or absent on newer builds.

#### 6.6 Browser History

Browser history is stored in SQLite databases by each browser:

| Browser | History File Location |
|---------|----------------------|
| Chrome | `%LocalAppData%\Google\Chrome\User Data\Default\History` |
| Edge | `%LocalAppData%\Microsoft\Edge\User Data\Default\History` |
| Firefox | `%AppData%\Mozilla\Firefox\Profiles\<profile>\places.sqlite` |
| Brave | `%LocalAppData%\BraveSoftware\Brave-Browser\User Data\Default\History` |
| Opera | `%AppData%\Opera Software\Opera Stable\History` |

Each entry has a precise timestamp (Chrome/Edge use WebKit timestamps: microseconds since January 1, 1601 UTC). Browsing activity on your target date proves the machine was in use at those times.

```powershell
# Check which browser history files exist
$browsers = @{
    'Chrome'  = "$env:LOCALAPPDATA\Google\Chrome\User Data\Default\History"
    'Edge'    = "$env:LOCALAPPDATA\Microsoft\Edge\User Data\Default\History"
    'Firefox' = "$env:APPDATA\Mozilla\Firefox\Profiles"
    'Brave'   = "$env:LOCALAPPDATA\BraveSoftware\Brave-Browser\User Data\Default\History"
}
foreach ($b in $browsers.GetEnumerator()) {
    $exists = Test-Path $b.Value
    "$($b.Key): $(if($exists){'FOUND'}else{'not found'}) — $($b.Value)"
}

# Browser history databases are SQLite and locked while the browser runs.
# To read them, either close the browser first or copy the file:
# Copy-Item "$env:LOCALAPPDATA\Google\Chrome\User Data\Default\History" ~\Desktop\chrome-history.db
# Then use a SQLite viewer (DB Browser for SQLite, or sqlite3 CLI)
```

#### 6.7 Shellbags

**Location:** Windows Registry  
**Persistence:** Very long (until registry is manually cleaned or user profile is deleted)

Windows stores folder view preferences (window position, sort order, view type, icon size) in the registry every time you open a folder in Explorer. These registry entries include timestamps and persist even after the folder is deleted.

**Registry locations:**
- `HKCU\Software\Microsoft\Windows\Shell\BagMRU` — most recently used folders (tree structure)
- `HKCU\Software\Microsoft\Windows\Shell\Bags` — view settings for each folder
- `HKCU\Software\Classes\Local Settings\Software\Microsoft\Windows\Shell\BagMRU` — additional entries
- `HKCU\Software\Classes\Local Settings\Software\Microsoft\Windows\Shell\Bags` — additional settings

Shellbags record:
- Which folders were opened in Explorer
- When they were first and last accessed
- The full path (including network paths like `\\server\share`)
- Folder view settings (can indicate the type of content — icons for images, details for documents)

This is powerful for forensics because:
- Shellbags persist even after the folder is deleted
- They record network paths (which can prove network connectivity)
- They have their own timestamps independent of the file system
- They're rarely cleaned by users (most people don't know they exist)

Reading them requires tools like **ShellBagsExplorer** (Eric Zimmerman) or **RegRipper** — the binary format isn't human-readable.

```powershell
# Check that Shellbag registry keys exist
Test-Path "HKCU:\Software\Microsoft\Windows\Shell\BagMRU"

# Count entries (rough indicator of how much data is there)
(Get-ChildItem "HKCU:\Software\Microsoft\Windows\Shell\BagMRU" -Recurse).Count

# Export the entire Shellbag registry subtree for offline analysis
reg export "HKCU\Software\Microsoft\Windows\Shell\BagMRU" ~\Desktop\shellbags-bagmru.reg
reg export "HKCU\Software\Microsoft\Windows\Shell\Bags" ~\Desktop\shellbags-bags.reg
```

#### 6.8 USB and External Device History

**Location:** Windows Registry  
**Persistence:** Very long

Every USB device ever connected is recorded in the registry:

```
HKLM\SYSTEM\CurrentControlSet\Enum\USB        — USB device identifiers
HKLM\SYSTEM\CurrentControlSet\Enum\USBSTOR    — USB storage devices
HKLM\SYSTEM\MountedDevices                     — Drive letter assignments
HKLM\SOFTWARE\Microsoft\Windows Portable Devices\Devices — Friendly names
```

Combined with Setupapi logs (`C:\Windows\INF\setupapi.dev.log`), this tells you:
- Which USB devices were connected
- When they were first and last connected
- The device serial number
- The drive letter assigned

This is relevant for location proof because a USB device connected to a school PC is evidence of physical presence.

---

## 4. Log Retention — Why Data Disappears

### Default Log Sizes

| Log Channel | Default Max Size | Events per Day (typical) | Approximate Retention |
|-------------|-----------------|--------------------------|----------------------|
| WLAN AutoConfig | 1 MB | 10-30 | 1-4 weeks |
| NetworkProfile | 1 MB | 2-5 | 2-8 weeks |
| System (incl. DHCP, boot/shutdown) | 20 MB | 100-500 | 1-3 months |
| Security | 20-128 MB | 50-200 | 1-6 months |
| SRUM database | ~100 MB (not log-based) | Continuous | 30-60 days |
| Prefetch folder | 1024 files max | 10-50 unique apps | 3-12 months |
| Browser history | Unlimited* | Varies | Months to years |
| Shellbags | Registry-based | On folder open | Years |
| Recent files | ~150 entries | On file open | Months |

*Browser history grows until the user or browser clears it.

### The Irony

The most forensically valuable log (WLAN AutoConfig — it names the network) has the smallest default allocation and the shortest retention. The least specific log (Security — it only shows "someone logged in") lasts the longest. This is because Microsoft designed these logs for real-time monitoring and troubleshooting, not for forensic evidence preservation.

### The Rotation Timeline (visualized)

```
Day 0          Week 2         Month 1        Month 3        Month 6+
  |               |              |              |              |
  |  WLAN ████    |              |              |              |
  |               |              |              |              |
  |  NetProfile ██████           |              |              |
  |               |              |              |              |
  |  DHCP/System ██████████████████████         |              |
  |               |              |              |              |
  |  Security ████████████████████████████████████████         |
  |               |              |              |              |
  |  SRUM ██████████████████████████████████    |              |
  |               |              |              |              |
  |  Prefetch ████████████████████████████████████████████████████
  |               |              |              |              |
  |  Browser History ████████████████████████████████████████████████
  |               |              |              |              |
  |  Shellbags ████████████████████████████████████████████████████████
```

### How to Increase Log Sizes

```powershell
# Check current size of any log
wevtutil gl <LogName>
# Look for "maxSize:" in the output

# Set new maximum size (in bytes)
# 1 KB = 1024, 1 MB = 1048576, 10 MB = 10485760, 50 MB = 52428800
# 100 MB = 104857600, 256 MB = 268435456, 1 GB = 1073741824
wevtutil sl <LogName> /ms:<SizeInBytes>

# Recommended sizes for forensic retention:
wevtutil sl Microsoft-Windows-WLAN-AutoConfig/Operational /ms:52428800   # 50 MB (months of Wi-Fi history)
wevtutil sl Microsoft-Windows-NetworkProfile/Operational /ms:10485760    # 10 MB (months of network ID)
wevtutil sl Security /ms:268435456                                       # 256 MB (up to a year on quiet machines)
wevtutil sl System /ms:104857600                                         # 100 MB (months of system events)

# Verify changes
wevtutil gl Microsoft-Windows-WLAN-AutoConfig/Operational | findstr maxSize
```

**Important:** These changes survive reboots and persist until changed again or overridden by Group Policy. On domain-joined machines, Group Policy may reset log sizes at the next policy refresh (every 90 minutes by default). Check with the IT admin if your changes revert.

### Automated Log Backup

For critical logs, you can set up a scheduled task to periodically export and archive:

```powershell
# Save this as C:\Scripts\backup-logs.ps1
$date = Get-Date -Format "yyyy-MM-dd_HHmm"
$path = "C:\LogArchive"
if (!(Test-Path $path)) { New-Item -Path $path -ItemType Directory }

# Export critical logs as .evtx (native format, full fidelity)
wevtutil epl Microsoft-Windows-WLAN-AutoConfig/Operational "$path\WLAN-$date.evtx"
wevtutil epl Microsoft-Windows-NetworkProfile/Operational "$path\NetProfile-$date.evtx"
wevtutil epl Security "$path\Security-$date.evtx"
wevtutil epl System "$path\System-$date.evtx"

# Also export as human-readable text
wevtutil qe Microsoft-Windows-WLAN-AutoConfig/Operational /f:text > "$path\WLAN-$date.txt"

Write-Host "Logs exported to $path at $date"
```

Then schedule it via Task Scheduler:
```powershell
# Create a weekly scheduled task (runs every Sunday at 02:00)
$action = New-ScheduledTaskAction -Execute "PowerShell.exe" -Argument "-ExecutionPolicy Bypass -File C:\Scripts\backup-logs.ps1"
$trigger = New-ScheduledTaskTrigger -Weekly -DaysOfWeek Sunday -At 2am
Register-ScheduledTask -TaskName "WeeklyLogBackup" -Action $action -Trigger $trigger -RunLevel Highest -Description "Weekly backup of critical event logs"
```

---

## 5. 802.1X Authentication — How Enterprise Wi-Fi Works

Understanding 802.1X is important because many school and corporate networks use it, and it creates the strongest evidence trail of any Wi-Fi authentication method.

### What is 802.1X?

802.1X is an IEEE standard for **port-based network access control.** Instead of a shared Wi-Fi password (WPA2-Personal/PSK), each user authenticates individually with their own username and password (or certificate). This is what makes enterprise Wi-Fi (WPA2-Enterprise / WPA3-Enterprise) different from home Wi-Fi.

### The Authentication Flow

```
  Your Device                Access Point (AP)           RADIUS Server
  (Supplicant)               (Authenticator)             (Auth Server)
      |                           |                           |
      |--- 802.11 Association --->|                           |
      |   (layer-2 link only)     |                           |
      |                           |                           |
      |<-- EAP-Request/Identity --|                           |
      |                           |                           |
      |-- EAP-Response/Identity ->|--- Access-Request ------->|
      |   (sends username)        |   (forwards to RADIUS)    |
      |                           |                           |
      |                           |<-- Access-Challenge ------|
      |<-- EAP-Request/Method ----|   (which EAP method?)     |
      |                           |                           |
      |-- EAP-Response/Method --->|--- Access-Request ------->|
      |   (sends credentials)     |   (forwards credentials)  |
      |                           |                           |
      |                           |<-- Access-Accept ---------|
      |<-- EAP-Success -----------|   (user authenticated!)   |
      |                           |                           |
      |=== Full network access ===|                           |
      |   (DHCP, DNS, internet)   |                           |
```

### What gets logged where

| System | What it logs | Retention |
|--------|-------------|-----------|
| Your device: WLAN AutoConfig | Event 11005 "802.1X authentication succeeded" + SSID | Days-weeks |
| Your device: Security log | Event 4624 if domain credentials were used | Weeks-months |
| Access Point (AP) | MAC address, SSID, connection time, signal strength | Varies by vendor |
| **RADIUS/NPS Server** | **Username, MAC address, SSID, AP name, timestamp, accept/reject** | **Months to years** |
| DHCP Server | IP address assigned, MAC address, lease time | Weeks-months |
| Active Directory | Kerberos ticket issued (Event 4768/4769 on the domain controller) | Months |

### Why RADIUS/NPS logs are the gold standard

The RADIUS server log is the single most authoritative source for proving network presence because:

1. **It's server-side** — controlled by the organization, not the end user
2. **It's tamper-resistant** — regular users can't modify server logs
3. **It contains everything:** username + device MAC + SSID + access point identity + timestamp + result
4. **It has long retention** — often configured for months or years
5. **It's legally defensible** — widely accepted as evidence because of its integrity

### Common EAP Methods

| Method | How it works | Evidence left |
|--------|-------------|---------------|
| PEAP-MSCHAPv2 | Username/password via encrypted tunnel (most common in schools) | Username in RADIUS log |
| EAP-TLS | Client certificate (strongest, no password) | Certificate serial number in RADIUS log |
| EAP-TTLS | Like PEAP but more flexible inner methods | Username in RADIUS log |

### How to ask the IT admin for RADIUS logs

If you need to prove you were on the school network, the IT admin can query the RADIUS/NPS server. Tell them:

1. **Your username** (the account you use to log into the school network/computers)
2. **Your device's MAC address** (find it with `ipconfig /all` → "Physical Address" under the Wi-Fi adapter, or `getmac /v`)
3. **The date(s) you need** (be specific)
4. **What you need it for** (attendance proof, incident investigation, etc.)

The admin can then run a query on the NPS server or export the relevant log entries. On a Windows NPS server, the log files are typically in `C:\Windows\System32\LogFiles\` in IAS (DTS) or SQL format.

---

## 6. When Local Logs Fail — External Sources

If the target date has already been overwritten locally, the data may still exist in external systems.

### 6.1 Network Infrastructure Logs (Best Source)

The network itself keeps records. Wi-Fi access points, RADIUS/NPS servers, and enterprise DHCP servers log which devices connected, authenticated, and received IP addresses — with MAC addresses, timestamps, and usernames.

**What to ask the IT admin for:**
- RADIUS/NPS authentication logs for your device's MAC address or username on the target date
- DHCP server lease history for your device's MAC address
- Wi-Fi controller connection logs (Cisco WLC, Aruba, UniFi, Meraki, etc.)
- If 802.1X is used: the NPS accounting log entries for your username

These server-side logs are often retained for months or years and are considered authoritative evidence since they're controlled by the organization, not the end user.

### 6.2 Active Directory / Domain Controller Logs

For domain-joined machines, the domain controller logs additional authentication events:

| Event ID | Log | Meaning |
|----------|-----|---------|
| 4768 | Security (on DC) | Kerberos TGT requested (initial domain authentication) |
| 4769 | Security (on DC) | Kerberos service ticket requested (accessing a service) |
| 4770 | Security (on DC) | Kerberos TGT renewed |
| 4771 | Security (on DC) | Kerberos pre-authentication failed |
| 4776 | Security (on DC) | NTLM authentication attempt (older protocol) |

These events on the domain controller prove that your device authenticated against Active Directory at a specific time — which requires being on the organization's network (or VPN).

### 6.3 Mobile Device Location History

If your phone was with you:

- **iPhone:** Settings → Privacy & Security → Location Services → System Services → Significant Locations
  - Shows locations with dates and times, stored locally on the device
  - Encrypted and requires device passcode to view
  - Apple does not have access to this data

- **Google Maps Timeline:** [timeline.google.com](https://timeline.google.com)
  - Requires Location History to have been enabled
  - Shows a map with your movements for any given day
  - Can be exported as KML or JSON

- **Google Takeout:** [takeout.google.com](https://takeout.google.com)
  - Export all location history as structured data
  - Includes timestamps, coordinates, accuracy, and activity type

### 6.4 Cloud Service Logs

If you used cloud services while at the location:

- **Microsoft 365 / Entra ID (Azure AD):** Sign-in logs show IP address, geo-IP location, device, browser, and timestamp. Admins can pull these from the Azure/Entra portal → Sign-in logs. Retention: 30 days (free) or 30-180 days (Premium).

- **Google Workspace:** Login activity under myaccount.google.com → Security → Recent security activity. Shows IP, device, and timestamp.

- **Any web app with login history:** GitHub, Slack, Teams, Zoom, Moodle, Canvas — most SaaS platforms log sign-in events with IP addresses and timestamps.

### 6.5 Browser Sync History

If the browser was signed into a sync account (Chrome with Google account, Edge with Microsoft account, Firefox Sync):
- Browsing history may be stored in the cloud even if local history was cleared
- Google: myactivity.google.com → shows web and app activity with timestamps
- Microsoft: account.microsoft.com/privacy → activity history

---

## 7. Building a Strong Evidence Package

When you need to prove you were at a location on a specific date, combine multiple sources for the strongest case. No single source tells the whole story — lawyers and administrators look for corroborating evidence.

### Tier 1 — Direct Evidence (proves network + time)
- WLAN AutoConfig log entry showing SSID connection with timestamp
- RADIUS/NPS server log showing your authentication
- Network controller log showing your device's MAC address on a specific AP
- SRUM network connectivity data linking an app to the target SSID

### Tier 2 — Strong Circumstantial Evidence
- Security log showing interactive logon (Type 2 or 7) on a machine that doesn't leave the location
- DHCP log showing IP assignment from the location's known subnet
- Cloud service sign-in from an IP in the location's range
- Domain controller Event 4768 showing Kerberos authentication
- NetworkProfile log showing network category = Domain

### Tier 3 — Supporting Evidence
- Prefetch files showing program execution on the date
- Files created or modified on the date (documents, screenshots, downloads)
- Browser history showing activity during school/work hours
- Mobile location history showing you at the address
- Recent files list showing documents opened
- SRUM application usage data for the date
- Shellbags showing folders browsed
- USB device connection logs

### Presentation

Export all evidence as PDF for maximum portability and credibility:

```powershell
# Step 1: Generate HTML files from each source
# (use the commands from each section above)

# Step 2: Open each HTML in a browser
start ~\Desktop\wlan-filtered.html
start ~\Desktop\logons.html
start ~\Desktop\dhcp.html
start ~\Desktop\prefetch.html

# Step 3: In the browser, Ctrl+P → Save as PDF for each file

# Step 4: Combine into a single document with dates highlighted
# Use a PDF tool like PDFtk, or just present them as a folder of evidence files

# Step 5: Include a cover page with:
# - Your name
# - The date(s) in question
# - Machine name and serial number
# - A summary of which evidence sources were available
# - The timezone used (CET/CEST)
```

### Chain of Evidence Best Practices

For the evidence to be credible:

1. **Export immediately** — don't wait until logs rotate further
2. **Use native .evtx export in addition to HTML/PDF** — .evtx files are the original data format and can be verified independently
3. **Record the machine's hostname and serial number** — ties the logs to a specific physical device
4. **Note the timezone** — all timestamps should explicitly state CET/CEST or UTC
5. **Don't modify the logs** — export read-only copies; don't filter during export (export everything, then filter the copy)
6. **Hash the exports** — `Get-FileHash ~\Desktop\wlan-backup.evtx -Algorithm SHA256` creates a checksum that proves the file hasn't been modified after export
7. **Document the extraction process** — write down which commands you ran and when

---

## 8. Preventive Measures — Don't Lose This Data Again

### Increase log sizes now

```powershell
# Run once as admin — survives reboots
wevtutil sl Microsoft-Windows-WLAN-AutoConfig/Operational /ms:52428800   # 50 MB
wevtutil sl Microsoft-Windows-NetworkProfile/Operational /ms:10485760    # 10 MB
wevtutil sl Security /ms:268435456                                       # 256 MB
wevtutil sl System /ms:104857600                                         # 100 MB
```

### Enable Windows Firewall logging

```powershell
# Log successful and dropped connections
netsh advfirewall set allprofiles logging allowedconnections enable
netsh advfirewall set allprofiles logging droppedconnections enable
netsh advfirewall set allprofiles logging maxfilesize 32767

# Check current settings
netsh advfirewall show allprofiles | findstr -i "log"
```

Log file: `C:\Windows\System32\LogFiles\Firewall\pfirewall.log`

This creates a separate text-based log of all network connections with timestamps, source/destination IPs and ports. It doesn't rotate the same way as event logs and can grow much larger (up to 32 MB per profile with the command above).

### Enable process creation auditing (advanced)

```powershell
# Enable Event 4688 (process creation) in the Security log
auditpol /set /subcategory:"Process Creation" /success:enable /failure:enable

# Also enable command-line logging in process creation events
reg add "HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System\Audit" /v ProcessCreationIncludeCmdLine_Enabled /t REG_DWORD /d 1 /f
```

This adds every process start to the Security log, including the full command line. Extremely useful for incident response but generates high volume — monitor your Security log size after enabling.

### Scheduled log export

Create a weekly backup of critical logs:

```powershell
# Save as C:\Scripts\backup-logs.ps1 and schedule via Task Scheduler
$date = Get-Date -Format "yyyy-MM-dd"
$path = "C:\LogArchive"
if (!(Test-Path $path)) { New-Item -Path $path -ItemType Directory }

wevtutil epl Microsoft-Windows-WLAN-AutoConfig/Operational "$path\WLAN-$date.evtx"
wevtutil epl Microsoft-Windows-NetworkProfile/Operational "$path\NetProfile-$date.evtx"
wevtutil epl Security "$path\Security-$date.evtx"
wevtutil epl System "$path\System-$date.evtx"

# Hash the exports for integrity verification
Get-ChildItem "$path\*$date.evtx" | ForEach-Object {
    $hash = (Get-FileHash $_.FullName -Algorithm SHA256).Hash
    "$hash  $($_.Name)" | Out-File "$path\checksums-$date.txt" -Append
}
```

---

## 9. How to Open These Tools

Windows has multiple ways to open every tool. If one method is blocked or the address bar in Explorer doesn't accept typed paths, use an alternative.

### Opening PowerShell (Admin)

| Method | Steps |
|--------|-------|
| Start menu | Click Start → type `powershell` → right-click "Windows PowerShell" → "Run as administrator" |
| Win+X menu | Press `Win+X` → click "Windows PowerShell (Admin)" or "Terminal (Admin)" |
| Task Manager | Ctrl+Shift+Esc → File → Run new task → type `powershell` → check "Create this task with administrative privileges" → OK |
| CMD escalation | Open any CMD → type `powershell` to switch (not admin, but works for read-only queries) |
| Search bar | Click the search icon in taskbar → type `powershell` → click "Run as administrator" on the right panel |

**How to tell if you're running as admin:** The title bar says "Administrator: Windows PowerShell" and the prompt typically shows the `C:\Windows\System32` path instead of `C:\Users\<name>`.

**When you need admin:** Reading the Security log, changing log sizes (`wevtutil sl`), and accessing system-protected files requires admin. Reading WLAN, System, and Application logs works without admin.

### Opening Event Viewer

| Method | Steps |
|--------|-------|
| Start menu | Click Start → type `event` → click "Event Viewer" |
| Run dialog | Press `Win+R` → type `eventvwr.msc` → Enter |
| CMD/PowerShell | Type `eventvwr.msc` and press Enter |
| Control Panel | Control Panel → Administrative Tools → Event Viewer |
| Computer Management | Right-click Start → Computer Management → expand "Event Viewer" in the left panel |

**Navigating Event Viewer:**
1. Left panel: expand "Windows Logs" for Security, System, Application
2. Left panel: expand "Applications and Services Logs" → "Microsoft" → "Windows" for operational logs like WLAN-AutoConfig
3. Right panel: "Filter Current Log" to narrow by Event ID, date range, or keywords
4. Middle panel: click any event to see its details below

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

The built-in `netsh wlan show wlanreport` saves to a system folder. To generate and open it:

```powershell
# Generate the report (requires admin)
netsh wlan show wlanreport

# Open it
start C:\ProgramData\Microsoft\Windows\WlanReport\wlan-report-latest.html
```

| Method | Steps |
|--------|-------|
| PowerShell | `start C:\ProgramData\Microsoft\Windows\WlanReport\wlan-report-latest.html` |
| Run dialog | Win+R → paste `C:\ProgramData\Microsoft\Windows\WlanReport\wlan-report-latest.html` → Enter |
| Explorer | Paste `C:\ProgramData\Microsoft\Windows\WlanReport` in the address bar |
| CMD | `start C:\ProgramData\Microsoft\Windows\WlanReport\wlan-report-latest.html` |

**Note:** `C:\ProgramData` is a hidden folder. If you navigate manually in Explorer, you won't see it unless you enable "Show hidden files" (View tab → check "Hidden items"). Using the address bar or Run dialog bypasses this.

**What the WLAN report contains:** An HTML dashboard showing the last ~3 days of Wi-Fi activity — connections, disconnections, errors, signal quality graphs, adapter info, and driver details. It's auto-generated by Windows and cannot be extended beyond ~3 days. Useful as a quick snapshot but not a substitute for the actual WLAN log.

---

## 10. Anti-Forensics — How Evidence Gets Destroyed

Understanding how evidence can be destroyed helps you both protect your own data and detect when logs may have been tampered with.

### Intentional destruction

| Method | What it destroys | Detection |
|--------|-----------------|-----------|
| `wevtutil cl <LogName>` | Clears all events in a specific log | Event 1102 in Security log records who cleared it |
| `Clear-EventLog` (PowerShell) | Same as above | Same — Event 1102 |
| Deleting `.evtx` files directly | Removes the entire log file | File disappears from `winevt\Logs`; may cause service errors |
| Timestomping ($SI) | Changes file timestamps to hide activity | $FN timestamps (harder to modify) won't match; USN Journal records the change |
| Clearing browser history | Removes browsing evidence | Some data persists in `Favicons`, `Top Sites`, or sync accounts; SRUM still shows network usage |
| Running disk cleaners (CCleaner, etc.) | Clears temp files, Prefetch, browser data, event logs | Gaps in log sequences; Prefetch folder suddenly sparse; USN Journal records deletions |
| Formatting/reimaging the machine | Destroys everything locally | Server-side logs (RADIUS, DHCP, AD) survive; previous disk state may be recoverable |

### Unintentional destruction

| Cause | What it destroys | Prevention |
|-------|-----------------|------------|
| Log rotation (circular buffer) | Oldest events when log is full | Increase log sizes; scheduled exports |
| Windows Update / Feature Update | May reset log sizes to defaults; may clear some logs | Re-apply log size changes after major updates |
| Disk space pressure | Windows may reduce log sizes if disk is very full | Monitor disk space; don't fill the drive |
| Group Policy refresh | May override locally set log sizes | Coordinate with IT admin for persistent changes |
| User profile deletion | Destroys browser history, Recent files, Shellbags, Timeline | Export before profile removal |

### How to detect log tampering

```powershell
# Check if Security log was ever cleared
Get-WinEvent -FilterHashtable @{LogName='Security'; Id=1102}

# Check for gaps in EventRecordID (may indicate deleted events)
$events = Get-WinEvent -LogName Security -MaxEvents 1000
$ids = $events | ForEach-Object {$_.RecordId} | Sort-Object
for ($i = 1; $i -lt $ids.Count; $i++) {
    if ($ids[$i] - $ids[$i-1] -gt 1) {
        "Gap: Records $($ids[$i-1]) to $($ids[$i]) — $($ids[$i] - $ids[$i-1] - 1) events missing"
    }
}

# Check for unusual time service events (clock manipulation)
Get-WinEvent -FilterHashtable @{LogName='System'; ProviderName='Microsoft-Windows-Time-Service'}

# Check if audit policy was changed
Get-WinEvent -FilterHashtable @{LogName='Security'; Id=4719}
```

---

## 11. Tools Reference

### Built-in Windows tools

| Tool | Purpose | Requires Admin? |
|------|---------|----------------|
| `eventvwr.msc` | GUI log viewer | No (but Security log needs admin) |
| `Get-WinEvent` | PowerShell log query (most powerful) | No (but Security log needs admin) |
| `wevtutil` | CMD log query and management | No for query; Yes for management |
| `netsh wlan show wlanreport` | Built-in Wi-Fi HTML report (3 days) | Yes |
| `netsh wlan show profiles` | List saved Wi-Fi networks | No |
| `netsh wlan show interfaces` | Current Wi-Fi connection status | No |
| `ipconfig /all` | Current network config (IP, MAC, DHCP) | No |
| `getmac /v` | MAC addresses of all adapters | No |
| `auditpol /get /category:*` | Current audit policy settings | Yes |
| `fsutil behavior query disablelastaccess` | Check if access timestamps are disabled | Yes |

### Third-party forensic tools (free)

| Tool | Purpose | Source |
|------|---------|--------|
| **Eric Zimmerman's tools** | Suite of forensic parsers (MFTECmd, PECmd, SrumECmd, ShellBagsExplorer, JLECmd) | ericzimmerman.github.io |
| **NirSoft utilities** | Dozens of small tools for browsing history, network, passwords | nirsoft.net |
| **DB Browser for SQLite** | GUI viewer for browser history, Timeline, and other SQLite databases | sqlitebrowser.org |
| **Autoruns** (Sysinternals) | Shows all auto-start programs | Microsoft/Sysinternals |
| **Process Monitor** (Sysinternals) | Real-time file/registry/network monitoring | Microsoft/Sysinternals |

### Export patterns

```powershell
# As HTML (best for printing/PDF)
<events> | Select-Object TimeCreated, Id, Message | ConvertTo-Html -Title "TITLE" | Out-File ~\Desktop\output.html
start ~\Desktop\output.html

# As plain text
<events> | Select-Object TimeCreated, Message | Out-File ~\Desktop\output.txt

# As CSV (for Excel/analysis)
<events> | Select-Object TimeCreated, Id, LevelDisplayName, Message | Export-Csv ~\Desktop\output.csv -NoTypeInformation

# As native .evtx (can be opened in Event Viewer on any Windows machine — highest fidelity)
wevtutil epl <LogName> ~\Desktop\output.evtx

# As JSON (for programmatic analysis)
<events> | Select-Object TimeCreated, Id, ProviderName, Message | ConvertTo-Json | Out-File ~\Desktop\output.json

# Hash an export for integrity verification
Get-FileHash ~\Desktop\output.evtx -Algorithm SHA256
```

### CMD alternatives (when PowerShell is unavailable)

```cmd
:: Export WLAN events as text
wevtutil qe Microsoft-Windows-WLAN-AutoConfig/Operational /f:text > %USERPROFILE%\Desktop\wlan.txt

:: Export network profile events
wevtutil qe Microsoft-Windows-NetworkProfile/Operational /f:text > %USERPROFILE%\Desktop\netz.txt

:: Export security logon events (Event ID 4624)
wevtutil qe Security /q:"*[System[EventID=4624]]" /f:text > %USERPROFILE%\Desktop\logon.txt

:: Export with date filter (XML/XPath query — UTC timestamps)
wevtutil qe Security /q:"*[System[EventID=4624 and TimeCreated[@SystemTime>='2026-11-24T00:00:00Z' and @SystemTime<='2026-11-25T00:00:00Z']]]" /f:text > %USERPROFILE%\Desktop\logon-24nov.txt

:: Export WLAN events filtered by Event ID 8001 (successful connections)
wevtutil qe Microsoft-Windows-WLAN-AutoConfig/Operational /q:"*[System[EventID=8001]]" /f:text > %USERPROFILE%\Desktop\wlan-connected.txt

:: Export System log DHCP events
wevtutil qe System /q:"*[System[Provider[@Name='Microsoft-Windows-Dhcp-Client']]]" /f:text > %USERPROFILE%\Desktop\dhcp.txt

:: Export boot and shutdown events
wevtutil qe System /q:"*[System[Provider[@Name='Microsoft-Windows-Kernel-General'] and (EventID=12 or EventID=13)]]" /f:text > %USERPROFILE%\Desktop\boot-shutdown.txt

:: Check if Security log was cleared
wevtutil qe Security /q:"*[System[EventID=1102]]" /f:text

:: Export entire log as .evtx (native backup)
wevtutil epl Security %USERPROFILE%\Desktop\security-backup.evtx
```

### Useful one-liners

```powershell
# "Was I connected to NETWORK_NAME on November 24th?" — The golden query
Get-WinEvent -LogName Microsoft-Windows-WLAN-AutoConfig/Operational | Where-Object {$_.Message -match "NETWORK_NAME" -and $_.TimeCreated.Date -eq "2026-11-24"} | Select-Object TimeCreated, Id, Message

# "When was this machine last booted?"
(Get-CimInstance Win32_OperatingSystem).LastBootUpTime

# "What's my MAC address?" (needed for RADIUS log requests)
getmac /v /fo list

# "What Wi-Fi networks has this machine ever connected to?"
netsh wlan show profiles

# "Am I connected to Wi-Fi right now, and which network?"
netsh wlan show interfaces

# "What's the IP config right now?"
ipconfig /all

# "What's the current audit policy?" (what gets logged)
auditpol /get /category:* | findstr /i "success failure"

# Full forensic snapshot — run once, get everything available
$out = "~\Desktop\forensic-snapshot"
New-Item $out -ItemType Directory -Force
wevtutil epl Microsoft-Windows-WLAN-AutoConfig/Operational "$out\wlan.evtx"
wevtutil epl Microsoft-Windows-NetworkProfile/Operational "$out\netprofile.evtx"
wevtutil epl Security "$out\security.evtx"
wevtutil epl System "$out\system.evtx"
netsh wlan show wlanreport
Copy-Item C:\ProgramData\Microsoft\Windows\WlanReport\wlan-report-latest.html "$out\wlan-report.html"
ipconfig /all > "$out\ipconfig.txt"
getmac /v /fo list > "$out\mac-addresses.txt"
netsh wlan show profiles > "$out\wifi-profiles.txt"
netsh wlan show interfaces > "$out\wifi-current.txt"
systeminfo > "$out\systeminfo.txt"
Get-ChildItem C:\Windows\Prefetch\*.pf | Select-Object Name, LastWriteTime | Sort-Object LastWriteTime | Out-File "$out\prefetch.txt"
Get-ChildItem "$out" | ForEach-Object { "$((Get-FileHash $_.FullName -Algorithm SHA256).Hash)  $($_.Name)" } | Out-File "$out\checksums-sha256.txt"
Write-Host "Forensic snapshot saved to $out"
```

---

## 12. Full History Extraction — Getting Everything the PC Still Has

Sometimes you don't need a specific log — you need **everything**. These commands pull all surviving event logs, boot history, and system info from a Windows machine. This is useful when you don't know yet what you're looking for, or when you want a complete snapshot before logs rotate away.

### 12.1 For Non-Technical Users: Step-by-Step

If you're not comfortable with the command line, follow these steps exactly. You will be typing commands into a program called **PowerShell**. Don't worry about understanding the commands — just copy-paste them one at a time.

**How to open PowerShell as Administrator:**

1. Press the **Windows key** on your keyboard (the flag icon, bottom left)
2. Type `powershell` — you'll see it appear in the search results
3. **Don't click it yet.** Instead, look for the option that says **"Run as administrator"** on the right side, and click that
4. A dark blue or black window will open. If a popup asks "Do you want to allow this app to make changes?" — click **Yes**
5. You'll see a blinking cursor. This is where you paste commands

**How to paste a command:**

- Copy the command from this document (select it, then `Ctrl+C`)
- Click inside the PowerShell window
- Right-click anywhere inside the window (this pastes the text)
- Press **Enter** to run it
- Wait until you see the blinking cursor again before pasting the next command

**Important:** Some commands take a long time (minutes). The window might look frozen — it's not. Just wait. When it's done, you'll see the cursor blinking again on a new line.

---

### 12.2 Step 1 — Find Out How Far Back Your Logs Go

Before exporting anything, check what's actually available. This command lists every log on the system, how many entries it has, and when the oldest entry was created:

```powershell
Get-WinEvent -ListLog * -EA SilentlyContinue | ? RecordCount -gt 0 | % {
  $o = Get-WinEvent -LogName $_.LogName -Oldest -MaxEvents 1 -EA SilentlyContinue
  [pscustomobject]@{Log=$_.LogName; Count=$_.RecordCount; Oldest=$o.TimeCreated}
} | Sort Oldest | ft -AutoSize
```

**What you'll see:** A table with three columns — the log name, how many entries it has, and the date of the oldest entry. If a log says its oldest entry is from last week, everything before that is already gone.

**For non-tech users:** Copy-paste this into the blue window, press Enter, wait. You'll get a list. Look at the "Oldest" column — that tells you the earliest date you have data for in each log.

---

### 12.3 Step 2 — Find Out When Windows Was Installed

This gives you the original install date of the operating system — the earliest possible date any log could theoretically go back to:

```powershell
(Get-CimInstance Win32_OperatingSystem).InstallDate
```

**What you'll see:** A single date and time. Example: `Monday, March 15, 2024 2:30:00 PM`. This is when Windows was first set up on this machine.

**For non-tech users:** Copy-paste, press Enter. You'll see one date. Write it down — it tells you when this PC was first set up.

---

### 12.4 Step 3 — Export All Events to a Spreadsheet File

This command pulls **every event from every log** into a single CSV file on the Desktop. CSV files can be opened in Excel, LibreOffice Calc, or any spreadsheet program.

```powershell
$d = (Get-CimInstance Win32_OperatingSystem).InstallDate
Get-WinEvent -ListLog * -EA SilentlyContinue | ? RecordCount -gt 0 | % {
  Get-WinEvent -FilterHashtable @{LogName=$_.LogName; StartTime=$d} -EA SilentlyContinue
} | Select-Object TimeCreated, LogName, Id, LevelDisplayName, ProviderName, Message |
  Export-Csv "$env:USERPROFILE\Desktop\all_logs.csv" -NoTypeInformation -Encoding UTF8
```

**What you'll see:** Nothing visible while it runs — the cursor just sits there. This command can take **5 to 30 minutes** depending on how many events exist. The resulting file can be **hundreds of megabytes** large.

**When it's done:** A file called `all_logs.csv` appears on the Desktop. Double-click to open it in Excel.

**For non-tech users:** Copy-paste, press Enter, **wait**. It might look like nothing is happening for a long time — that's normal. Don't close the window. When the cursor comes back, check the Desktop for the file `all_logs.csv`.

**Warning:** This file can be very large (100 MB to 1 GB+). If your machine has very little free disk space, skip this step and use Step 4 instead.

---

### 12.5 Step 4 — Export Raw Log Files (Best for Forensics)

Instead of converting to CSV, this copies the raw `.evtx` log files. These are the actual log database files — they preserve the original data format and are accepted as evidence in professional settings.

```powershell
mkdir C:\LogExport -Force
foreach ($l in 'System','Application','Security','Setup',
  'Microsoft-Windows-WLAN-AutoConfig/Operational',
  'Microsoft-Windows-NetworkProfile/Operational') {
  wevtutil epl $l "C:\LogExport\$($l -replace '/','_').evtx"
}
```

**What you'll see:** A folder `C:\LogExport` is created with the exported files. This runs quickly (seconds to a minute).

**For non-tech users:** Copy-paste, press Enter. Then open `This PC` → `C:` drive → `LogExport` folder. You'll see files ending in `.evtx`. These are your log backups. Copy the entire folder to a USB stick for safekeeping.

---

### 12.6 Step 5 — Get Boot and Shutdown History

This shows every time the PC was turned on, turned off, lost power unexpectedly, or went to sleep. Useful for proving the machine was active on a specific day:

```powershell
Get-WinEvent -FilterHashtable @{LogName='System'; Id=6005,6006,6008,12,13} -EA SilentlyContinue |
  Select-Object TimeCreated, Id, @{N='Meaning';E={
    switch ($_.Id) {
      6005 {'Event log service started (BOOT)'}
      6006 {'Event log service stopped (CLEAN SHUTDOWN)'}
      6008 {'UNEXPECTED SHUTDOWN (crash/power loss)'}
      12   {'System startup'}
      13   {'System shutdown'}
    }
  }} | Sort-Object TimeCreated | Format-Table -AutoSize
```

**What you'll see:** A table showing every boot and shutdown with what happened. Example:

```
TimeCreated          Id Meaning
-----------          -- -------
11/24/2026 7:45 AM   12 System startup
11/24/2026 4:30 PM   13 System shutdown
```

**For non-tech users:** Copy-paste, press Enter. You'll see a list of when the PC was turned on and off. Each line is one event. The "Meaning" column tells you what happened in plain language.

To save this as a file on the Desktop:

```powershell
Get-WinEvent -FilterHashtable @{LogName='System'; Id=6005,6006,6008,12,13} -EA SilentlyContinue |
  Select-Object TimeCreated, Id, @{N='Meaning';E={
    switch ($_.Id) {
      6005 {'Event log service started (BOOT)'}
      6006 {'Event log service stopped (CLEAN SHUTDOWN)'}
      6008 {'UNEXPECTED SHUTDOWN (crash/power loss)'}
      12   {'System startup'}
      13   {'System shutdown'}
    }
  }} | Sort-Object TimeCreated |
  ConvertTo-Html -Title "Boot Shutdown History" |
  Out-File "$env:USERPROFILE\Desktop\boot-history.html"
```

---

### 12.7 Step 6 — Get Reliability History (Crashes, Installs, Updates)

Windows keeps a "reliability history" that tracks crashes, software installations, updates, and hardware failures. This survives longer than most event logs:

```powershell
Get-CimInstance Win32_ReliabilityRecords |
  Select-Object TimeGenerated, SourceName, Message |
  Sort-Object TimeGenerated |
  ConvertTo-Html -Title "Reliability History" |
  Out-File "$env:USERPROFILE\Desktop\reliability-history.html"
```

**What you'll see:** An HTML file on the Desktop. Open it in a browser. It lists software installs, crashes, and updates with dates.

**For non-tech users:** Copy-paste, press Enter. Then go to your Desktop and double-click `reliability-history.html`. It opens in your browser and shows a list you can scroll through.

---

### 12.8 Step 7 — Increase Log Sizes (Prevent Future Loss)

This is not about extracting data — it's about **preventing** future loss. By default, the WLAN log is only 1 MB. These commands increase the most important logs so they keep data for months instead of days:

```powershell
# WLAN log: 1 MB → 100 MB (keeps months of Wi-Fi history)
wevtutil sl Microsoft-Windows-WLAN-AutoConfig/Operational /ms:104857600

# Network Profile log: 1 MB → 100 MB
wevtutil sl Microsoft-Windows-NetworkProfile/Operational /ms:104857600

# Security log: default → 1 GB
wevtutil sl Security /ms:1073741824

# System log: default → 500 MB
wevtutil sl System /ms:524288000
```

**For non-tech users:** Copy-paste each line one at a time, pressing Enter after each. No output means it worked. These changes take effect immediately — from now on, the PC will keep more log history.

---

### 12.9 Troubleshooting for Non-Technical Users

| Problem | What happened | Fix |
|---------|--------------|-----|
| Red text saying "access denied" | PowerShell is not running as administrator | Close it and reopen following the steps in 12.1 — make sure you click "Run as administrator" |
| "The term 'Get-WinEvent' is not recognized" | You pasted the command into CMD (Command Prompt) instead of PowerShell | Close the black window, open PowerShell instead (see 12.1) |
| Nothing happens for a long time | The command is still running | Wait. Don't close the window. Some commands take 10+ minutes |
| "No events were found" | That specific log is empty or doesn't exist on this PC | That's fine — it means that log has no data. Try the next command |
| The command appears in a web browser | You pasted it into the address bar of Explorer or Chrome | You need to paste it into the **PowerShell window** (the dark blue/black one) |
| "Cannot find path" or "file not found" | A log file doesn't exist on this system | Skip it and move on to the next command |

---

## 13. Key Takeaways

1. **The most specific evidence (SSID name) lives in the smallest, fastest-rotating log.** By the time you need it, it may already be gone. The WLAN AutoConfig log at 1 MB default is your best friend and your biggest liability.

2. **Layer your evidence.** No single source tells the whole story. Combine WLAN logs + Security logs + DHCP + SRUM + file timestamps + mobile location for the strongest case. Each additional source that corroborates the same timestamp strengthens your position.

3. **The network knows more than your laptop.** Server-side logs (RADIUS, DHCP server, Wi-Fi controller, Active Directory) retain data much longer and are considered more authoritative because they're not under your control. When local logs fail, ask the network admin.

4. **Prevention beats recovery.** Increase log sizes now. Set up automated exports. The 30 seconds it takes to run the `wevtutil sl` commands can save you hours of forensic work later.

5. **Timestamps are everything.** Always note whether times are local or UTC. When presenting evidence, state the timezone explicitly. Switzerland uses CET (UTC+1) in winter and CEST (UTC+2) in summer.

6. **Export early, export often.** Logs don't wait for you. If you find something relevant, export it immediately — as PDF, HTML, and `.evtx` — because tomorrow it might be overwritten.

7. **Don't forget the hidden sources.** SRUM, Shellbags, Prefetch, browser history, and $MFT timestamps all outlast event logs. When the WLAN log is gone, SRUM may still have your SSID connection data.

8. **Understand the full stack.** A Wi-Fi connection isn't just "connected" — it's association → authentication → IP assignment → logon. Each step has its own log, and understanding the flow helps you find evidence in unexpected places.

9. **Integrity matters.** Hash your exports, document your process, preserve native .evtx files alongside human-readable exports. Evidence that can't be verified isn't evidence.

10. **Know what's not there.** Being able to explain why a log entry is missing (circular buffer, default 1 MB size, 30 events/day = overwritten after 3 weeks) is itself forensically valuable — it shows you understand the system and aren't hiding anything.

---

<div align="center">

**Author / Gresa Hisa**

</div>
