# Windows Command Reference

Press **Win + R**, type `cmd`, and press **Enter** to open Command Prompt.

Some commands require **Run as administrator**. Use `command /?` to display help.

## System Information

| No. | Command | Description | Example |
|---|---|---|---|
| 1 | `ipconfig` | Displays IP configuration. | `ipconfig /all` |
| 2 | `systeminfo` | Displays system and operating system information. | `systeminfo` |
| 3 | `netstat` | Displays network connections and statistics. | `netstat -ano` |
| 4 | `whoami` | Displays the current user. | `whoami` |
| 5 | `getmac` | Displays network adapter MAC addresses; `/v` adds details. | `getmac /v` |
| 6 | `hostname` | Displays the computer name. | `hostname` |
| 7 | `ver` | Displays the Windows version in the terminal. | `ver` |
| 8 | `winver` | Opens a window showing the Windows version and build. | `winver` |

## Network Diagnostics

| No. | Command | Description | Example |
|---|---|---|---|
| 9 | `ping` | Tests reachability; `-n` specifies the number of requests. | `ping -n 13 google.com` |
| 10 | `tracert` | Traces the route to a destination. | `tracert microsoft.com` |
| 11 | `nslookup` | Queries DNS records. | `nslookup google.com` |

## Processes, Disks, and File Operations

| No. | Command | Description | Example |
|---|---|---|---|
| 12 | `tasklist` | Lists running processes. | `tasklist` |
| 13 | `taskkill` | Terminates a process by image name or PID; `/F` forces termination. | `taskkill /IM notepad.exe /F` |
| 14 | `sfc` | Scans and repairs protected Windows system files. Requires administrator privileges. | `sfc /scannow` |
| 15 | `chkdsk` | Checks a volume; `/f` repairs file system errors and may require a restart. | `chkdsk C: /f` |
| 16 | `diskpart` | Opens the disk and partition management utility. | Run `diskpart`, then `list disk`. |
| 17 | `format` | Formats a volume, removing its existing file system contents. | `format /?` |
| 18 | `xcopy` | Copies files and directories; `/E` includes empty subdirectories. | `xcopy C:\source D:\dest /E /I` |
| 19 | `robocopy` | Copies directory trees; `/E` includes empty subdirectories. | `robocopy C:\source D:\dest /E` |
| 20 | `dir` | Lists files and directories. | `dir C:\` |
| 21 | `cd` | Changes directory; `/d` also changes the drive. | `cd /d C:\Users` |
| 22 | `md` | Creates a directory. Also available as `mkdir`. | `md NewFolder` |
| 23 | `rd` | Removes an empty directory. Also available as `rmdir`. | `rd OldFolder` |
| 24 | `del` | Deletes files. | `del C:\file.txt` |
| 25 | `copy` | Copies files. | `copy C:\file.txt D:\` |
| 26 | `move` | Moves files or directories. | `move C:\file.txt D:\` |
| 27 | `ren` | Renames files or directories. | `ren oldname.txt newname.txt` |
| 28 | `type` | Displays a text file's contents. | `type C:\file.txt` |
| 29 | `find` | Searches for a literal text string. | `find "error" C:\log.txt` |
| 30 | `findstr` | Searches text using strings or basic regular expressions. | `findstr /i "error" C:\log.txt` |
| 31 | `sort` | Sorts input lines alphabetically. | `sort < names.txt` |
| 32 | `comp` | Compares files byte by byte. | `comp file1.txt file2.txt` |
| 33 | `fc` | Compares files and displays differences. | `fc file1.txt file2.txt` |
| 34 | `tree` | Displays the directory structure; `/F` includes files. | `tree C:\ /F` |

### Additional taskkill examples

```cmd
taskkill /PID 1234 /F
taskkill /IM "chrome*" /F
taskkill /PID 1234 /PID 5678 /F
```

Replace the example PIDs with actual process IDs from `tasklist`.

### Filter command output

```cmd
ipconfig /all | findstr /i "DNS"
```

The pipe (`|`) sends one command's output to another command.

## File Attributes, Power, and Administration

| No. | Command | Description | Example |
|---|---|---|---|
| 35 | `attrib` | Displays or changes file attributes. | `attrib +r C:\file.txt` |
| 36 | `cipher` | Displays or changes EFS encryption on supported NTFS volumes and Windows editions. | `cipher /e /s:C:\SecretFolder` |
| 37 | `compact` | Displays or changes NTFS compression; `/s` processes subdirectories. | `compact /c /s:C:\folder` |
| 38 | `powercfg` | Manages power settings and generates diagnostic reports. | `powercfg /energy` |
| 39 | `shutdown` | Shuts down or restarts Windows. The example restarts immediately. | `shutdown /r /t 0` |
| 40 | `gpupdate` | Refreshes Group Policy settings. | `gpupdate /force` |
| 41 | `gpresult` | Displays applied Group Policy information. | `gpresult /r` |
| 42 | `net user` | Lists or manages user accounts. | `net user` |
| 43 | `net localgroup` | Lists or manages local groups. | `net localgroup Administrators` |
| 44 | `net start` | Starts a service, or lists started services when used alone. | `net start Spooler` |
| 45 | `net stop` | Stops a service. | `net stop Spooler` |
| 46 | `netsh` | Displays or changes network configuration. | `netsh wlan show profiles` |
| 47 | `sc` | Queries or manages Windows services. | `sc query` |
| 48 | `reg` | Queries or manages registry keys and values. | `reg query HKLM\Software` |
| 49 | `runas` | Runs a program under another user account. | `runas /user:COMPUTERNAME\Admin cmd` |
| 50 | `schtasks` | Creates, queries, changes, or deletes scheduled tasks. | `schtasks /create /tn "MyTask" /tr notepad.exe /sc daily /st 09:00` |
| 51 | `wmic` | Legacy command-line interface to Windows Management Instrumentation. | `wmic os get Caption,Version,BuildNumber` |

### Administration notes

- Local group names, such as `Administrators`, depend on the Windows display language.
- `runas` changes the user identity; it does not automatically provide an elevated administrator session.
- EFS encryption requires access to the user's encryption certificate and private key. Back them up before relying on encrypted files.
- `wmic` availability depends on the Windows installation. The original remote payload, persistence, and antivirus termination examples have been omitted; the startup creation example was also invalid.

## File Associations and Management Consoles

| No. | Command | Description | Example |
|---|---|---|---|
| 52 | `assoc` | Displays or modifies file extension associations. | `assoc .txt` |
| 53 | `ftype` | Displays or modifies commands associated with file types. | `ftype txtfile` |
| 54 | `driverquery` | Lists installed device drivers. | `driverquery` |
| 55 | `msinfo32` | Opens System Information. | `msinfo32` |
| 56 | `mmc` | Opens Microsoft Management Console. | `mmc` |
| 57 | `eventvwr` | Opens Event Viewer. | `eventvwr` |
| 58 | `services.msc` | Opens the Services management console. | `services.msc` |
| 59 | `devmgmt.msc` | Opens Device Manager. | `devmgmt.msc` |
| 60 | `diskmgmt.msc` | Opens Disk Management. | `diskmgmt.msc` |
| 61 | `taskmgr` | Opens Task Manager. | `taskmgr` |
| 62 | `perfmon` | Opens Performance Monitor. | `perfmon` |
| 63 | `resmon` | Opens Resource Monitor. | `resmon` |
| 64 | `msconfig` | Opens System Configuration. | `msconfig` |
| 65 | `control` | Opens Control Panel. | `control` |
| 66 | `mstsc` | Opens Remote Desktop Connection. | `mstsc` |
| 67 | `cleanmgr` | Opens Disk Cleanup. | `cleanmgr` |
| 68 | `defrag` | Analyzes or optimizes a volume. The example requests the appropriate optimization for its media type. | `defrag C: /O` |
| 69 | `fsutil fsinfo drives` | Lists drive letters. | `fsutil fsinfo drives` |

## Command Prompt Environment

| No. | Command | Description | Example |
|---|---|---|---|
| 70 | `path` | Displays or sets the current command search path. | `path` |
| 71 | `set` | Displays, sets, or removes environment variables in the current session. | `set` |
| 72 | `echo` | Displays text or controls command echoing. | `echo Hello World` |
| 73 | `cls` | Clears the terminal screen. | `cls` |
| 74 | `query` | Queries Remote Desktop Services information where available. | `query process *` |

## Package Management and Path Analysis

| No. | Command | Description | Example |
|---|---|---|---|
| 75 | `winget` | Finds, installs, lists, upgrades, and removes applications when Windows Package Manager is available. | `winget list` |
| 76 | `pathping` | Traces a route and gathers latency and packet loss statistics. | `pathping -q 10 -n -p 100 example.com` |

### winget examples

```cmd
winget list
winget search "Visual Studio Code"
winget install --id Microsoft.VisualStudioCode --exact
winget upgrade --id Microsoft.VisualStudioCode --exact
```

### pathping switches

- `-q 10`: Sends 10 queries per router.
- `-n`: Skips address-to-hostname resolution.
- `-p 100`: Uses a 100-millisecond interval between consecutive pings.

A router that ignores or limits diagnostic requests can appear to lose packets even when it forwards normal traffic successfully.

---

Source attribution retained from the supplied reference: `in/harunseker/`.
Formatting and selected examples have been revised.

---

<div align="center">

**Author / Gresa Hisa**

</div>
