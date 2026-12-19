# Windows Network and SMB Enumeration Lab

Author: Gresa Hisa

## Overview

This local lab used Kali Linux to enumerate a Windows 10 workstation, identify exposed services, and test whether SMB disclosed information without credentials.

> Reconstructed from the supplied report and command list. Original full outputs and screenshots were not supplied; no fresh scans were performed.

## Environment

| Component | Recorded configuration |
|---|---|
| Assessment machine | Kali Linux, VirtualBox, bridged adapter |
| Kali IP | `192.168.1.215` |
| Windows target | `192.168.1.103` |
| Hostname | `DESKTOP-VI9J5QF` |
| Workgroup | `WORKGROUP` |
| Tools | Nmap, enum4linux, PsLoggedOn, nslookup, dig |

## 1. Connectivity

```bash
ip a
ping -c 4 192.168.1.103
```

On Windows:

```cmd
ipconfig
```

The notes record successful connectivity. ICMP reachability does not establish service availability or security.

## 2. Service Enumeration

```bash
nmap -sV -O 192.168.1.103
```

| Port | Recorded service |
|---|---|
| 135/TCP | Microsoft RPC |
| 139/TCP | NetBIOS Session Service |
| 445/TCP | SMB |

The report describes a Windows fingerprint. The exact OS build and patch status were not retained. This command does not scan every TCP port; the results do not prove that no other services were exposed.

## 3. Anonymous SMB Enumeration

```bash
enum4linux -a 192.168.1.103
```

The recorded response was:

```text
[E] Server doesn't allow session using username '', password ''
Aborting remainder of tests.
```

The attempted anonymous session was rejected. That attempt did not return user, share, or password-policy listings. This is a useful negative finding, but it does not establish that every guest-access path or share configuration is secure.

## 4. Targeted SMB Checks

```bash
nmap --script smb-enum-shares -p445 192.168.1.103
nmap --script smb-enum-users -p445 192.168.1.103
```

The report records no returned shares or users and describes authentication as required. Without complete script output, the supported conclusion is that these attempts did not disclose the requested information—not that users or shares did not exist.

## 5. Local Session Inspection

Executed locally on Windows through PowerShell:

```powershell
cd C:\Users\user\Downloads\PSTools
.\PsLoggedon64.exe
```

Recorded logged-on account:

```text
DESKTOP-VI9J5QF\gress
```

The notes also report no remote/resource-share sessions in that snapshot. This was local inspection, not unauthenticated remote discovery. A single snapshot cannot establish the absence of suspicious sessions over time.

## 6. Reverse DNS

```bash
nslookup 192.168.1.103
dig -x 192.168.1.103
```

Both query reverse resolution. The original command list incorrectly called the first a forward lookup.

The notes record NXDOMAIN and no PTR record. This describes the queried resolver's response; it does not prove the absence of internal DNS records or other ways to discover the host.

## Findings and Limits

| Observation | Supported interpretation |
|---|---|
| RPC and SMB reachable | Windows network services were accessible from Kali |
| Anonymous session rejected | The specific null-session attempt failed |
| No users or shares returned | The documented attempts did not enumerate them |
| Local account visible | A session existed during inspection |
| No PTR returned | The queried reverse mapping was unavailable |

Open SMB ports are not themselves proof of an exploitable vulnerability. Workgroup membership is an environment choice, not inherently a weakness.

## Follow-up Recommendations

- Restrict inbound SMB to hosts or networks that require it.
- Review share permissions and filesystem permissions together.
- Verify SMB signing requirements and supported protocol versions.
- Review patch status, firewall rules, and account policies.
- Preserve authentication and access logs where appropriate.

These are recommendations, not configuration changes completed in this lab.

## Lessons Learned

Blocked enumeration is a valid result. The report should distinguish remote discovery from local inspection and avoid turning limited checks into a blanket claim that the workstation is hardened.

---

<div align="center">

**Author / Gresa Hisa**

</div>
