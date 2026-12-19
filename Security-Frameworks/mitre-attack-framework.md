# MITRE ATT&CK Framework: Overview and Hands-On Guide

* · ATT&CK v20*

## Contents

**Part 1: Understanding ATT&CK**

1. [What ATT&CK is](#1-what-attck-is)
2. [How it's structured](#2-how-its-structured)
3. [The 15 Enterprise tactics](#3-the-15-enterprise-tactics)
4. [The other building blocks](#4-the-other-building-blocks)
5. [How teams use it](#5-how-teams-use-it)

**Part 2: Using ATT&CK in practice**

6. [The full loop: threat-informed defense](#6-the-full-loop-threat-informed-defense)
7. [Reading a technique page](#7-reading-a-technique-page)
8. [Using ATT&CK Navigator](#8-using-attck-navigator)
9. [Mapping a threat report to ATT&CK](#9-mapping-a-threat-report-to-attck)
10. [Writing ATT&CK-tagged detections](#10-writing-attck-tagged-detections)
11. [Testing with Atomic Red Team](#11-testing-with-atomic-red-team)
12. [Working with ATT&CK data in code](#12-working-with-attck-data-in-code)
13. [Build a home lab to practise](#13-build-a-home-lab-to-practise)

**Part 3: Putting it together**

14. [Worked example: phishing to ransomware](#14-worked-example-phishing-to-ransomware)
15. [Limits and common mistakes](#15-limits-and-common-mistakes)
16. [Bottom line and resources](#16-bottom-line-and-resources)

---

# Part 1: Understanding ATT&CK

## 1. What ATT&CK is

MITRE ATT&CK (Adversarial Tactics, Techniques, and Common Knowledge) is a free, public knowledge base of how real attackers behave once they go after a target. Every entry is grounded in observed intrusions and public threat reporting, not in theory.

It is maintained by MITRE, a US not-for-profit that runs federally funded research centers. The project began in 2013 inside MITRE's Fort Meade Experiment (FMX), where researchers needed a shared vocabulary for what attackers did after getting into a Windows network. It went public in 2015.

The core idea: IP addresses, hashes and domains are cheap for an attacker to swap, but behavior is expensive to change. ATT&CK catalogs behavior, usually called **TTPs** (tactics, techniques and procedures), so defenders can detect, test and report against what attackers *do*, not just what they leave behind. In David Bianco's Pyramid of Pain, TTPs sit at the top for exactly that reason.

## 2. How it's structured

The current release is **ATT&CK v20**, published 13 October 2026. It is split into three domains, each drawn as a matrix: columns are tactics, cells are techniques.

| Matrix | Covers | Tactics | Techniques | Sub-techniques |
| --- | --- | --- | --- | --- |
| Enterprise | Windows, macOS, Linux, cloud and SaaS, identity providers, network devices, containers, hypervisors | 15 | 227 | 479 |
| Mobile | Android and iOS | 12 | 78 | 47 |
| ICS | Industrial control systems: PLCs, HMIs, safety controllers, field devices | 12 | 78 | 26 |

Each layer answers a different question:

- **Tactic** (`TA00xx`): the *why*, the attacker's short-term goal.
- **Technique** (`Txxxx`): the *how*, a general method for reaching that goal.
- **Sub-technique** (`Txxxx.xxx`): a more specific variant of that method.
- **Procedure**: one real-world implementation by a named group or tool, as documented in reporting.

A concrete chain, top to bottom:

```text
Tactic:         Credential Access (TA0006)
 └ Technique:      OS Credential Dumping (T1003)
    └ Sub-technique:  LSASS Memory (T1003.001)
       └ Procedure:      Mimikatz (S0002) reading cached credentials out of the LSASS process
```

The mapping is not one-to-one. A single technique can serve several goals: Valid Accounts (T1078) sits under Initial Access, Persistence and Privilege Escalation, among others.

## 3. The 15 Enterprise tactics

Read left to right, the tactics look like an attack's lifecycle, but they are not a strict sequence: a real intrusion skips some, repeats others and loops back.

| ID | Tactic | The attacker is trying to... | Example techniques |
| --- | --- | --- | --- |
| TA0043 | Reconnaissance | Gather information to plan the attack | Active Scanning (T1595), Phishing for Information (T1598) |
| TA0042 | Resource Development | Set up infrastructure, accounts and tools | Acquire Infrastructure: Domains (T1583.001), Obtain Capabilities: Artificial Intelligence (T1588.007) |
| TA0001 | Initial Access | Get into the network | Spearphishing Attachment (T1566.001), Exploit Public-Facing Application (T1190) |
| TA0002 | Execution | Run malicious code or commands | Command and Scripting Interpreter: PowerShell (T1059.001) |
| TA0003 | Persistence | Keep the foothold across reboots and password changes | Scheduled Task/Job (T1053), Windows Service (T1543.003) |
| TA0004 | Privilege Escalation | Get higher permissions | Bypass User Account Control (T1548.002) |
| TA0005 | Stealth | Hide activity so it looks normal | Masquerading (T1036), Obfuscated Files or Information (T1027), Process Injection (T1055) |
| TA0112 | Defense Impairment | Break or blind security tools and logging | Disable or Modify Tools (T1685), Clear Windows Event Logs (T1685.005) |
| TA0006 | Credential Access | Steal usernames, passwords, hashes, tickets | OS Credential Dumping: LSASS Memory (T1003.001) |
| TA0007 | Discovery | Learn the environment | System Information Discovery (T1082), File and Directory Discovery (T1083) |
| TA0008 | Lateral Movement | Move to other systems | Remote Desktop Protocol (T1021.001), Lateral Tool Transfer (T1570) |
| TA0009 | Collection | Gather the data they came for | Data from Local System (T1005) |
| TA0011 | Command and Control | Talk to compromised systems | Application Layer Protocol: Web Protocols (T1071.001) |
| TA0010 | Exfiltration | Get data out | Exfiltration Over C2 Channel (T1041), AI-Enabled Exfiltration (T1700) |
| TA0040 | Impact | Disrupt, destroy or ransom systems and data | Data Encrypted for Impact (T1486), Inhibit System Recovery (T1490) |

### What changed recently

- **v19 (28 April 2026)** split the old Defense Evasion tactic, by far the largest column, into **Stealth** (which kept the TA0005 ID) and the new **Defense Impairment** (TA0112). The old Impair Defenses technique (T1562) was revoked and its pieces moved to new IDs such as T1685 and T1686. Older blog posts, training material and detection rules still use the pre-split IDs, so expect to translate.
- **v20 (13 October 2026)** added the first AI-focused Enterprise techniques: Direct Prompt Injection (T1699), Indirect Prompt Injection (T1698), AI-Enabled Exfiltration (T1700), AI Result Poisoning (T1608.007) and Impair Autonomous Defenses (T1685.007).

## 4. The other building blocks

Techniques are the hub. Everything else in ATT&CK either *uses* a technique (threat intel objects) or *counters* it (defensive objects), and every link is cross-referenced on the website.

```mermaid
flowchart LR
    G["Groups (G####)<br/>178 · e.g. APT29"] -->|use| T(("Techniques<br/>227 + 479 sub"))
    C["Campaigns (C####)<br/>57 · a dated operation"] -->|use| T
    S["Software (S####)<br/>842 · e.g. Mimikatz, Rclone"] -->|use| T
    M["Mitigations (M####)<br/>44 · what blocks it"] -->|counter| T
    D["Detection strategies (DET####)<br/>703 · how to spot it"] -->|counter| T
    D --> A["Analytics<br/>1,770 · platform-specific logic"]
    A --> DC["Data components<br/>106 · e.g. Process Creation"]
```

*(Counts are for Enterprise, v20. The diagram renders in GitHub, GitLab, Obsidian and most Markdown editors with Mermaid support.)*

Groups, campaigns and software point at the techniques they were seen using. Mitigations and detection strategies point at the techniques they counter. Since v18, each detection strategy holds platform-specific **analytics**, and each analytic names the **data components** (log types) it needs. That last link tells you which logs to collect.

## 5. How teams use it

ATT&CK's main value is a shared language: red team, blue team, threat intel and vendors can all point at the same technique ID and mean the same thing.

| Use | What it looks like in practice | Common tools |
| --- | --- | --- |
| Detection engineering | Tag every detection rule with the technique it covers, so alerts arrive with context ("this is T1003.001, credential dumping") | Sigma rules, SIEM and EDR content libraries |
| Coverage and gap analysis | Colour the matrix by what you can see and detect, overlay what relevant threat groups use, work on the overlap you're blind to | ATT&CK Navigator |
| Threat intelligence | Describe a report or group by its TTPs instead of only its IOCs; compare groups targeting your sector | Group and campaign pages, CISA advisories |
| Adversary emulation and purple teaming | Build test plans from a real group's techniques, run them, check what fired | Atomic Red Team, MITRE Caldera |
| Product evaluation | See how security tools handle the same emulated attack, technique by technique | MITRE ATT&CK Evaluations |
| Incident response and reporting | Map what happened to techniques, so lessons learned turn into specific new detections | Timeline + Navigator layer |

Part 2 shows how to actually do each of these.

---

# Part 2: Using ATT&CK in practice

## 6. The full loop: threat-informed defense

Using ATT&CK well is a cycle, not a one-off project. The goal is to spend your limited time on the techniques that the attackers who matter to you actually use, and that you currently can't see.

```mermaid
flowchart LR
    A["1. Scope your platforms"] --> B["2. Pick relevant threats"]
    B --> C["3. Build a threat layer"]
    C --> D["4. Check log visibility"]
    D --> E["5. Score existing detections"]
    E --> F["6. Prioritise the gaps"]
    F --> G["7. Build detections and mitigations"]
    G --> H["8. Test with emulation"]
    H --> I["9. Update layers and report"]
    I -->|"new release, incident or threat report"| B
```

1. **Scope your platforms.** List what you actually run: Windows endpoints, Linux servers, Microsoft 365 / Entra ID, AWS, network devices. Filter ATT&CK to those platforms and ignore the rest. This alone removes a large share of the matrix.
2. **Pick relevant threats.** Choose the groups and campaigns that target your sector and region, plus the ransomware ecosystem (which hits almost everyone). Annual reports that rank the most common techniques, such as the Red Canary Threat Detection Report, are a good second input.
3. **Build a threat layer.** Download each group's Navigator layer from its ATT&CK page and combine them. The result is a heat map of which techniques matter most to *you* ([section 8](#8-using-attck-navigator)).
4. **Check log visibility.** For each high-scoring technique, open its detection strategy and analytics to see which log sources it needs ([section 7](#7-reading-a-technique-page)). If you don't collect them, no rule can help yet.
5. **Score existing detections.** Map your current rules to techniques through their tags and give every technique an honest 0–4 score ([section 8](#8-using-attck-navigator)).
6. **Prioritise the gaps.** Combine the threat layer and the coverage layer. High threat plus low coverage is your work queue.
7. **Build detections and mitigations.** Write rules for the top gaps ([section 10](#10-writing-attck-tagged-detections)). Where detection is impractical, apply the technique's mitigations instead.
8. **Test with emulation.** Run the real behavior in a lab and check that the rule fires ([section 11](#11-testing-with-atomic-red-team)). Only tested rules count as score 3 or higher.
9. **Update layers and report.** Save the new scores with evidence in the comments, then repeat after every ATT&CK release (April and October), every incident and every relevant new threat report.

## 7. Reading a technique page

Every technique page on attack.mitre.org has the same layout, and each part answers a practical question. Open [OS Credential Dumping: LSASS Memory (T1003.001)](https://attack.mitre.org/techniques/T1003/001/) next to this table.

| Part of the page | What it tells you | What you do with it |
| --- | --- | --- |
| ID, name, parent technique | The exact label to use in rules, reports and tickets | Copy the full ID, including the sub-technique number |
| Tactics | Which goal(s) this behavior serves | Decide where it sits in your coverage layer and incident timeline |
| Platforms | Where it applies: Windows, Linux, macOS, IaaS, SaaS and so on | Skip techniques for platforms you don't run |
| Version, created, last modified | How mature and how recently changed the entry is | Re-check your rules when the major version jumps (2.x to 3.0 means a real change) |
| Description | How the behavior works, with variants | Learn what "normal" vs "malicious" looks like before writing a rule |
| Procedure examples | Named groups and tools that used it, each with a source | Reproduce the exact commands in a lab; these are your test cases |
| Mitigations | Controls that prevent or limit it (M-IDs) | Feed hardening work when you can't detect reliably |
| Detection strategies and analytics | Platform-specific detection logic and the log types it needs | Check you collect those logs, then turn the analytic into a rule |
| References | The public reports behind every claim | Read the original report when a procedure is unclear |

**Example of the detection part in action.** For LSASS Memory, ATT&CK's detection strategy DET0363 contains analytic AN1030 (Windows), which lists these log sources:

| Log source | Event | Why it matters here |
| --- | --- | --- |
| Sysmon | Event ID 10 (process access) | A process opening LSASS's memory is the core signal |
| Sysmon | Event ID 1 (process creation) | Shows the tool or command that did it |
| Sysmon | Event ID 11 (file creation) | Catches dump files written to disk |
| Sysmon | Event IDs 13, 14 (registry) | Catches registry changes that enable dumping |
| Windows Security | Event ID 4673 (privileged service called) | Shows use of sensitive privileges |

If you run plain Windows logging without Sysmon, most of that list is missing, and your honest score for T1003.001 is 0 no matter how many rules you have.

**Good habit:** for any technique you care about, read three procedure examples from different groups. They show how much one technique ID varies in practice, which is exactly what your detection has to handle.

## 8. Using ATT&CK Navigator

[ATT&CK Navigator](https://mitre-attack.github.io/attack-navigator/) is a free web app that turns the matrix into editable **layers**: copies of the matrix where you score, colour and comment on techniques. Layers are saved as JSON files, so you can keep them in Git and generate them from scripts.

### Basic workflow

1. **Create New Layer** → choose Enterprise. Pin the ATT&CK version (v20) so scores don't shift when MITRE releases the next one.
2. **Filter platforms** to what you actually run, for example Windows, Linux, IaaS and Identity Provider.
3. **Select techniques**: click cells, search by name or ID, or use multi-select to select everything a threat group, piece of software or mitigation is linked to.
4. **Annotate** the selection with a score, colour, comment or link. Comments are where the evidence goes ("rule X, tested on date Y").
5. **Export** as JSON (to reload or share), Excel (for reporting) or SVG (for slides).
6. **Combine layers** with *Create Layer from other layers*, which takes a score expression over layers named `a`, `b`, `c` and so on.

Shortcut: every group page on attack.mitre.org offers a ready-made Navigator layer of that group's techniques.

### An honest scoring scale

The most common Navigator mistake is colouring a cell green because a rule exists. Use a scale where every level needs evidence:

| Score | Meaning | Evidence required |
| --- | --- | --- |
| 0 | No visibility | The logs this technique needs are not collected |
| 1 | Logged | Logs are collected and searchable, but nothing alerts |
| 2 | Detected, untested | A rule exists but has never fired on a test |
| 3 | Detected, tested | The rule fired on at least one emulated procedure |
| 4 | Robust | Fires on three or more different procedures, false positives tuned |

Give every in-scope technique an explicit score, including 0, so layer maths always has a number to work with.

### Threat versus coverage: the core comparison

1. **Layer a, threat.** One layer per relevant group, each technique scored 1. Combine them with `a + b + c + …` to get a heat map where the score is how many of your relevant groups use each technique.
2. **Layer b, coverage.** Your 0–4 scores from the table above.
3. **Layer c, priority.** Combine the two with an expression like `a * (4 - b)`. The result is high where many threats use a technique *and* your coverage is weak. Sort by score: that's your work queue.

### What a layer file looks like

```json
{
  "name": "SOC coverage, November 2026",
  "versions": { "layer": "4.5", "navigator": "5.0.0", "attack": "20" },
  "domain": "enterprise-attack",
  "techniques": [
    { "techniqueID": "T1059.001", "score": 3, "comment": "Sigma rule, fired on Atomic test 2026-11-04" },
    { "techniqueID": "T1003.001", "score": 1, "comment": "Sysmon event 10 collected, no alert yet" },
    { "techniqueID": "T1021.001", "score": 0, "comment": "No logon events from file servers" }
  ],
  "gradient": { "colors": ["#ff6666", "#ffe766", "#8ec843"], "minValue": 0, "maxValue": 4 }
}
```

Open it in Navigator with *Open Existing Layer → Upload from local*.

## 9. Mapping a threat report to ATT&CK

Mapping means turning sentences in an incident or threat report into technique IDs. CISA's [Best Practices for MITRE ATT&CK Mapping](https://www.cisa.gov/sites/default/files/2023-01/Best%20Practices%20for%20MITRE%20ATTCK%20Mapping.pdf) (January 2023 update) gives a six-step method:

1. **Find the behavior.** Look for what the attacker *did* on systems, not just hashes, IPs and domains.
2. **Research it.** Read the original sources; search the ATT&CK site for the key verbs ("created a scheduled task", "established a connection").
3. **Translate it into a tactic.** Ask *why* they did it: to steal, hide, escalate, persist?
4. **Pick the technique.** Compare the behavior with technique descriptions under that tactic. One behavior can map to several techniques. Don't infer anything the report doesn't support.
5. **Pick the sub-technique.** Fall back to the parent technique only when the detail isn't there.
6. **Compare with other analysts.** Peer review catches missed and wrong mappings.

### Practice: map these sentences

Try it yourself first, then check against the table.

| Report sentence | Tactic | Technique | Why |
| --- | --- | --- | --- |
| "Emails linked to a fake Microsoft 365 login page." | Initial Access | Spearphishing Link (T1566.002) | If the only goal was harvesting passwords, Phishing for Information: Spearphishing Link (T1598.003) fits better. The *why* decides. |
| "They ran `whoami /all` and `net group "Domain Admins" /domain`." | Discovery | System Owner/User Discovery (T1033), Domain Groups (T1069.002) | Two commands, two techniques |
| "A scheduled task named like a Google updater launched the implant hourly." | Persistence, Stealth | Scheduled Task (T1053.005), Masquerade Task or Service (T1036.004) | The task persists; the fake name hides it |
| "The malware beaconed over HTTPS on port 8443." | Command and Control | Web Protocols (T1071.001), Non-Standard Port (T1571) | Protocol and port are separate behaviors |
| "vssadmin was used to delete shadow copies." | Impact | Inhibit System Recovery (T1490) | Classic pre-ransomware step |
| "Files were uploaded to MEGA with Rclone." | Exfiltration | Exfiltration to Cloud Storage (T1567.002) | Also record the tool: Rclone (S1040) |

### Mistakes CISA calls out

- **Leaping to conclusions:** traffic on port 443 is not automatically Web Protocols (T1071.001). Confirm it is actually HTTPS.
- **Missed opportunities:** "logged in through the VPN" is External Remote Services (T1133), and usually also Valid Accounts (T1078) if real credentials were used.
- **Miscategorization:** malware deleting its own files is Indicator Removal: File Deletion (T1070.004), not Data Destruction (T1485). Different tactic, different response.

The guide also warns about reporting biases: new and flashy techniques get reported more (novelty bias), each vendor only sees what its customers run (visibility bias), and some victims are more likely to be reported on than others. ATT&CK inherits all of these.

When you write your own reports, put the ID inline right after the behavior ("…delivered via a malicious link [T1566.002]") and link to the versioned permalink, for example `https://attack.mitre.org/versions/v20/techniques/T1566/002/`, so the mapping still makes sense after the next release.

## 10. Writing ATT&CK-tagged detections

A detection is only as good as the log behind it. Work in this order: **data → logic → tag → test.**

### Step 1: make sure the logs exist

| Log source | What it gives you | Example techniques it unlocks |
| --- | --- | --- |
| Sysmon Event ID 1 (or Security 4688 with command-line auditing) | Process creation with parent process and full command line | T1059.001, T1204.002, T1053.005 |
| Sysmon Event ID 10 | Which process opened another process's memory | T1003.001 |
| Windows Security 4624 / 4625 | Successful / failed logons; logon type 10 = RDP | T1078, T1021.001, T1110 |
| Windows Security 4698 | Scheduled task created | T1053.005 |
| PowerShell Script Block Logging (Event ID 4104) | The de-obfuscated script content that actually ran | T1059.001, T1027 |
| Linux auditd | Process execution, file access | T1059.004, T1053.003 |
| Cloud audit logs (Entra ID / M365 audit, AWS CloudTrail) | Sign-ins, API calls, configuration changes | T1078.004, T1098, T1685.002 |

### Step 2: write the rule in Sigma

[Sigma](https://github.com/SigmaHQ/sigma) is a vendor-neutral rule format. You write the logic once and convert it to Splunk, Microsoft Sentinel, Elastic and others. The `tags` field is where ATT&CK comes in.

This rule targets row 4 of the [worked example](#14-worked-example-phishing-to-ransomware): an Office document launching encoded PowerShell.

```yaml
title: Office Application Spawning Encoded PowerShell
id: 3f6a1c2e-8b4d-4e7a-9c1f-2d5e6b7a8c90
status: experimental
description: Detects Word, Excel or PowerPoint starting PowerShell with an encoded command, a common step right after a malicious attachment is opened.
author: Your Name
date: 2026-11-04
tags:
    - attack.execution
    - attack.t1059.001
    - attack.t1204.002
logsource:
    category: process_creation
    product: windows
detection:
    office_parent:
        ParentImage|endswith:
            - '\WINWORD.EXE'
            - '\EXCEL.EXE'
            - '\POWERPNT.EXE'
    powershell_child:
        - Image|endswith:
              - '\powershell.exe'
              - '\pwsh.exe'
        - OriginalFileName:
              - 'PowerShell.EXE'
              - 'pwsh.dll'
    encoded_flag:
        CommandLine|contains:
            - ' -e '
            - ' -ec '
            - ' -en'
    condition: office_parent and powershell_child and encoded_flag
falsepositives:
    - Rare Office add-ins that call PowerShell legitimately
level: high
```

Line by line:

- **`tags`** links the rule to the tactic and techniques. Tools can read these tags to build your coverage layer automatically.
- **`logsource`** says "process creation on Windows", which the converter maps to Sysmon Event ID 1 or Security 4688 depending on your setup.
- **`powershell_child`** checks both the file name and `OriginalFileName` (from the file's metadata), so renaming `powershell.exe` to `notepad.exe` doesn't evade it.
- **`encoded_flag`** catches the common shortened forms of `-EncodedCommand` (`-e`, `-ec`, `-enc`, …). Sigma's `contains` is case-insensitive.

### Step 3: convert it to your SIEM

```bash
pip install sigma-cli
sigma plugin install splunk
sigma convert -t splunk -p splunk_windows office_encoded_ps.yml
```

Output:

```text
(ParentImage IN ("*\\WINWORD.EXE", "*\\EXCEL.EXE", "*\\POWERPNT.EXE")) (Image IN ("*\\powershell.exe", "*\\pwsh.exe") OR OriginalFileName IN ("PowerShell.EXE", "pwsh.dll")) (CommandLine IN ("* -e *", "* -ec *", "* -en*"))
```

Other backends (Microsoft Sentinel, Elastic, and more) install the same way with `sigma plugin install <name>`; `sigma plugin list` shows what's available.

### Step 4: be honest about what it misses

This rule earns a **3** on the scoring scale after a successful test, not a 4, because it misses:

- Office starting `cmd.exe` or `wscript.exe` first, which then starts PowerShell (the parent is no longer Office).
- PowerShell code run inside another process without `powershell.exe` at all.
- Payloads that aren't encoded but obfuscated in other ways.

Each gap is a reason to add a second rule (for example on Script Block Logging, Event ID 4104) rather than to call T1059.001 "covered".

## 11. Testing with Atomic Red Team

[Atomic Red Team](https://github.com/redcanaryco/atomic-red-team) is a free library of small tests, each mapped to one ATT&CK technique. You run a test, then check whether your logs and rules caught it.

> **Safety first.** Run tests only on lab machines you own, take a VM snapshot first, and revert afterwards. Some tests change system settings, download tools or trigger antivirus. Never run them on a work network without written approval.

### Install (PowerShell, as administrator, in the lab VM)

```powershell
IEX (IWR 'https://raw.githubusercontent.com/redcanaryco/invoke-atomicredteam/master/install-atomicredteam.ps1' -UseBasicParsing)
Install-AtomicRedTeam -getAtomics
```

### Run a test

```powershell
Import-Module "C:\AtomicRedTeam\invoke-atomicredteam\Invoke-AtomicRedTeam.psd1" -Force

# 1. See what tests exist for a technique
Invoke-AtomicTest T1059.001 -ShowDetailsBrief

# 2. Check and install prerequisites for one test
Invoke-AtomicTest T1059.001 -TestNumbers 1 -CheckPrereqs
Invoke-AtomicTest T1059.001 -TestNumbers 1 -GetPrereqs

# 3. Run it, then look in your SIEM
Invoke-AtomicTest T1059.001 -TestNumbers 1

# 4. Undo its changes
Invoke-AtomicTest T1059.001 -TestNumbers 1 -Cleanup
```

Read the test details before running anything: `-ShowDetails` prints the exact commands.

### Record results in a purple-team table

Keep one row per test. This becomes the evidence behind every Navigator score.

| Date | Technique | Test | Expected telemetry | Logged? | Alerted? | Fix / follow-up | New score |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-11-04 | T1059.001 | #___ | Sysmon 1, PowerShell 4104 | Yes / No | Yes / No |  | 0–4 |
| | | | | | | | |
| | | | | | | | |

For multi-step scenarios that chain several techniques, look at [MITRE Caldera](https://caldera.mitre.org/) (automated emulation) and the [Center for Threat-Informed Defense Adversary Emulation Library](https://github.com/center-for-threat-informed-defense/adversary_emulation_library) (full emulation plans based on real groups).

## 12. Working with ATT&CK data in code

All ATT&CK content is published as machine-readable STIX data, so anything you can click on the website you can also script.

### Get the data and the library

```bash
pip install mitreattack-python
curl -LO https://raw.githubusercontent.com/mitre/cti/master/enterprise-attack/enterprise-attack.json
```

The Enterprise file is about 49 MB.

### Example: group techniques, detection logs and a Navigator layer

```python
"""attack_lookup.py - explore ATT&CK data and build a Navigator layer."""
import json
from mitreattack.stix20 import MitreAttackData

attack = MitreAttackData("enterprise-attack.json")

def active(obj):
    """Skip techniques MITRE has revoked or deprecated."""
    return not obj.get("revoked", False) and not obj.get("x_mitre_deprecated", False)

# 1. Every technique a group uses (APT29 = G0016)
group = attack.get_object_by_attack_id("G0016", "intrusion-set")
used = attack.get_techniques_used_by_group(group.id)
techniques = sorted(
    {(attack.get_attack_id(e["object"].id), e["object"].name) for e in used if active(e["object"])}
)
print(f"{group.name}: {len(techniques)} techniques")

# 2. How ATT&CK says to detect one technique, and which logs that needs
tech = attack.get_object_by_attack_id("T1003.001", "attack-pattern")
for entry in attack.get_detection_strategies_detecting_technique(tech.id):
    strategy = entry["object"]
    print(attack.get_attack_id(strategy.id), strategy.name)
    for analytic in attack.get_analytics_by_detection_strategy(strategy.id):
        print("  ", attack.get_attack_id(analytic.id), analytic.get("x_mitre_platforms"))
        for src in analytic.get("x_mitre_log_source_references", []):
            print("     needs:", src["name"], src["channel"])

# 3. Save the group's techniques as a Navigator layer
layer = {
    "name": f"{group.name} techniques",
    "versions": {"layer": "4.5", "navigator": "5.0.0", "attack": "20"},
    "domain": "enterprise-attack",
    "techniques": [{"techniqueID": tid, "score": 1, "comment": name} for tid, name in techniques],
}
with open("apt29-layer.json", "w") as f:
    json.dump(layer, f, indent=2)
print("wrote apt29-layer.json")
```

Output against the v20 data (4 November 2026):

```text
APT29: 119 techniques
DET0363 Detection of Credential Dumping from LSASS Memory via Access and Dump Sequence
   AN1030 ['Windows']
     needs: WinEventLog:Sysmon EventCode=10
     needs: WinEventLog:Sysmon EventCode=1
     needs: WinEventLog:Sysmon EventCode=11
     needs: WinEventLog:Security EventCode=4673
     needs: WinEventLog:Sysmon EventCode=13, 14
wrote apt29-layer.json
```

Ideas to extend it:

- Loop over several groups and add up the scores to build the threat layer from [section 8](#8-using-attck-navigator) automatically.
- Read the `tags` from your Sigma rule folder and generate the coverage layer.
- For every technique in your top-20 gaps, print the log sources its analytics need: that's your logging backlog.

Useful methods: `get_techniques_used_by_software()`, `get_groups_using_technique()`, `get_mitigations_mitigating_technique()`, `get_techniques_by_platform()`. Full reference: [mitreattack-python docs](https://mitreattack-python.readthedocs.io/).

## 13. Build a home lab to practise

Everything above can be practised for free on one decent PC (16 GB RAM is comfortable).

| Piece | Free option | Role |
| --- | --- | --- |
| Hypervisor | VirtualBox, Hyper-V or Proxmox | Runs the VMs; snapshots let you undo tests |
| Windows target | Windows 11 Enterprise evaluation (90 days) | The machine you attack |
| Domain controller (optional) | Windows Server evaluation (180 days) | Needed for Kerberos, lateral movement and DCSync tests |
| Telemetry | Sysmon with a community config (SwiftOnSecurity or sysmon-modular) | Process, network and LSASS-access events |
| SIEM | Wazuh, Elastic or Splunk Free | Search logs and run rules |
| Attack simulation | Atomic Red Team, Caldera | Generate real technique activity |
| Planning | ATT&CK Navigator | Track coverage |

### First exercise (one evening)

1. Install Sysmon with a config on the Windows VM, forward its logs to your SIEM and **take a snapshot**.
2. Pick T1059.001. Read its technique page, detection strategy and three procedure examples.
3. Run one Atomic test for it. Find the resulting events in the SIEM (Sysmon Event ID 1, PowerShell 4104).
4. Write or adapt a Sigma rule, convert it, deploy it, and run the test again until it alerts.
5. Record the result in your purple-team table, score the technique in Navigator with a comment, then revert the snapshot.

### Then build up

Repeat the same routine for T1003.001 (Sysmon Event ID 10), T1053.005 (Security 4698), T1021.001 (Security 4624, logon type 10) and T1490 (`vssadmin` in process creation). After about ten techniques, build a threat layer for two or three groups and compare: you now have a real, evidence-based coverage map, and a strong portfolio piece.

---

# Part 3: Putting it together

## 14. Worked example: phishing to ransomware

A typical (illustrative) ransomware intrusion maps onto 16 techniques across 11 tactics, and every row is a separate chance to catch it.

| # | What happens | Tactic | Technique |
| --- | --- | --- | --- |
| 1 | Attacker registers a look-alike domain for the target's supplier | Resource Development | Acquire Infrastructure: Domains (T1583.001) |
| 2 | Finance staff get a fake invoice with a malicious attachment | Initial Access | Spearphishing Attachment (T1566.001) |
| 3 | A user opens the file | Execution | User Execution: Malicious File (T1204.002) |
| 4 | The file launches encoded PowerShell that pulls down a loader | Execution | PowerShell (T1059.001) |
| 5 | The loader creates a scheduled task to survive reboots | Persistence | Scheduled Task (T1053.005) |
| 6 | The implant beacons to its server over HTTPS | Command and Control | Web Protocols (T1071.001) |
| 7 | Attacker dumps credentials from LSASS | Credential Access | LSASS Memory (T1003.001) |
| 8 | Attacker maps the domain: admins, servers, file shares | Discovery | Domain Account (T1087.002), Remote System Discovery (T1018) |
| 9 | Stolen admin credentials are used over RDP to reach the file server | Lateral Movement | Valid Accounts: Domain Accounts (T1078.002), Remote Desktop Protocol (T1021.001) |
| 10 | Antivirus is disabled and event logs are wiped | Defense Impairment | Disable or Modify Tools (T1685), Clear Windows Event Logs (T1685.005) |
| 11 | Data is uploaded to cloud storage with Rclone | Exfiltration | Exfiltration to Cloud Storage (T1567.002) |
| 12 | Shadow copies are deleted, then files are encrypted | Impact | Inhibit System Recovery (T1490), Data Encrypted for Impact (T1486) |

How a defender reads this table:

1. **Earlier is cheaper.** Catching row 4 (the Sigma rule in [section 10](#10-writing-attck-tagged-detections)) stops the attack before credentials or data are touched. Catching row 12 means you're already restoring from backup.
2. **Each row needs a data source.** Rows 4, 5 and 7 need process and command-line logging on endpoints; row 9 needs logon events; row 11 needs network or proxy logs. No log, no detection.
3. **Coverage is per row, not per tactic.** Having *a* Lateral Movement detection doesn't mean you see RDP with valid credentials, which looks like normal admin work.

**Exercise:** score each row 0–4 for an environment you know (your lab, school network or employer), then write down the first three rows you'd fix.

## 15. Limits and common mistakes

ATT&CK describes attacker behavior; it is not a checklist, a maturity score or a guarantee of coverage.

- **"Green" doesn't mean covered.** A coloured cell often means one rule exists. PowerShell (T1059.001) alone covers thousands of procedures, and one detection catches only some of them.
- **100% coverage is the wrong goal.** Many techniques look identical to normal admin activity. Prioritise by what threats to *your* environment actually use.
- **It only knows what's been reported.** Content comes from public intrusion reports, so it skews toward well-documented platforms (especially Windows) and lags behind new tradecraft.
- **Mapping is subjective.** Two analysts can tag the same behavior differently. Use the CISA method and peer review.
- **IDs change between versions.** The v19 split moved dozens of techniques. Record which version every mapping, rule and layer uses.
- **It's post-compromise heavy.** Vulnerabilities, misconfigurations and secure design are covered better by CVE, CWE and CAPEC.

### Related frameworks

| Framework | Focus | How it relates to ATT&CK |
| --- | --- | --- |
| Lockheed Martin Cyber Kill Chain | 7 linear stages, from reconnaissance to actions on objectives | Higher level and strictly ordered; ATT&CK fills in the detail between stages |
| Unified Kill Chain | 18 phases combining the Kill Chain with ATT&CK | Adds ordering on top of ATT&CK tactics |
| MITRE D3FEND | Defensive techniques (harden, detect, isolate, deceive, evict) | The defender's mirror: maps countermeasures to ATT&CK techniques |
| MITRE ATLAS | Attacks on AI and machine-learning systems | Same matrix style for AI; partly overlaps with the v20 AI techniques |
| MITRE CAPEC | Attack patterns against software and applications | Explains *how* a weakness is exploited; ATT&CK covers what happens after |
| Diamond Model | Analysis of an intrusion by adversary, capability, infrastructure, victim | Often used together: ATT&CK fills in the "capability" corner |

## 16. Bottom line and resources

ATT&CK turns "we got hacked" into a precise list of behaviors, each with an ID, real-world examples, mitigations and ways to detect it. Its strength is the shared vocabulary; its risk is treating a coloured matrix as proof of security. Use it to prioritise and test, not to score.

### Where to go next

- [attack.mitre.org](https://attack.mitre.org/): the knowledge base itself
- [ATT&CK Navigator](https://mitre-attack.github.io/attack-navigator/): build and share coverage layers
- [MITRE CTI on GitHub](https://github.com/mitre/cti): the full dataset in STIX format
- [mitreattack-python](https://mitreattack-python.readthedocs.io/): Python library for the data
- [Sigma](https://github.com/SigmaHQ/sigma): vendor-neutral detection rules, many already tagged with ATT&CK
- [Atomic Red Team](https://github.com/redcanaryco/atomic-red-team): small, safe tests per technique
- [MITRE Caldera](https://caldera.mitre.org/): automated adversary emulation
- [D3FEND](https://d3fend.mitre.org/) and [ATLAS](https://atlas.mitre.org/): the defensive and AI-focused companions

### Sources

- [ATT&CK Updates, October 2026 (v20)](https://attack.mitre.org/resources/updates/): release date and per-domain counts
- [ATT&CK Updates, April 2026 (v19)](https://attack.mitre.org/resources/updates/updates-april-2026/): Defense Evasion split and technique revocations
- [Enterprise tactics](https://attack.mitre.org/tactics/enterprise/): tactic IDs and goals
- [CISA, Best Practices for MITRE ATT&CK Mapping (January 2023)](https://www.cisa.gov/sites/default/files/2023-01/Best%20Practices%20for%20MITRE%20ATTCK%20Mapping.pdf): mapping method, mistakes and biases
- [mitreattack-python documentation](https://mitreattack-python.readthedocs.io/en/latest/mitre_attack_data/mitre_attack_data.html): API used in section 12
- Code in sections 10 and 12 was run against the ATT&CK v20 Enterprise data on 4 November 2026.

---

<div align="center">

**Author / Gresa Hisa**

</div>
