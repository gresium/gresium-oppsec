# Domain Reconnaissance and CDN Edge Observations

Author: Gresa Hisa

## Overview

This project examined `securedefense.ch`, identified as author-owned in the original report, using WHOIS, DNS queries, public search, Recon-ng, and Nmap.

> These are historical notes, not a current domain assessment. Registration details, DNS settings, addresses, and scan findings have not been rechecked. Original full output was not supplied.

## Scope

The objective was to gather publicly visible information and understand the difference between a CDN edge and the underlying origin server. Domain ownership does not automatically authorize testing of a provider's shared infrastructure; future testing should define the permitted application and infrastructure scope explicitly.

## 1. Registration Information

```bash
whois securedefense.ch
```

| Attribute | Value reported in notes |
|---|---|
| Registrar | Hostpoint AG |
| Nameservers | `ed.ns.cloudflare.com`, `gracie.ns.cloudflare.com` |
| DNSSEC | Reported as not enabled |
| Registration date | Reported as `2025-11-18` |

These values are unverified historical observations. Retain authoritative output before using registration dates or DNSSEC status in a formal finding.

## 2. DNS Queries

```bash
nslookup securedefense.ch
nslookup -type=ns securedefense.ch
dig securedefense.ch NS
dig securedefense.ch MX
dig securedefense.ch ANY
```

The report records IPv4 addresses `172.67.160.54` and `104.21.89.140`, plus Cloudflare-associated IPv6 addresses and nameservers.

The results were consistent with a Cloudflare-facing deployment. They do not establish that every record is proxied, the origin is undiscoverable, or specific WAF/TLS settings are enabled. An ANY query is not a complete export of a DNS zone.

## 3. Zone Transfer Attempt

```bash
dig AXFR securedefense.ch @ed.ns.cloudflare.com
```

The notes record a failed transfer. This attempt did not retrieve the zone from the selected nameserver. The full response is unavailable, so the exact failure condition cannot be confirmed.

## 4. Public Search

Recorded queries:

```text
site:securedefense.ch
site:securedefense.ch inurl:login
site:securedefense.ch intitle:"index of"
"@securedefense.ch"
site:securedefense.ch ext:env
site:securedefense.ch ext:sql
```

The notes describe minimal results and no discoveries of the listed sensitive content through those searches. Unindexed assets may still exist; limited search results do not establish a secure application or complete asset inventory.

## 5. Subdomain Discovery

The original Recon-ng sequence was:

```text
marketplace install recon/domains-hosts/google_site_web
modules load recon/domains-hosts/google_site_web
set SOURCE securedefense.ch
run
```

This historical syntax was not rerun. Module availability and configuration depend on the installed version.

No indexed subdomains were recorded from the attempt. NS and ANY queries elsewhere in the notes were supplementary DNS checks, not exhaustive subdomain discovery.

## 6. Nmap Observations

Recorded commands:

```bash
nmap 104.21.89.140
nmap -A securedefense.ch
```

| Port reported | Interpretation in notes |
|---|---|
| 80/TCP | HTTP at the CDN edge |
| 443/TCP | HTTPS at the CDN edge |
| 8080/TCP | Alternative HTTP port |
| 8443/TCP | Alternative HTTPS port |

OS detection was described as inconclusive. These observations concerned the responding edge infrastructure, not a direct assessment of the origin's ports or security.

## 7. Additional Command Notes

The companion document lists further Nmap checks and Metasploit HTTP version, title, and robots.txt modules. Corresponding outputs were not supplied. A command list alone does not establish successful execution or additional findings, so none are invented here.

## Findings and Follow-up

| Observation | Defensible conclusion | Next verification |
|---|---|---|
| Cloudflare-facing addresses | Queries returned the recorded edge addresses | Inspect actual proxy configuration |
| Failed AXFR | That attempt did not retrieve the zone | Preserve authoritative response |
| Few search results | Those searches found little indexed content | Expand authorized discovery methods |
| No subdomains recorded | The documented method found none | Use multiple discovery sources |
| DNSSEC reported absent | Configuration warrants verification | Check delegation and authoritative state |

## Recommendations

- Maintain a dated inventory of domains, subdomains, and origin systems.
- Verify DNSSEC, TLS, WAF, and security headers directly.
- Check intended origin restrictions instead of assuming CDN use enforces them.
- Preserve raw output and distinguish edge observations from origin findings.
- Report “not discovered by these methods” instead of “does not exist.”

## Takeaway

The useful lesson is scope: reconnaissance of a CDN-fronted hostname provides one view of the deployment. A careful report explains that view and its limits rather than interpreting limited discoveries as proof of security.

---

<div align="center">

**Author / Gresa Hisa**

</div>
