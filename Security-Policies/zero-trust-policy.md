# Zero Trust Security Policy

> **Template.** Replace everything in `[square brackets]` with your organisation's details, delete requirements that don't apply, and adjust the example values (times, percentages, countries) to your risk appetite. Background and implementation guidance: [Zero Trust Framework Guide](../frameworks/zero-trust.md).

## Document control

| Field | Value |
| --- | --- |
| Document ID | `[ISP-ZT-001]` |
| Title | Zero Trust Security Policy |
| Version | `[1.0]` |
| Status | `[Draft / Approved]` |
| Classification | Internal |
| Owner | `[Chief Information Security Officer]` |
| Approved by | `[Executive Board / CEO]` |
| Approval date | `[YYYY-MM-DD]` |
| Effective date | `[YYYY-MM-DD]` |
| Next review | `[YYYY-MM-DD]` (at least every 12 months) |

## Contents

1. [Purpose](#1-purpose)
2. [Scope](#2-scope)
3. [Policy principles](#3-policy-principles)
4. [Roles and responsibilities](#4-roles-and-responsibilities)
5. [Data classification and access requirements](#5-data-classification-and-access-requirements)
6. [Requirements by pillar](#6-requirements-by-pillar)
7. [Access decision process](#7-access-decision-process)
8. [Privileged access](#8-privileged-access)
9. [Third-party and remote access](#9-third-party-and-remote-access)
10. [Non-human identities and AI agents](#10-non-human-identities-and-ai-agents)
11. [Legacy and operational technology systems](#11-legacy-and-operational-technology-systems)
12. [Exceptions](#12-exceptions)
13. [Monitoring, metrics and compliance](#13-monitoring-metrics-and-compliance)
14. [Violations](#14-violations)
15. [Review and maintenance](#15-review-and-maintenance)
16. [Related documents and requirements](#16-related-documents-and-requirements)
17. [Definitions](#17-definitions)
- [Appendix A: Control mapping](#appendix-a-control-mapping)
- [Appendix B: Exception request form](#appendix-b-exception-request-form)
- [Appendix C: Maturity targets](#appendix-c-maturity-targets)
- [Appendix D: Change log](#appendix-d-change-log)

The key words **must**, **must not**, **should** and **may** in this policy are to be read as follows: *must / must not* are mandatory; *should* is expected unless an approved reason exists; *may* is optional.

---

## 1. Purpose

This policy establishes Zero Trust as the security model for all access to `[Organisation]` information and systems. It ensures that:

- no user, device, workload or network is trusted by default because of its location or ownership;
- every access request is authenticated, authorised and encrypted, based on identity, device health, context and data sensitivity;
- access is limited to what is needed, for as long as it is needed;
- the organisation operates on the assumption that a breach may already have occurred, and limits and detects its impact.

## 2. Scope

This policy applies to:

| In scope | Includes |
| --- | --- |
| **People** | Employees, apprentices, contractors, consultants, partners, vendors and any other person given access |
| **Non-human identities** | Service accounts, API keys, workloads, CI/CD pipelines, bots and AI agents |
| **Devices** | Organisation-owned and personal devices (BYOD), servers, virtual machines, containers, mobile devices, IoT |
| **Networks** | Office, data centre, cloud, home and public networks, VPN and remote access |
| **Applications and workloads** | On-premises, cloud (IaaS/PaaS) and SaaS applications, APIs |
| **Data** | All information created, processed or stored by or for `[Organisation]`, in any location |
| **Operational technology** | `[Include / exclude]` industrial and building control systems (see section 11) |

Where this policy conflicts with a law or regulation, the law or regulation takes precedence and the CISO must be informed.

## 3. Policy principles

All systems and processes in scope must follow these principles:

| # | Principle | Meaning |
| --- | --- | --- |
| P1 | **Never trust, always verify** | Network location, ownership or past access never grants access on its own |
| P2 | **Verify explicitly** | Every request is decided using identity, authentication strength, device posture, risk, context and data classification |
| P3 | **Least privilege** | Access is the minimum needed, granted just in time, and expires |
| P4 | **Per-session access** | Access to one resource does not grant access to another; sessions are time-limited and can be revoked |
| P5 | **Assume breach** | Systems are segmented, traffic is encrypted, and all access is logged and monitored |
| P6 | **Policy-driven and automated** | Access rules are defined centrally, version-controlled and enforced automatically wherever possible |

## 4. Roles and responsibilities

| Role | Responsibilities |
| --- | --- |
| **Executive board** | Approves this policy and the Zero Trust programme; accepts residual risk above `[threshold]` |
| **CISO (policy owner)** | Owns the policy and programme; approves exceptions; reports maturity and metrics to the board |
| **Zero Trust programme lead / architecture board** | Maintains the roadmap and reference architecture; approves changes to access policies |
| **Identity and access management team** | Operates the identity provider, MFA, SSO, PAM and identity governance |
| **Endpoint team** | Operates device management, compliance baselines and EDR |
| **Network and cloud team** | Operates ZTNA, segmentation, encryption in transit and cloud network controls |
| **Application owners** | Integrate applications with central identity; maintain flow maps; classify application data with data owners |
| **Data owners** | Classify data; approve access to Confidential and Restricted data; review access |
| **Security operations (SOC)** | Monitors access decisions and alerts; runs response playbooks |
| **All users** | Use approved devices and authentication methods; protect credentials; report suspected compromise immediately |
| **Third parties** | Comply with this policy and contractual security terms for any access granted |

### RACI for key activities

R = Responsible, A = Accountable, C = Consulted, I = Informed

| Activity | CISO | ZT lead | IAM | Endpoint | Network | App owner | Data owner | SOC |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Approve access policy changes | A | R | C | C | C | C | C | I |
| Classify data | I | I | I | I | I | C | A/R | I |
| Grant access to Restricted data | I | I | R | I | I | C | A | I |
| Enforce device compliance | A | C | C | R | I | I | I | I |
| Segment networks | A | C | I | I | R | C | I | C |
| Respond to high-risk access events | A | I | C | C | C | I | I | R |
| Approve exceptions | A | R | C | C | C | C | C | I |

## 5. Data classification and access requirements

Access requirements are set by the classification of the data a resource holds. Every application and data store must have an assigned classification. When a resource holds mixed data, the highest classification applies.

| Requirement | Public | Internal | Confidential | Restricted |
| --- | --- | --- | --- | --- |
| Example data | Website, press releases | Intranet, internal procedures | Customer data, contracts, personal data | Payroll, health data, credentials, crown-jewel IP, security configuration |
| Authentication | None required for read access | MFA (any approved method) | Phishing-resistant MFA | Phishing-resistant MFA |
| Re-authentication after | 24 hours | 12 hours | 4 hours | 1 hour |
| Device | Any | Any; unmanaged devices browser-only, no download or sync | Managed, compliant, EDR healthy | Managed, compliant, EDR healthy; admin tasks only from a privileged access workstation |
| User / sign-in risk allowed | Low or medium | Low or medium | Low | Low |
| Location | Any | Approved countries `[list]` | Approved countries | Approved countries |
| Access approval | None | Role-based, automatic | Data owner approved role | Data owner approval per person; reviewed every 6 months |
| Encryption at rest | Optional | Required | Required | Required, organisation-managed keys |
| Data loss prevention | No | Monitor | Block external sharing to unapproved destinations | Block, with alerts to SOC |
| Logging | Standard | All access decisions | All access decisions + data access | All access decisions + data access + privileged session recording |

High user or sign-in risk blocks access at every classification level.

*These values are implemented in the example policy-as-code in the [framework guide, section 14](../frameworks/zero-trust.md#14-policy-as-code-with-opa). Keep both in sync.*

## 6. Requirements by pillar

Requirement IDs are referenced by audits, exceptions and Appendix A. The **Target** column shows the CISA Zero Trust Maturity Model stage the requirement supports (Initial, Advanced or Optimal).

### 6.1 Identity (ID)

| ID | Requirement | Target |
| --- | --- | --- |
| ID-01 | Every person, service, device and workload must have a unique identity in an authoritative source. Shared accounts must not be used, except approved break-glass accounts (PA-05). | Initial |
| ID-02 | All applications that support SAML or OpenID Connect must use single sign-on through the central identity provider `[name]`. New applications must support it to be approved. | Initial |
| ID-03 | MFA must be required for all access to non-public resources. | Initial |
| ID-04 | Phishing-resistant MFA (FIDO2 security keys, passkeys or smart cards) must be required for Confidential and Restricted data, all privileged access and all administrative remote access. | Advanced |
| ID-05 | SMS and voice calls must not be used as MFA methods for privileged accounts and should be phased out for all users. Push-based MFA must use number matching. | Initial |
| ID-06 | Authentication protocols that cannot enforce MFA (legacy authentication) must be blocked. | Initial |
| ID-07 | Passwords, where still used, must follow NIST SP 800-63B: long passphrases, screening against known-breached passwords, and no forced periodic changes without evidence of compromise. | Initial |
| ID-08 | Joiner, mover and leaver processes must be automated from the HR system. Access of leavers must be removed within `[4 hours]` of termination; movers lose access that is no longer needed within `[5 working days]`. | Advanced |
| ID-09 | User and sign-in risk must be evaluated for every session. High risk must block access; medium risk must trigger step-up verification and the limits in section 5. | Advanced |
| ID-10 | Access rights must be reviewed: privileged access quarterly, Restricted every 6 months, Confidential and Internal annually. Unconfirmed access must be removed. | Initial |
| ID-11 | Access must be granted to groups or roles, not to individuals directly, except where a data owner approves otherwise for Restricted data. | Initial |

### 6.2 Devices (DV)

| ID | Requirement | Target |
| --- | --- | --- |
| DV-01 | Every device that accesses non-public resources must be identified. Organisation-owned devices must be registered in the device management system `[name]`. | Initial |
| DV-02 | Managed devices must meet the compliance baseline: supported operating system, disk encryption, EDR installed and healthy, host firewall on, screen lock, and critical patches applied within `[14 days]`. | Initial |
| DV-03 | Device compliance and EDR health must be an input to every access decision for Internal and above (section 5). | Advanced |
| DV-04 | Personal and unmanaged devices may access Public and Internal resources only, through a browser or protected app, with download and sync of data blocked. | Initial |
| DV-05 | Lost or stolen devices must be reported immediately; access tokens must be revoked and, for managed devices, a remote wipe triggered within `[1 hour]` of the report. | Initial |
| DV-06 | Servers and workloads must be built from hardened, approved images and monitored for configuration drift. | Advanced |
| DV-07 | A device on which EDR reports a compromise must lose access automatically until it is investigated and cleared. | Advanced |

### 6.3 Networks (NW)

| ID | Requirement | Target |
| --- | --- | --- |
| NW-01 | Being connected to an organisation network, Wi-Fi or VPN must not, on its own, grant access to any resource. | Initial |
| NW-02 | All network traffic, including internal and east-west traffic, must be encrypted in transit using TLS 1.2 or higher (TLS 1.3 preferred) or an equivalent approved protocol. | Advanced |
| NW-03 | Private applications must be published through ZTNA or an identity-aware proxy. Full network-level VPN access must be limited to approved use cases and require phishing-resistant MFA. | Advanced |
| NW-04 | Networks must be segmented at minimum into user, server, management, guest and (if present) OT segments. Traffic between segments must be denied by default and allowed only for documented flows. | Initial |
| NW-05 | Systems holding Restricted data must be microsegmented, with only allow-listed flows permitted. | Advanced |
| NW-06 | Administrative interfaces must not be reachable from the internet or from user segments; they must be reachable only from the management segment or privileged access workstations. | Initial |
| NW-07 | Outbound internet traffic from servers must be denied by default, with exceptions for named destinations. DNS must be filtered against known-malicious domains. | Advanced |
| NW-08 | Flow logs must be collected at segment boundaries and for all Restricted systems. | Advanced |

### 6.4 Applications and workloads (AW)

| ID | Requirement | Target |
| --- | --- | --- |
| AW-01 | An application inventory must be maintained, recording for each application its owner, data classification, users and integration with central identity. | Initial |
| AW-02 | Applications must authenticate users through the central identity provider and must check authorisation for every request, never relying on network location. | Advanced |
| AW-03 | Service-to-service communication must be mutually authenticated (for example mTLS or signed tokens from a workload identity system). Static, long-lived secrets must not be stored in code or configuration files. | Advanced |
| AW-04 | Secrets that cannot yet be eliminated must be stored in the approved vault `[name]` and rotated at least every `[90 days]` or automatically. | Initial |
| AW-05 | Software developed or configured by `[Organisation]` must follow the secure development lifecycle: code review, automated security testing (SAST, dependency scanning), and remediation of critical vulnerabilities in internet-facing systems within `[7 days]`. | Advanced |
| AW-06 | Only approved SaaS applications may be used for Internal data and above. Approved SaaS must use SSO and be monitored for security posture. | Initial |
| AW-07 | Access policies must be enforced as close to the application as possible (proxy, gateway, service mesh or the application itself). | Advanced |

### 6.5 Data (DA)

| ID | Requirement | Target |
| --- | --- | --- |
| DA-01 | All data must be classified under the Data Classification Standard. Confidential and Restricted data must carry a label, applied automatically where possible. | Initial |
| DA-02 | Data at Internal and above must be encrypted at rest. Restricted data must use keys managed by `[Organisation]` in an approved key management system or HSM. | Advanced |
| DA-03 | Data loss prevention must be applied to Confidential and Restricted data as defined in section 5. | Advanced |
| DA-04 | Data owners must maintain an inventory and data-flow map for Confidential and Restricted data, including where it is stored and which systems process it. | Advanced |
| DA-05 | Critical data must have backups that are immutable or offline, separated from production credentials, and tested by restore at least `[twice a year]`. | Initial |
| DA-06 | Personal data must be processed in line with applicable data protection law (section 16), including data minimisation. | Initial |

### 6.6 Visibility and analytics (VA)

| ID | Requirement | Target |
| --- | --- | --- |
| VA-01 | The following must be logged centrally: identity provider sign-ins, every access decision (allow and deny, with reasons), enforcement point logs, EDR telemetry, segment-boundary flow logs, cloud audit logs and privileged sessions. | Advanced |
| VA-02 | Logs must be retained for at least `[12 months]`, with at least `[90 days]` immediately searchable, and protected against modification. | Initial |
| VA-03 | All systems must synchronise time with approved time sources. | Initial |
| VA-04 | Detection rules must be mapped to MITRE ATT&CK, and coverage must be reviewed at least quarterly against relevant threats (see the [ATT&CK guide](../frameworks/mitre-attack.md)). | Advanced |
| VA-05 | Behaviour analytics and threat intelligence should feed risk signals back into access decisions. | Optimal |

### 6.7 Automation and orchestration (AO)

| ID | Requirement | Target |
| --- | --- | --- |
| AO-01 | Access policies must be managed as code or as exported configuration under version control, with peer review and automated tests before deployment. | Advanced |
| AO-02 | Changes to access policies must be tested in report-only or simulation mode before enforcement, unless they only make policy stricter in an emergency. | Initial |
| AO-03 | Provisioning and de-provisioning to applications should be automated (for example with SCIM). | Advanced |
| AO-04 | High-risk events (confirmed compromise, high user risk, device compromise) must automatically revoke active sessions and tokens within `[15 minutes]`. | Advanced |
| AO-05 | Security signals should be shared between the identity provider, endpoint, network and application layers in near real time (for example via the OpenID Shared Signals Framework). | Optimal |

### 6.8 Governance (GV)

| ID | Requirement | Target |
| --- | --- | --- |
| GV-01 | The Zero Trust programme must have a named owner, an approved roadmap and funding. | Initial |
| GV-02 | Maturity must be assessed at least annually against the CISA Zero Trust Maturity Model, with targets per pillar (Appendix C). | Initial |
| GV-03 | New systems, services and suppliers must pass an architecture and security review against this policy before going live. | Initial |
| GV-04 | All users must complete security awareness training covering MFA, phishing and reporting at onboarding and annually. Administrators must complete additional training on privileged access. | Initial |
| GV-05 | Contracts with third parties that receive access must require compliance with this policy and prompt notification of security incidents. | Initial |

## 7. Access decision process

All access to non-public resources must follow this process:

1. **Request.** A subject (user, device or service) requests access to a resource through a policy enforcement point (PEP).
2. **Collect signals.** The policy decision point (PDP) gathers: identity and group membership, authentication method and time, device identity and compliance, user and sign-in risk, location, and the resource's classification.
3. **Decide.** The PDP applies section 5 and the resource's specific rules. The default decision is **deny**.
4. **Enforce.** The PEP allows the session, with any obligations (for example read-only or no download), or denies it.
5. **Log.** Every decision is logged with the subject, resource, decision and reasons (VA-01).
6. **Re-evaluate.** The session is re-evaluated, and revoked if necessary, when its maximum age is reached or when a relevant signal changes: account disabled, password or MFA changed, risk raised, device non-compliant, or location changed.

```mermaid
flowchart LR
    S["Subject"] --> PEP["Enforcement point"]
    PEP --> PDP["Decision point"]
    SIG["Signals: identity, MFA, device, risk, location"] --> PDP
    CL["Data classification and entitlements"] --> PDP
    PDP -->|"allow + conditions"| PEP
    PDP -->|"deny"| PEP
    PEP -->|"session"| R["Resource"]
    PDP --> LOG["Central log"]
    LOG -.->|"risk signals"| SIG
```

## 8. Privileged access

| ID | Requirement |
| --- | --- |
| PA-01 | There must be no standing administrative privileges. Privileged roles must be activated just in time, for a maximum of `[8 hours]`, with a recorded justification. Activation of the most sensitive roles `[list]` must require approval by a second person. |
| PA-02 | Administrators must use separate privileged accounts that are not used for email, web browsing or everyday work. |
| PA-03 | Privileged tasks on Restricted systems and identity infrastructure must be performed from privileged access workstations or an equivalent hardened, managed device. |
| PA-04 | Privileged sessions to Restricted systems must be recorded, and all privileged activity must be logged centrally. |
| PA-05 | No more than `[2]` break-glass accounts may exist. They must use phishing-resistant authentication, have credentials stored securely offline, trigger an immediate alert on any use, and be tested `[quarterly]`. |
| PA-06 | Identity infrastructure (identity provider, directory services, PAM, key management) must be treated as the highest tier and administered only from its own dedicated accounts and devices. |

## 9. Third-party and remote access

| ID | Requirement |
| --- | --- |
| TP-01 | Third parties must use individual identities (guest or dedicated accounts) with MFA. Shared vendor accounts are prohibited. |
| TP-02 | Third-party access must be limited to named applications or systems through ZTNA or a brokered session. Network-level VPN access for third parties is prohibited except by exception. |
| TP-03 | Third-party access must have an end date not more than `[6 months]` ahead, be sponsored by a named internal owner, and be reviewed at least quarterly. |
| TP-04 | Remote access by employees must meet the same requirements as on-site access; no additional trust is given to office networks. |

## 10. Non-human identities and AI agents

| ID | Requirement |
| --- | --- |
| NH-01 | Every non-human identity (service account, API key, workload identity, bot, AI agent) must have a named human owner and a documented purpose, and must be recorded in the identity inventory. |
| NH-02 | Non-human identities must have only the permissions needed for their purpose and must not be able to sign in interactively unless approved. |
| NH-03 | Short-lived credentials (workload identity, managed identities, tokens) must be preferred over static secrets. Static secrets must follow AW-04. |
| NH-04 | Use of non-human identities must be monitored for anomalies, such as use from new locations or outside expected patterns. |
| NH-05 | AI agents must use their own identity, never a person's shared credentials, and must be limited to approved tools and data. |
| NH-06 | AI agents must treat retrieved content (web pages, emails, documents, tool output) as untrusted input and must not take high-impact actions (payments, deletions, permission or configuration changes, external communications) without human approval. |
| NH-07 | All AI agent actions and tool calls must be logged with the agent identity and the person or process it acts for. |

## 11. Legacy and operational technology systems

Systems that cannot meet this policy directly must be protected with compensating controls and recorded as exceptions (section 12).

| ID | Requirement |
| --- | --- |
| LG-01 | Systems that cannot support modern authentication must be placed behind an enforcement point (identity-aware proxy, ZTNA connector or jump host) that applies section 5. |
| LG-02 | Such systems must be isolated in dedicated segments with allow-listed flows only, and monitored more closely. |
| LG-03 | Each legacy system must have a documented replacement or upgrade plan with a target date. |
| OT-01 | OT environments must be separated from IT networks using zones and conduits (aligned with IEC 62443), with no direct internet access. |
| OT-02 | Remote access to OT, including by vendors, must be brokered, time-limited, approved per session and recorded. |
| OT-03 | Controls in OT environments must be tested for safety and availability impact before enforcement; passive monitoring should be preferred where active controls could disrupt operations. |

## 12. Exceptions

Exceptions are permitted only where a requirement cannot be met for a documented business or technical reason.

1. The requester submits the form in **Appendix B**, including compensating controls and an end date.
2. The ZT programme lead assesses the risk; the CISO approves or rejects. Exceptions with residual risk above `[threshold]` require executive approval.
3. Exceptions must be time-limited: maximum `[6 months]`, renewable once after re-assessment. No permanent exceptions.
4. All exceptions are recorded in the exception register and reviewed at least `[quarterly]`.
5. Expired exceptions are closed; if the requirement is still not met, access may be removed.

## 13. Monitoring, metrics and compliance

Compliance with this policy is measured continuously and reported to the CISO `[monthly]` and to the executive board `[quarterly]`.

| Metric | Linked requirement | Target |
| --- | --- | --- |
| % of users with phishing-resistant MFA registered | ID-04 | `[100% of admins; 90% of all users]` |
| Legacy-authentication sign-ins per month | ID-06 | 0 |
| Standing privileged role assignments (excluding break-glass) | PA-01 | 0 |
| Median time to remove leaver access | ID-08 | `[< 4 hours]` |
| % of devices managed and compliant | DV-02 | `[> 95%]` |
| % of endpoints with healthy EDR | DV-02, DV-07 | `[> 98%]` |
| % of private applications published via ZTNA | NW-03 | `[> 90%]` |
| % of Restricted systems under default-deny segmentation | NW-05 | 100% |
| % of applications on central SSO | ID-02 | `[> 95%]` |
| % of Confidential and Restricted data labelled | DA-01 | `[> 90%]` |
| % of access decisions logged centrally | VA-01 | 100% |
| Median time from high-risk event to session revocation | AO-04 | `[< 15 minutes]` |
| Open exceptions past their end date | Section 12 | 0 |

Compliance is verified through automated reporting, internal audit `[annually]`, and technical testing such as adversary emulation and penetration tests.

## 14. Violations

Violations of this policy must be reported to `[security@organisation]` or the SOC. Depending on severity, violations may result in removal of access, disciplinary action under `[HR policy]`, or contractual measures for third parties. Deliberately bypassing access controls (for example sharing MFA devices, disabling EDR, or using unapproved tunnels) is a serious violation.

## 15. Review and maintenance

This policy must be reviewed:

- at least every 12 months;
- after any major security incident;
- after significant changes to the organisation, its technology or applicable laws;
- when the frameworks it relies on release major updates (for example NIST SP 800-207 or the CISA Zero Trust Maturity Model).

Changes are proposed by the ZT programme lead, reviewed by the architecture board and approved by the CISO; material changes require executive approval. All changes are recorded in Appendix D.

## 16. Related documents and requirements

### Internal documents

- [Zero Trust Framework Guide](../frameworks/zero-trust.md): background, architecture and implementation guidance
- [MITRE ATT&CK Guide](../frameworks/mitre-attack.md): threat-informed detection and coverage
- `[Information Security Policy]`
- `[Data Classification Standard]`
- `[Acceptable Use Policy]`
- `[Incident Response Plan]`
- `[Privileged Access Management Standard]`
- `[Secure Development Standard]`
- `[Supplier Security Policy]`

### Standards and regulations this policy supports

Apply only those relevant to `[Organisation]`. This list is for orientation and is not legal advice.

| Source | Relevance |
| --- | --- |
| NIST SP 800-207 | Reference definition of Zero Trust architecture and tenets |
| CISA Zero Trust Maturity Model v2.0 | Pillars and maturity stages used in section 6 and Appendix C |
| ISO/IEC 27001:2022 | Annex A controls on access, identity, networks, logging and cryptography (Appendix A) |
| NIST Cybersecurity Framework 2.0 | Govern, Identify, Protect, Detect, Respond and Recover outcomes (Appendix A) |
| EU NIS2 Directive, Article 21 | Risk-management measures including access control, asset management, cryptography and multi-factor or continuous authentication |
| EU DORA | ICT risk management for financial entities, including access control and strong authentication |
| Swiss Federal Act on Data Protection (FADP / nDSG) | Appropriate technical and organisational data security measures |
| Swiss Information Security Act (ISA / ISG) | Information security for federal bodies; reporting of cyberattacks by critical infrastructure operators |
| EU GDPR | Security of processing personal data, where it applies |

## 17. Definitions

| Term | Definition |
| --- | --- |
| **Access decision** | The allow or deny result of evaluating a request against this policy |
| **Break-glass account** | An emergency account used only when normal administrative access fails |
| **Data owner** | The person accountable for a set of data and for approving access to it |
| **EDR** | Endpoint Detection and Response software that detects and responds to threats on devices |
| **Just-in-time (JIT) access** | Privileges granted only when needed and removed automatically after a set time |
| **Legacy authentication** | Authentication protocols that cannot enforce MFA |
| **Managed device** | A device enrolled in `[Organisation]`'s device management and meeting the compliance baseline |
| **Microsegmentation** | Fine-grained segmentation that controls traffic between individual workloads or small groups |
| **Non-human identity** | An identity used by software rather than a person: service accounts, API keys, workloads, bots, AI agents |
| **Phishing-resistant MFA** | Authentication that cannot be relayed by a phishing site, such as FIDO2 security keys, passkeys or smart cards |
| **Policy decision point (PDP)** | The component that decides whether a request is allowed |
| **Policy enforcement point (PEP)** | The component that allows or blocks traffic according to the PDP's decision |
| **Privileged access workstation (PAW)** | A hardened device used only for administrative tasks |
| **ZTNA** | Zero Trust Network Access: per-application access brokered after identity and device checks, instead of network-level access |

---

## Appendix A: Control mapping

Maps requirement groups to the main frameworks for audits and gap analysis. Verify control references against the current version of each standard during formal audits.

| Requirements | NIST SP 800-207 tenets | CISA ZTMM pillar | ISO/IEC 27001:2022 Annex A | NIST CSF 2.0 | NIS2 Art. 21(2) |
| --- | --- | --- | --- | --- | --- |
| ID-01 to ID-11 | 3, 4, 6 | Identity | 5.15, 5.16, 5.17, 5.18, 8.5 | PR.AA | (i), (j) |
| PA-01 to PA-06 | 3, 6 | Identity | 5.18, 8.2, 8.18 | PR.AA | (i), (j) |
| DV-01 to DV-07 | 5 | Devices | 5.9, 8.1, 8.7, 8.8, 8.9 | ID.AM, PR.PS | (e), (i) |
| NW-01 to NW-08 | 2 | Networks | 8.20, 8.21, 8.22, 8.24 | PR.IR, PR.DS | (h) |
| AW-01 to AW-07 | 1, 4, 6 | Applications and workloads | 5.23, 8.25, 8.26, 8.28, 8.29 | PR.PS, ID.AM | (e) |
| DA-01 to DA-06 | 1, 4 | Data | 5.12, 5.13, 5.34, 8.12, 8.13, 8.24 | PR.DS | (h) |
| VA-01 to VA-05 | 5, 7 | Visibility and analytics | 8.15, 8.16, 8.17 | DE.CM, DE.AE | (b), (f) |
| AO-01 to AO-05 | 4, 6 | Automation and orchestration | 5.26, 8.9, 8.32 | RS.MI, PR.PS | (b) |
| GV-01 to GV-05 | All | Governance | 5.1, 5.2, 5.19, 5.20, 6.3 | GV.PO, GV.RR, GV.SC, PR.AT | (a), (d), (f), (g) |
| TP-01 to TP-04 | 3, 4 | Identity, Networks | 5.19, 5.20, 6.7 | GV.SC, PR.AA | (d), (i) |
| NH-01 to NH-07 | 1, 3, 4 | Identity, Applications and workloads | 5.16, 5.17, 8.2 | PR.AA | (i) |
| LG-01 to LG-03, OT-01 to OT-03 | 2, 5 | Networks, Devices | 8.20, 8.22 | PR.IR | (e) |

## Appendix B: Exception request form

| Field | Entry |
| --- | --- |
| Request ID | `[EXC-YYYY-NNN]` |
| Requester (name, role) | |
| System / application affected | |
| Data classification | Public / Internal / Confidential / Restricted |
| Requirement(s) not met (IDs) | |
| Reason the requirement cannot be met | |
| Business impact if the exception is refused | |
| Risk description (what could go wrong, how likely, how bad) | |
| Compensating controls in place | |
| Plan to become compliant (steps and dates) | |
| Requested end date (maximum `[6 months]`) | |
| ZT programme lead assessment | Low / Medium / High residual risk |
| Decision | Approved / Rejected |
| Approved by (name, date) | |
| Next review date | |

## Appendix C: Maturity targets

Fill in the current stage from the annual assessment (GV-02) and set targets with the board. Stages: Traditional, Initial, Advanced, Optimal.

| Pillar / capability | Current `[YYYY]` | Target year 1 | Target year 2 | Target year 3 |
| --- | --- | --- | --- | --- |
| Identity | | `[Initial]` | `[Advanced]` | `[Advanced]` |
| Devices | | `[Initial]` | `[Advanced]` | `[Advanced]` |
| Networks | | `[Initial]` | `[Initial]` | `[Advanced]` |
| Applications and workloads | | `[Initial]` | `[Advanced]` | `[Advanced]` |
| Data | | `[Initial]` | `[Initial]` | `[Advanced]` |
| Visibility and analytics | | `[Initial]` | `[Advanced]` | `[Advanced]` |
| Automation and orchestration | | `[Initial]` | `[Initial]` | `[Advanced]` |
| Governance | | `[Initial]` | `[Advanced]` | `[Advanced]` |

### Suggested year-one priorities

1. ID-02, ID-03, ID-05, ID-06: central SSO, MFA everywhere, no legacy authentication.
2. PA-01, PA-02, PA-05: remove standing admin rights; break-glass accounts in place.
3. DV-01, DV-02: device inventory and compliance baseline.
4. NW-04, NW-06: basic segmentation; admin interfaces off user networks and the internet.
5. VA-01, VA-02: central logging of sign-ins and access decisions.
6. DA-01, DA-05: data classification and tested immutable backups.

## Appendix D: Change log

| Version | Date | Author | Change | Approved by |
| --- | --- | --- | --- | --- |
| 1.0 | `[YYYY-MM-DD]` | `[Name]` | Initial version | `[Name]` |
| | | | | |

---

<div align="center">

**Author | Gresa Hisa**

</div>
