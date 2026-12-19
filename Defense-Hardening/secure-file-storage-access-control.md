# Secure File Storage and Access Monitoring on Linux

Author: Gresa Hisa

## Overview

This capstone explored Linux groups, filesystem ACLs, auditd, rsyslog, and an Apache/PHP monitoring page. Globex Financial was the fictional organization in the assignment, not a claim about an actual company's incident.

> The supplied notes report implementation and reboot checks but include no supporting output. This document adds a corrected implementation outline. Revised examples have not been executed or verified in this session.

## Architecture

| Component | Intended purpose |
|---|---|
| Users and groups | Identify authorized project members |
| ACLs | Enforce access to project data |
| auditd | Record selected filesystem activity |
| Log collection | Route and retain events |
| Protected dashboard | Display a limited read-only event view |

Protected resources: `/data/projectA` and `/data/projectB`.

## 1. Permission Model

| Role | Directories | Regular files |
|---|---|---|
| Owner | Read, write, traverse | Read, write |
| Project group | Read, traverse | Read |
| Other users | No access | No access |

Directory traversal requires execute permission. The original `r--` group ACL on a directory does not implement the intended ability to enter it and read files beneath it.

### Revised example for fresh directories

Assumes project groups already exist. Review ownership and existing contents before changing permissions.

```bash
sudo install -d -m 0700 /data/projectA /data/projectB
sudo setfacl -m u::rwx,g::---,g:projectA:r-x,m::r-x,o::--- /data/projectA
sudo setfacl -m u::rwx,g::---,g:projectB:r-x,m::r-x,o::--- /data/projectB
sudo setfacl -d -m u::rwx,g::---,g:projectA:r-x,m::r-x,o::--- /data/projectA
sudo setfacl -d -m u::rwx,g::---,g:projectB:r-x,m::r-x,o::--- /data/projectB
getfacl /data/projectA /data/projectB
```

Running these commands through sudo creates root-owned directories. Set ownership deliberately if another owner is intended. Verify actual project-group membership.

Default ACLs affect new content, not all existing files. File creation mode and ACL masks affect effective permissions; inspect representative new files and subdirectories.

## 2. Shell History

The original project configured history limits of 10 commands for senior analysts and 50 for other users, for example:

```bash
export HISTSIZE=10
export HISTFILESIZE=10
```

These are Bash convenience settings, not a reliable audit trail. History can be altered, disabled, omitted, or bypassed. Short limits also discard context. Use separately managed event collection for security accountability.

## 3. Audit Rules

The original notes record:

```bash
sudo auditctl -w /data/projectA -p wa -k project_access
sudo auditctl -w /data/projectB -p wa -k project_access
```

These watches request write and attribute-change auditing. They do not select only unauthorized activity. Review event outcomes and identities to distinguish permitted actions from failures.

### Proposed persistence

On a system using the standard audit rule loader, place reviewed rules in `/etc/audit/rules.d/project-access.rules`:

```text
-w /data/projectA -p wa -k project_access
-w /data/projectB -p wa -k project_access
```

Load and inspect:

```bash
sudo augenrules --load
sudo auditctl -l
sudo ausearch -k project_access -i
```

Validate compatibility and event coverage with the installed audit stack. Runtime auditctl rules alone should not be assumed to survive reboot.

## 4. Logging Pipeline

The original report names `/var/log/security_violations.log` as a destination populated through rsyslog. No forwarding configuration was supplied, so this pipeline cannot be reproduced from the notes alone. Installing rsyslog does not automatically forward auditd events there.

A dedicated file on the same machine is local aggregation. Centralized logging requires a separate collector or equivalent managed service.

Document the source, event filtering, correlation of audit records, rotation, retention, and access permissions. Preserve original records rather than treating every watched event as a violation.

## 5. Read-only Dashboard

The original PHP example used a shell command to print a log without HTML escaping. A revised page should read only a dedicated export and escape its contents.

The following illustrative version displays at most 64 KiB. The export must be populated separately by a reviewed collector; the audit rules above do not create it.

```php
<?php
declare(strict_types=1);
header('Content-Type: text/html; charset=UTF-8');
header('Cache-Control: no-store');
header('X-Content-Type-Options: nosniff');

$path = '/var/lib/project-monitor/recent-events.log';
$text = @file_get_contents($path, false, null, 0, 65536);
if ($text === false) {
    http_response_code(503);
    echo 'Monitoring data unavailable.';
    exit;
}
echo '<!doctype html><html lang="en"><meta charset="utf-8">';
echo '<title>Project Audit Events</title><h1>Project Audit Events</h1><pre>';
echo htmlspecialchars($text, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8');
echo '</pre></html>';
```

This displays the beginning of the bounded export, so the collector must manage ordering and size. It is a page snapshot, not live streaming.

### Required deployment controls

- Restrict access through web-server authentication/authorization or a verified local-only deployment.
- Visiting localhost does not prove Apache listens only on loopback.
- Give the web process read access only to the intended export.
- Prevent the web process from modifying the export, collector, or audit configuration.
- Protect remote access in transit and review exposed log data for sensitive information.

## 6. Verification Plan

These are proposed checks, not newly completed results.

| Test | Expected evidence |
|---|---|
| Project member reads test file | Read succeeds |
| Read-only member writes | Write fails |
| Unrelated user traverses directory | Access fails |
| New file/subdirectory created | Effective ACL matches policy |
| Denied write attempted | Relevant audit event appears |
| HTML-like event text displayed | Text is escaped |
| Unauthorized dashboard request | Access denied |
| System rebooted | Effective ACLs and loaded rules checked again |

Useful commands:

```bash
getfacl /data/projectA /data/projectB
sudo auditctl -l
sudo ausearch -k project_access -i
systemctl status auditd
systemctl status apache2
```

## Lessons Learned

This project combines prevention, evidence collection, and visibility. Its main improvements are directory traversal permissions, an explicit event pipeline, and a protected dashboard. Enterprise-readiness would require further validation of reliability, access controls, retention, and operational failure handling.

---

<div align="center">

**Author / Gresa Hisa**

</div>
