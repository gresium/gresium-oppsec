# Zero Trust: Framework Guide

**

This guide explains what Zero Trust is, the frameworks that define it, and how to implement it step by step. It is the "why and how" companion to the [Zero Trust Security Policy](../policies/zero-trust-policy.md), which states what an organisation *must* do.

## Contents

**Part 1: Understanding Zero Trust**

1. [What Zero Trust is](#1-what-zero-trust-is)
2. [A short history](#2-a-short-history)
3. [The seven NIST tenets](#3-the-seven-nist-tenets)
4. [The logical architecture](#4-the-logical-architecture)
5. [The trust algorithm](#5-the-trust-algorithm)
6. [Deployment approaches and building blocks](#6-deployment-approaches-and-building-blocks)

**Part 2: The frameworks**

7. [The frameworks compared](#7-the-frameworks-compared)
8. [CISA Zero Trust Maturity Model in depth](#8-cisa-zero-trust-maturity-model-in-depth)
9. [US DoD Zero Trust Strategy and NSA guidelines](#9-us-dod-zero-trust-strategy-and-nsa-guidelines)
10. [UK NCSC design principles](#10-uk-ncsc-design-principles)

**Part 3: Implementing Zero Trust**

11. [The five-step method](#11-the-five-step-method)
12. [Roadmap by phase](#12-roadmap-by-phase)
13. [Designing access policies](#13-designing-access-policies)
14. [Policy as code with OPA](#14-policy-as-code-with-opa)
15. [Microsegmentation in practice](#15-microsegmentation-in-practice)
16. [Hard cases](#16-hard-cases)

**Part 4: Measuring and improving**

17. [How Zero Trust disrupts real attacks](#17-how-zero-trust-disrupts-real-attacks)
18. [Measuring progress](#18-measuring-progress)
19. [Common pitfalls](#19-common-pitfalls)
20. [Glossary](#20-glossary)
21. [Sources and further reading](#21-sources-and-further-reading)

---

# Part 1: Understanding Zero Trust

## 1. What Zero Trust is

Zero Trust is a security strategy built on one idea: **no user, device, network or workload is trusted by default, including those already inside the corporate network.** Every access request is verified explicitly, granted with the least privilege needed, limited to a single session, and re-evaluated when anything changes.

NIST SP 800-207 describes it as a set of ideas for making access decisions that are accurate, least-privilege and made per request, on the assumption that the network itself is already compromised. The short version people use is *"never trust, always verify."*

### Why perimeter security stopped working

Traditional security drew a hard line around the corporate network (the "castle and moat") and trusted everything inside it. That model breaks on how organisations work today:

| Old assumption | Reality now |
| --- | --- |
| Inside the firewall is safe | Attackers get in through phishing, stolen credentials or exploited edge devices, then move freely inside |
| Users work in the office | Remote and hybrid work, from home networks and personal devices |
| Applications live in our data centre | SaaS and multi-cloud: much of the data never touches the corporate network |
| VPN means trusted | A VPN gives network-level access to whole subnets, and VPN appliances are a favourite initial-access target |
| Passwords plus a firewall are enough | Stolen and phished credentials, including MFA fatigue attacks, are among the most common ways in |

Once an attacker is "inside" a flat, trusted network, nothing stops them reaching domain controllers, file servers and backups. Zero Trust removes that implicit trust so that every hop requires fresh proof.

### What Zero Trust is *not*

- **Not a product.** Vendors sell components (identity providers, ZTNA, microsegmentation). Zero Trust is the architecture and the policies that connect them.
- **Not "trust nobody, ever."** It's "verify, then grant a little access, for a short time, and keep checking."
- **Not a one-off project.** It is a multi-year programme, measured in maturity stages, not a finish line.
- **Not just networking.** Identity, devices, applications, data and monitoring matter as much as the network.

### Three working principles

| Principle | What it means in practice |
| --- | --- |
| **Verify explicitly** | Decide every request using all available signals: identity, MFA strength, device health, location, behaviour, data sensitivity |
| **Use least privilege** | Just-in-time and just-enough access; no standing admin rights; access expires |
| **Assume breach** | Segment to limit the blast radius, encrypt everything, log everything, and respond as if an attacker is already inside |

## 2. A short history

| Year | Milestone |
| --- | --- |
| 1994 | Stephen Paul Marsh's doctoral thesis on formalising trust as a computational concept, often cited as the first use of the term |
| 2004 | The Jericho Forum argues for "de-perimeterisation": security should not depend on network boundaries |
| 2010 | John Kindervag, then at Forrester, publishes the Zero Trust model and coins the modern use of the term |
| 2014 | Google describes BeyondCorp: employees reach internal apps from any network, with access based on user and device, not location |
| Aug 2020 | NIST publishes **SP 800-207, Zero Trust Architecture**, the reference definition |
| May 2021 | US Executive Order 14028 directs federal agencies toward Zero Trust |
| Jan 2022 | US OMB memo M-22-09 sets federal Zero Trust goals, including phishing-resistant MFA, to be met by end of fiscal year 2024 |
| Nov 2022 | US DoD publishes its **Zero Trust Strategy**: 7 pillars, 152 activities, target level by fiscal year 2027 |
| Apr 2023 | CISA publishes **Zero Trust Maturity Model v2.0** with a new "Initial" stage |
| Sep 2023 | NIST publishes SP 800-207A for cloud-native and multi-cloud applications |
| Jun 2025 | NIST finalises **SP 1800-35**, 19 example Zero Trust builds with 24 vendors |
| Jul 2025 | CISA publishes *Microsegmentation in Zero Trust, Part One* |
| Jan 2026 | NSA starts publishing **Zero Trust Implementation Guidelines**; the UK NCSC reviews its eight design principles |

## 3. The seven NIST tenets

NIST SP 800-207 lists seven tenets. They are the closest thing to an official definition and the best test of whether a design is actually Zero Trust.

| # | Tenet (paraphrased) | What it means in practice |
| --- | --- | --- |
| 1 | All data sources and computing services are resources | Laptops, SaaS apps, APIs, IoT devices and cloud functions all need protecting, not just servers |
| 2 | All communication is secured regardless of network location | Internal traffic gets the same encryption and authentication as internet traffic |
| 3 | Access to each resource is granted per session | Access to one app does not grant access to another; sessions expire |
| 4 | Access is decided by dynamic policy | The decision uses identity, the app, device state and behavioural and environmental signals, not a static allow list |
| 5 | The organisation monitors the integrity and security posture of all its assets | Unpatched or compromised devices are detected and treated differently |
| 6 | Authentication and authorisation are dynamic and strictly enforced before access | Every request is checked, and access can be revoked mid-session |
| 7 | The organisation collects as much information as possible about its assets, network and communications | Telemetry feeds back into better policies and detection |

## 4. The logical architecture

NIST describes Zero Trust as three logical components that separate *deciding* access from *enforcing* it.

```mermaid
flowchart LR
    subgraph CP["Control plane: decides"]
        PE["Policy Engine (PE)<br/>makes the allow / deny decision"]
        PA["Policy Administrator (PA)<br/>sets up or tears down the session"]
        PE <--> PA
    end
    S["Subject<br/>user, device or service"] -->|"1. request"| PEP["Policy Enforcement Point (PEP)<br/>gateway, proxy, agent"]
    PEP -->|"2. ask"| PA
    PA -->|"5. allow + session config"| PEP
    PEP -->|"6. access"| R["Enterprise resource"]
    subgraph IN["Policy inputs: signals"]
        direction TB
        I1["Identity management"]
        I2["Device posture and CDM"]
        I3["Threat intelligence"]
        I4["Activity logs and SIEM"]
        I5["Data access policies"]
        I6["PKI"]
        I7["Compliance requirements"]
    end
    IN -->|"3. signals"| PE
```

| Component | Role | Real-world examples |
| --- | --- | --- |
| **Policy Engine (PE)** | Makes the decision using policy and signals (the "brain") | The risk and policy engine inside an identity provider; OPA |
| **Policy Administrator (PA)** | Acts on the decision: issues tokens, opens or closes the session | The identity provider issuing a session token; a ZTNA controller |
| **Policy Enforcement Point (PEP)** | Sits in front of the resource and only lets approved sessions through | Identity-aware proxy, ZTNA connector, API gateway, service-mesh sidecar, host agent |

Together the PE and PA form the **Policy Decision Point (PDP)**. Decisions travel over a separate *control plane*; application traffic travels over the *data plane*.

### One request, step by step

1. A user on a laptop opens the payroll app. The request hits the PEP (for example a ZTNA connector).
2. The PEP asks the PDP whether to allow it.
3. The PE gathers signals: who is the user, which MFA method did they use and when, is the laptop managed and healthy, is the user's risk elevated, where is the request coming from, how sensitive is the payroll data?
4. The PE evaluates its policy and decides: allow, deny, or allow with conditions (step-up MFA, read-only, no downloads).
5. The PA tells the PEP to open a session for *this* user, to *this* app, for a limited time.
6. Traffic flows. If a signal changes (the device falls out of compliance, the user is disabled), the PDP revokes the session.

## 5. The trust algorithm

The trust algorithm is the logic inside the Policy Engine. NIST lists its inputs:

| Input | Example questions |
| --- | --- |
| Access request | Which resource, which action (read, write, admin)? |
| Subject database and history | Who is it, which groups and roles, what's their normal behaviour? |
| Asset database and observable status | Is the device known, managed, patched, encrypted, EDR running? |
| Resource policy requirements | What does this resource's data classification require? |
| Threat intelligence | Is the IP known-bad? Is there an active campaign against this app? |

NIST describes two design choices:

| Choice | Option A | Option B |
| --- | --- | --- |
| How the decision is made | **Criteria-based**: a fixed set of conditions must all be true (MFA = yes, device = compliant) | **Score-based**: signals combine into a confidence score that must pass a threshold |
| How much history it uses | **Singular**: each request judged on its own | **Contextual**: recent behaviour counts (for example, 500 downloads in 5 minutes lowers trust) |

Most organisations start criteria-based and singular (easy to explain and audit), then add contextual risk signals from their identity provider and EDR. The example in [section 14](#14-policy-as-code-with-opa) is criteria-based with a risk input.

## 6. Deployment approaches and building blocks

### NIST's three approaches

| Approach | Core idea | Fits best when |
| --- | --- | --- |
| **Enhanced identity governance** | Identity and its attributes drive every decision; enforcement in the IdP, apps and proxies | Cloud and SaaS-heavy organisations |
| **Microsegmentation** | Individual workloads or groups sit behind their own gateway or host firewall | Data centres and server estates with lots of east-west traffic |
| **Network infrastructure and software-defined perimeters** | An overlay network that only connects authenticated sessions (SDP, ZTNA) | Replacing VPNs; reaching private apps |

Real deployments combine all three. NIST also describes four deployment models for where the PEP sits: device agent/gateway, enclave gateway, resource portal, and device application sandboxing.

### Building blocks

| Capability | What it does | Zero Trust role |
| --- | --- | --- |
| Identity provider (IdP) with SSO and conditional access | Central authentication and risk-based access rules | PE + PA; main signal source |
| Phishing-resistant MFA (FIDO2/passkeys, smart cards) | Proves identity in a way phishing pages can't relay | Signal |
| Privileged access management (PAM) | Just-in-time admin rights, vaulted credentials, session recording | PA + PEP for admin access |
| Unified endpoint management (UEM/MDM) | Device inventory, configuration and compliance | Signal (device posture) |
| Endpoint detection and response (EDR) | Detects compromise on devices | Signal; automated isolation |
| ZTNA / identity-aware proxy | Per-app access to private apps without network access | PEP |
| SASE / SSE | Cloud-delivered ZTNA, secure web gateway, CASB and DLP | PEP for users and web traffic |
| Microsegmentation | Default-deny between workloads | PEP for east-west traffic |
| Service mesh and workload identity (mTLS, SPIFFE) | Service-to-service authentication and authorisation | PEP + identity for workloads |
| Data classification, DLP and encryption | Labels data and controls where it can go | Signal + enforcement at data level |
| SIEM, UEBA, SOAR | Collects logs, spots anomalies, automates response | Visibility and automation |
| Policy engine (for example OPA) | Central, testable authorisation logic | PE |

---

# Part 2: The frameworks

## 7. The frameworks compared

| Framework | Publisher | Type | Use it for |
| --- | --- | --- | --- |
| **SP 800-207**, Zero Trust Architecture (Aug 2020) | NIST (US) | Reference architecture | Definitions, tenets, components; the vocabulary everyone uses |
| **SP 800-207A** (Sep 2023) | NIST | Architecture extension | Cloud-native and multi-cloud apps: identity-tier and network-tier policies, service mesh |
| **CSWP 20**, Planning for a ZTA (May 2022) | NIST | Planning guide | Linking Zero Trust to the NIST Risk Management Framework |
| **SP 1800-35**, Implementing a ZTA (Jun 2025) | NIST NCCoE | Practice guide | 19 worked example builds with 24 vendors; real configurations and lessons learned |
| **Zero Trust Maturity Model v2.0** (Apr 2023) | CISA (US) | Maturity model | Measuring where you are and planning the next stage, per pillar |
| **Microsegmentation in Zero Trust, Part One** (Jul 2025) | CISA | Implementation guidance | Planning segmentation |
| **Zero Trust Strategy** (Nov 2022) and Reference Architecture | US DoD | Strategy + 152 activities | A very detailed activity list, useful even outside defence |
| **Zero Trust Implementation Guidelines** (from Jan 2026) | NSA | Step-by-step guidelines | Practical phases toward the DoD target level |
| **Zero Trust architecture design principles** (v1.1, reviewed Jan 2026) | NCSC (UK) | 8 principles | A short, vendor-neutral checklist for design reviews |
| **M-22-09** (Jan 2022) | US OMB | Federal mandate | Concrete goals, such as phishing-resistant MFA and encrypted internal traffic |

**How to combine them:** use NIST SP 800-207 for the concepts, CISA's maturity model to assess and set targets, NIST SP 1800-35 and the NSA guidelines for implementation detail, and the NCSC principles as a design-review checklist.

## 8. CISA Zero Trust Maturity Model in depth

The CISA model organises Zero Trust into **five pillars** plus **three cross-cutting capabilities** that apply to all of them, each assessed in **four stages**.

```mermaid
flowchart TB
    subgraph X["Cross-cutting capabilities"]
        V["Visibility and analytics"]
        A["Automation and orchestration"]
        G["Governance"]
    end
    subgraph P["Five pillars"]
        P1["Identity"]
        P2["Devices"]
        P3["Networks"]
        P4["Applications and workloads"]
        P5["Data"]
    end
    X --- P
```

### The four stages

| Stage | Meaning |
| --- | --- |
| **Traditional** | Manual configuration, static policies, siloed tools, response is manual |
| **Initial** | Starting to automate; some cross-pillar integration; policies begin to use more signals |
| **Advanced** | Automated where possible; centralised visibility and identity; policies adjust to risk |
| **Optimal** | Fully automated, just-in-time and just-enough access, continuous monitoring and real-time decisions |

### What each pillar looks like at each stage

*Summarised and simplified from CISA ZTMM v2.0. Use the original document for formal assessments.*

| Pillar | Traditional | Initial | Advanced | Optimal |
| --- | --- | --- | --- | --- |
| **Identity** | Passwords or basic MFA; separate identity stores; manual access reviews | MFA broadly deployed; identity stores starting to integrate | Phishing-resistant MFA rolling out; consolidated identity; automated risk assessment | Continuous validation with phishing-resistant MFA everywhere; real-time risk analytics |
| **Devices** | Manual inventory; little compliance checking | Automated inventory starting; some compliance enforcement | Most devices under management; compliance enforced in access decisions | Continuous, real-time device risk assessment feeding every decision |
| **Networks** | Large perimeter; flat internal networks; limited encryption | Critical workloads start to be isolated; more traffic encrypted | Expanded micro-perimeters; most internal traffic encrypted | Fully distributed micro-perimeters; just-in-time connectivity; everything encrypted |
| **Applications and workloads** | Access based mostly on network location; apps tested occasionally | Some apps integrated with central identity; basic threat protection | Access uses context (device, risk); apps reachable securely without VPN | Continuous authorisation per request; security built into the development pipeline |
| **Data** | Manual inventory; static access; limited encryption | Inventory and classification started; some encryption at rest | Automated inventory and labelling; DLP enforced; all data at rest encrypted | Continuous inventory; dynamic just-in-time data access; encryption of data in use where possible |
| **Visibility and analytics** | Logs scattered and reviewed manually | Logs centralised for some pillars | Cross-pillar correlation; anomaly detection | Continuous analytics across the whole enterprise driving policy |
| **Automation and orchestration** | Manual policy changes and response | Some scripted provisioning and response | Policy and response largely automated | Fully automated, self-adjusting policies |
| **Governance** | Policies written per system, enforced manually | Enterprise-wide policies starting | Policies enforced automatically, tied to risk | Continuously updated, automated governance |

**How to use this table:** score each row today, pick a realistic target (often "Advanced" within 2–3 years), and turn the gap into roadmap items. Appendix C of the [policy](../policies/zero-trust-policy.md) has a template for exactly this.

## 9. US DoD Zero Trust Strategy and NSA guidelines

### DoD Zero Trust Strategy (November 2022)

The US Department of Defense (now also styled the Department of War) organises Zero Trust into **seven pillars**, **45 capabilities** and **152 activities**: 91 for **target level** (deadline: fiscal year 2027) and 61 more for **advanced level** (fiscal year 2032).

| DoD pillar | Closest CISA pillar or capability |
| --- | --- |
| User | Identity |
| Device | Devices |
| Application and Workload | Applications and workloads |
| Data | Data |
| Network and Environment | Networks |
| Automation and Orchestration | Automation and orchestration (cross-cutting) |
| Visibility and Analytics | Visibility and analytics (cross-cutting) |

The activity list is one of the most concrete Zero Trust checklists published anywhere and is worth reading even for small, non-government organisations.

**Strategy 2.0.** DoD announced an updated strategy, expected in 2026, that extends Zero Trust beyond IT to operational technology, weapons systems and IoT, with separate OT target outcomes due by fiscal year 2030. Check the DoD CIO site for its current status.

### NSA Zero Trust Implementation Guidelines (2026)

In January 2026 the NSA began publishing **Zero Trust Implementation Guidelines (ZIGs)** that explain how to actually implement the DoD target-level activities:

| Guideline | Purpose |
| --- | --- |
| Primer | The strategy behind the series and how to use it; the guidelines are modular, so you can pick what fits your maturity |
| Discovery Phase | Build visibility of critical data, applications, assets, services and access activity, as a baseline for planning |
| Phase One and Phase Two | Released afterwards; step-by-step implementation toward target level |

The Discovery Phase is a good model for any organisation's first step: you can't protect what you haven't inventoried.

## 10. UK NCSC design principles

The UK National Cyber Security Centre publishes eight principles (version 1.1). They make a good checklist for reviewing any design.

| # | Principle | Review question |
| --- | --- | --- |
| 1 | Know your architecture, including users, devices, services and data | Do we have a current inventory of all four? |
| 2 | Know your user, service and device identities | Does everything have a unique, strong identity? |
| 3 | Assess your user behaviour, devices and services health | Do we measure health and behaviour, and use the result? |
| 4 | Use policies to authorise requests | Is every request checked against a policy, not just a network rule? |
| 5 | Authenticate and authorise everywhere | Is every connection authenticated, including internal ones? |
| 6 | Focus your monitoring on users, devices and services | Does monitoring tell us *who* did *what* from *which device*? |
| 7 | Don't trust any network, including your own | Would this design still be safe on public Wi-Fi? |
| 8 | Choose services designed for Zero Trust | Does the product support modern identity, MFA and per-request authorisation? |

---

# Part 3: Implementing Zero Trust

## 11. The five-step method

Kindervag's method starts from what you're protecting, not from the network. It keeps projects small and focused.

1. **Define the protect surface.** Pick one small, high-value set of **DAAS**: data, applications, assets or services. Example: the payroll system and its database.
2. **Map the transaction flows.** Who and what talks to it, from where, over which ports and protocols? Use flow logs and interviews with the app owner.
3. **Architect the environment.** Place enforcement (a segmentation gateway, proxy or host firewall) as close to the protect surface as possible.
4. **Create the policy.** Write allow rules using the Kipling method (below). Everything else is denied.
5. **Monitor and maintain.** Log every decision, review what's denied, and adjust. Then pick the next protect surface.

### The Kipling method

Every allow rule answers six questions:

| Question | Example: payroll |
| --- | --- |
| **Who** should access it? | Members of the finance group |
| **What** are they using? | The payroll web app, from a managed and compliant laptop |
| **When** may they access it? | Any time, but sessions expire after 1 hour |
| **Where** is the resource? | Payroll segment in the Zurich data centre |
| **Why** do they need it? | Monthly payroll runs; the data is classified Restricted |
| **How** must they connect? | Through the ZTNA proxy, after phishing-resistant MFA |

## 12. Roadmap by phase

Phases overlap in practice. Identity comes first because it delivers the biggest risk reduction for the least effort.

```mermaid
flowchart LR
    P0["0. Govern and plan"] --> P1["1. Discover"]
    P1 --> P2["2. Identity foundation"]
    P2 --> P3["3. Device trust"]
    P3 --> P4["4. Application access"]
    P4 --> P5["5. Segmentation"]
    P5 --> P6["6. Data protection"]
    P6 --> P7["7. Visibility and automation"]
    P7 --> P8["8. Optimise and expand"]
    P8 -.->|"continuous"| P1
```

| Phase | Key actions | Exit criteria |
| --- | --- | --- |
| **0. Govern and plan** | Executive sponsor; programme lead; approve the [policy](../policies/zero-trust-policy.md); baseline assessment against the CISA model | Policy approved; maturity baseline and 3-year targets agreed |
| **1. Discover** | Inventory identities (human and non-human), devices, applications, data stores and network flows; classify data; pick first protect surfaces | Inventories cover the large majority of assets; top 5 protect surfaces chosen |
| **2. Identity foundation** | One central IdP with SSO; MFA for everyone; phishing-resistant MFA for admins and sensitive apps; block legacy authentication; automated joiner-mover-leaver; just-in-time admin access | All users on SSO and MFA; zero legacy-auth sign-ins; no standing global admins |
| **3. Device trust** | Enrol devices in UEM; define compliance baselines; deploy EDR; feed compliance into access decisions | Sensitive apps reject non-compliant devices |
| **4. Application access** | Publish private apps through ZTNA or an identity-aware proxy; per-app conditional access; retire broad VPN access | Most users no longer need a full VPN |
| **5. Segmentation** | Map flows; create macro segments (users, servers, OT, management); microsegment crown jewels; monitor first, then enforce default deny | Default deny east-west around all Restricted systems |
| **6. Data protection** | Labels (automated where possible); DLP for Confidential and Restricted; encryption at rest with managed keys; immutable backups | Restricted data labelled and covered by DLP |
| **7. Visibility and automation** | Central logging of every access decision; UEBA; SOAR playbooks for session revocation and device isolation; policies as code | High-risk events revoke sessions automatically within minutes |
| **8. Optimise and expand** | Score-based, contextual decisions; continuous evaluation; extend to OT, legacy, partners and AI agents | Targets in the CISA model reached; programme runs as business as usual |

### Quick wins for the first 90 days

- Turn on MFA for every account, starting with admins and email.
- Block legacy authentication protocols that can't do MFA.
- Remove standing global admin rights; use a break-glass account plus just-in-time elevation.
- Put the remote-access VPN and admin portals behind phishing-resistant MFA.
- Start sending identity provider sign-in logs and EDR alerts to one central place.
- Write down your top five protect surfaces and their owners.

## 13. Designing access policies

### Anatomy of a policy

Every Zero Trust rule has the same shape:

> **subject** wants to perform an **action** on a **resource** under **conditions** → **decision** plus **obligations**

- *Subject*: user, service or device, with attributes (groups, risk level, MFA method).
- *Conditions*: device posture, location, time, threat intelligence.
- *Decision*: allow, deny, or allow with step-up.
- *Obligations*: session controls such as read-only, no download, session recording, shorter lifetime.

### Start from data classification

Tie requirements to data sensitivity rather than writing rules app by app. This is the baseline used in the [policy (section 5)](../policies/zero-trust-policy.md#5-data-classification-and-access-requirements) and in the code in section 14:

| Requirement | Public | Internal | Confidential | Restricted |
| --- | --- | --- | --- | --- |
| MFA | Not required | Required (any approved method) | Phishing-resistant | Phishing-resistant |
| Re-authenticate after | 24 hours | 12 hours | 4 hours | 1 hour |
| Device | Any | Any (unmanaged: browser only, no downloads) | Managed, compliant, EDR healthy | Managed, compliant, EDR healthy; privileged access from a privileged access workstation |
| User and sign-in risk allowed | Low or medium | Low or medium | Low only | Low only |
| Location | Any | Approved countries | Approved countries | Approved countries |

High risk blocks access at every level.

### Example rule set (conditional-access style)

| # | Applies to | Condition | Decision |
| --- | --- | --- | --- |
| 1 | All users, all apps | Legacy authentication protocol | Block |
| 2 | All users, all apps | User or sign-in risk = high | Block, force password reset, alert SOC |
| 3 | All users, all non-public apps | No MFA in this session | Require MFA |
| 4 | Admin roles | Any | Require phishing-resistant MFA, managed device and just-in-time activation |
| 5 | Confidential and Restricted apps | Device not managed or not compliant | Block |
| 6 | Confidential and Restricted apps | Risk = medium | Block; user may retry after re-verification |
| 7 | Internal apps | Unmanaged device | Allow in browser only; downloads and sync blocked |
| 8 | All non-public apps | Request from a non-approved country | Block |
| 9 | Restricted apps | Authentication older than 1 hour | Require re-authentication |
| 10 | Guests and contractors | Any | Allow only named apps; access expires automatically |
| 11 | Break-glass accounts | Any sign-in | Allow, alert immediately |

Run new rules in **report-only mode** first and review what *would* have been blocked before enforcing.

### Continuous evaluation

A login decision is not enough; conditions change during a session. Revoke or re-check sessions within minutes when:

- the account is disabled, its password changes, or its MFA methods change;
- user or sign-in risk rises;
- the device falls out of compliance or EDR reports a compromise;
- the request moves to a new network or country.

Standards such as the OpenID **Shared Signals Framework** (with its CAEP and RISC profiles) let the identity provider, EDR and apps send each other these events in near real time.

## 14. Policy as code with OPA

Writing access logic as code makes it reviewable, versioned and **testable**, like any other software. [Open Policy Agent (OPA)](https://www.openpolicyagent.org/) is a widely used open-source policy engine; its language is Rego.

The policy below implements the classification table from section 13. It returns a decision *and* every reason for a denial, which is exactly what the audit log needs.

### `zt_access.rego`

```rego
package zt.access

# Minimum access requirements by data classification.
# Mirrors section 5 of policies/zero-trust-policy.md.
requirements := {
	"public": {"mfa": false, "phishing_resistant": false, "managed_device": false, "max_auth_age_min": 1440},
	"internal": {"mfa": true, "phishing_resistant": false, "managed_device": false, "max_auth_age_min": 720},
	"confidential": {"mfa": true, "phishing_resistant": true, "managed_device": true, "max_auth_age_min": 240},
	"restricted": {"mfa": true, "phishing_resistant": true, "managed_device": true, "max_auth_age_min": 60},
}

# Who may do what on each resource. In production this comes from the
# identity governance system as data, not from the policy file.
entitlements := {
	"payroll-api": {"read": {"finance", "hr"}, "write": {"finance"}, "admin": {"finance-admins"}},
	"wiki": {"read": {"all-staff"}, "write": {"all-staff"}},
}

phishing_resistant_methods := {"fido2", "passkey", "smartcard"}

allowed_countries := {"CH", "LI", "DE", "AT", "FR", "IT"}

req := requirements[input.resource.classification]

default allow := false

allow if {
	req
	count(deny) == 0
}

deny contains "resource: unknown data classification" if not req

deny contains "identity: MFA required" if {
	req.mfa
	not input.subject.mfa_method
}

deny contains "identity: phishing-resistant MFA required" if {
	req.phishing_resistant
	not input.subject.mfa_method in phishing_resistant_methods
}

deny contains "identity: re-authentication required" if {
	input.subject.auth_age_min > req.max_auth_age_min
}

deny contains "device: managed, compliant device with healthy EDR required" if {
	req.managed_device
	not device_trusted
}

device_trusted if {
	input.device.managed == true
	input.device.compliant == true
	input.device.edr_healthy == true
}

deny contains "risk: high user or sign-in risk" if input.subject.risk == "high"

deny contains "risk: medium risk not allowed for this classification" if {
	input.subject.risk == "medium"
	input.resource.classification in {"confidential", "restricted"}
}

deny contains "context: request from a country outside policy" if {
	input.resource.classification != "public"
	not input.context.country in allowed_countries
}

deny contains "entitlement: not authorised for this action" if not entitled

entitled if {
	some group in input.subject.groups
	group in entitlements[input.resource.id][input.action]
}

# Single object for the enforcement point and the audit log.
decision := {"allow": allow, "reasons": deny}
```

How it works:

- **`default allow := false`** is default deny: if anything is missing or unknown, the answer is no.
- Each **`deny contains ... if`** rule adds a human-readable reason when its condition is true. Access is allowed only if the set of reasons is empty.
- **`requirements`**, **`entitlements`** and **`allowed_countries`** are data. In production you load them from your IdP, identity governance system and data catalogue rather than hard-coding them.

### Try it

Install OPA from [openpolicyagent.org](https://www.openpolicyagent.org/docs/), save this as `request.json`:

```json
{
  "subject": {"id": "anna", "groups": ["finance"], "mfa_method": "push", "auth_age_min": 30, "risk": "low"},
  "device": {"managed": true, "compliant": false, "edr_healthy": true},
  "resource": {"id": "payroll-api", "classification": "restricted"},
  "action": "write",
  "context": {"country": "CH"}
}
```

Then run:

```bash
opa eval -d zt_access.rego -i request.json "data.zt.access.decision" --format pretty
```

Output:

```json
{
  "allow": false,
  "reasons": [
    "device: managed, compliant device with healthy EDR required",
    "identity: phishing-resistant MFA required"
  ]
}
```

Anna is in the right group, but push MFA and a non-compliant laptop aren't enough for Restricted data. Fix both and the same request is allowed.

### Test it like software

Save as `zt_access_test.rego` and run `opa test . -v`. Every rule change must keep these tests green.

```rego
package zt.access_test

import data.zt.access

good := {
	"subject": {"id": "anna", "groups": ["finance"], "mfa_method": "fido2", "auth_age_min": 30, "risk": "low"},
	"device": {"managed": true, "compliant": true, "edr_healthy": true},
	"resource": {"id": "payroll-api", "classification": "restricted"},
	"action": "write",
	"context": {"country": "CH"},
}

test_allows_good_request if {
	access.allow with input as good
}

test_denies_push_mfa_for_restricted if {
	req := object.union(good, {"subject": {"mfa_method": "push"}})
	not access.allow with input as req
	"identity: phishing-resistant MFA required" in access.deny with input as req
}

test_denies_unmanaged_device if {
	req := object.union(good, {"device": {"managed": false}})
	"device: managed, compliant device with healthy EDR required" in access.deny with input as req
}

test_denies_stale_authentication if {
	req := object.union(good, {"subject": {"auth_age_min": 120}})
	"identity: re-authentication required" in access.deny with input as req
}

test_denies_hr_write_to_payroll if {
	req := object.union(good, {"subject": {"groups": ["hr"]}})
	"entitlement: not authorised for this action" in access.deny with input as req
}

test_denies_high_risk if {
	req := object.union(good, {"subject": {"risk": "high"}})
	not access.allow with input as req
}

test_denies_foreign_country if {
	req := object.union(good, {"context": {"country": "US"}})
	"context: request from a country outside policy" in access.deny with input as req
}

test_allows_wiki_from_unmanaged_device_with_push if {
	req := {
		"subject": {"id": "ben", "groups": ["all-staff"], "mfa_method": "push", "auth_age_min": 200, "risk": "low"},
		"device": {"managed": false, "compliant": false, "edr_healthy": false},
		"resource": {"id": "wiki", "classification": "internal"},
		"action": "read",
		"context": {"country": "CH"},
	}
	access.allow with input as req
}

test_collects_every_reason if {
	req := object.union(good, {"subject": {"mfa_method": "push", "risk": "medium"}, "device": {"edr_healthy": false}})
	count(access.deny) == 3 with input as req
}

test_public_ignores_country if {
	req := {
		"subject": {"id": "guest", "groups": ["everyone"], "auth_age_min": 5, "risk": "low"},
		"device": {},
		"resource": {"id": "press-kit", "classification": "public"},
		"action": "read",
		"context": {"country": "US"},
	}
	not "context: request from a country outside policy" in access.deny with input as req
}
```

All 10 tests pass on OPA 1.22.0 (November 2026). In a real setup, a CI pipeline runs `opa fmt`, `opa check` and `opa test` on every pull request, and the PEP (an API gateway, Envoy, Kubernetes admission controller or your own app) calls OPA for each request.

## 15. Microsegmentation in practice

Microsegmentation limits how far an attacker can move after the first compromise. CISA's 2025 guidance treats it as a core part of the Networks pillar.

### Steps

1. **Start with visibility.** Turn on flow logging (or a segmentation tool in monitor mode) for a few weeks. Real flows are always different from what the documentation says.
2. **Group by role, not IP.** Label workloads by application, tier and environment (`app=payroll, tier=db, env=prod`). Rules written on labels survive IP changes and autoscaling.
3. **Write allow rules** for observed, legitimate flows only.
4. **Simulate.** Most tools show what *would* be blocked. Review with the app owner.
5. **Enforce default deny** for that segment, then move to the next one.
6. **Keep it alive.** New flows go through change control; unused rules are removed.

### Example flow matrix: three-tier payroll app

| Source | Destination | Port / protocol | Decision | Note |
| --- | --- | --- | --- | --- |
| ZTNA connector | payroll-web | 443/HTTPS | Allow | Users only arrive through the proxy |
| payroll-web | payroll-app | 8443/HTTPS (mTLS) | Allow | Service identity checked |
| payroll-app | payroll-db | 5432/PostgreSQL (TLS) | Allow | Only the app tier talks to the database |
| backup-service | payroll-db | 5432 | Allow | Scheduled window only |
| Management segment (PAW) | All payroll tiers | 22/SSH, 3389/RDP | Allow | Admins through just-in-time access only |
| Any user subnet | payroll-db | Any | **Deny** | Classic lateral-movement path |
| payroll-* | Internet | Any | **Deny** | Except named update and monitoring endpoints |
| Anything else | payroll-* | Any | **Deny** | Default deny |

### Ways to enforce it

| Method | Good for | Watch out for |
| --- | --- | --- |
| Host-based agents / host firewalls | Mixed and legacy server estates | Agent coverage; protecting the agent itself |
| Network or SDN policies | Data centres with modern switching | Rules tied to IPs and VLANs |
| Cloud security groups | IaaS workloads | Sprawl across accounts and regions |
| Service mesh (mTLS + authorisation) | Kubernetes and microservices | Operational complexity |
| Identity-based segmentation | Users and devices on campus networks | Needs strong device identity (for example 802.1X) |

## 16. Hard cases

### Non-human identities

Service accounts, API keys, CI/CD pipelines and workloads often outnumber people and are frequently over-privileged.

- Keep an inventory with an **owner** for every non-human identity.
- Prefer **workload identity** (cloud managed identities, SPIFFE/SPIRE certificates) over static secrets.
- Use **short-lived tokens**; store any remaining secrets in a vault and rotate them automatically.
- Apply least privilege and monitor for unusual use, such as a service account logging in interactively.

### AI agents

AI agents that call tools and APIs are a new kind of non-human identity.

- Give every agent its **own identity**, never a shared human account.
- Scope its tools and permissions to the task; deny by default.
- Treat everything the agent reads (web pages, emails, documents) as **untrusted input**. MITRE ATT&CK v20 added Direct (T1699) and Indirect (T1698) Prompt Injection for exactly this reason. See the [ATT&CK guide](./mitre-attack.md).
- Require human approval for high-impact actions (payments, deletions, permission changes).
- Log every tool call with the agent identity and the human it acts for.

### Legacy systems

Systems that can't do modern authentication still need protecting:

- Put them behind an identity-aware proxy or ZTNA connector that does the MFA for them.
- Isolate them in their own segment with tightly allow-listed flows.
- Monitor them more closely, and record the risk acceptance as a time-limited exception.

### Operational technology (OT / ICS)

- Availability and safety come first: never put an inline control in place that could stop a process without testing.
- Use passive network monitoring and asset discovery before any enforcement.
- Segment with zones and conduits (IEC 62443), with strict, brokered remote access for vendors.
- Use unidirectional gateways where data only needs to flow out.

### Third parties and contractors

- Give them guest or dedicated identities with MFA, never shared accounts.
- Grant access to named applications only, through ZTNA, never a full VPN.
- Make access expire automatically and review it regularly.

### Personal devices (BYOD)

- Allow only lower-sensitivity data, in the browser or in protected apps.
- Block downloads, sync and copy-paste of Confidential data.
- Use app-level protection instead of full device management where privacy matters.

---

# Part 4: Measuring and improving

## 17. How Zero Trust disrupts real attacks

Mapping Zero Trust controls to MITRE ATT&CK shows which attacker techniques each control makes harder. Technique details are in the [ATT&CK guide](./mitre-attack.md).

| Attacker technique | ATT&CK ID | Zero Trust control that disrupts it |
| --- | --- | --- |
| Phishing for credentials | T1566 | Phishing-resistant MFA: a stolen password alone is useless |
| MFA fatigue (push spam) | T1621 | Phishing-resistant MFA or number matching; alert on repeated prompts |
| Valid accounts | T1078 | Device compliance, risk-based access, continuous evaluation |
| Stealing and replaying session cookies | T1539, T1550.004 | Short sessions, token binding to device, continuous evaluation |
| Brute force and password spraying | T1110 | MFA everywhere; block legacy authentication |
| Exploiting an exposed VPN or app | T1190, T1133 | Apps hidden behind ZTNA; no inbound-exposed services |
| Lateral movement over RDP or SMB | T1021 | Microsegmentation; admin access only from the management segment |
| Credential dumping from LSASS | T1003.001 | No standing admin rights (PAM), credential isolation, EDR |
| Disabling security tools | T1685 | EDR health as a device signal: a blinded device loses access |
| Exfiltration to cloud storage | T1567.002 | DLP, egress filtering, CASB blocking unsanctioned storage |
| Encrypting data for ransom | T1486 | Segmentation limits reach; immutable backups; least privilege on file shares |

## 18. Measuring progress

### Example metrics

Targets are examples; set your own in the policy's Appendix C.

| Area | Metric | Example target |
| --- | --- | --- |
| Identity | % of users with phishing-resistant MFA registered | 100% of admins, 90% of all users |
| Identity | Legacy-authentication sign-ins per month | 0 |
| Identity | Standing (permanent) privileged role assignments | 0, except break-glass |
| Identity | Time to remove access after termination | Under 4 hours |
| Devices | % of devices that are managed and compliant | Over 95% |
| Devices | % of endpoints with healthy EDR | Over 98% |
| Networks | % of internal apps reached via ZTNA instead of VPN | Over 90% |
| Networks | % of Restricted systems under default-deny segmentation | 100% |
| Applications | % of apps on central SSO | Over 95% |
| Data | % of Confidential and Restricted data labelled | Over 90% |
| Visibility | % of access decisions logged centrally | 100% |
| Automation | Median time from high-risk alert to session revocation | Under 15 minutes |

### Quick self-assessment

Tick what is true today. Each unticked box is a roadmap item.

**Identity**
- [ ] One central identity provider with SSO for most apps
- [ ] MFA for every user; phishing-resistant MFA for admins
- [ ] Legacy authentication blocked
- [ ] No standing admin rights; just-in-time elevation
- [ ] Joiner-mover-leaver process automated from HR

**Devices**
- [ ] Complete device inventory
- [ ] Compliance baselines defined and enforced
- [ ] EDR on all endpoints and servers
- [ ] Device compliance used in access decisions

**Networks**
- [ ] Internal apps reachable without a full VPN
- [ ] Separate segments for users, servers, management and OT
- [ ] Default deny around the most sensitive systems
- [ ] Internal traffic encrypted

**Applications and workloads**
- [ ] Application inventory with owners and data classification
- [ ] Service-to-service authentication without static secrets
- [ ] Security testing in the development pipeline

**Data**
- [ ] Data classification scheme in use
- [ ] Sensitive data labelled and covered by DLP
- [ ] Encryption at rest with managed keys
- [ ] Immutable or offline backups, restore tested

**Visibility, automation, governance**
- [ ] Sign-in, device, network and decision logs in one place
- [ ] Automated response playbooks (revoke session, isolate device)
- [ ] Access policies kept as code with tests and peer review
- [ ] Approved Zero Trust policy with named owner and annual review

## 19. Common pitfalls

| Pitfall | Better approach |
| --- | --- |
| Buying a "Zero Trust product" and declaring victory | Treat products as components; measure maturity per pillar |
| Big-bang rollout | One protect surface at a time; report-only mode before enforcement |
| Starting with the network | Start with identity: biggest risk reduction for the effort |
| MFA everywhere, but push-based | Phishing-resistant MFA for anything sensitive; number matching at minimum |
| Trusting device "compliance" blindly | Include EDR health and real compromise signals, not only configuration checks |
| Forgetting service accounts and API keys | Inventory and own non-human identities from day one |
| No logs of access decisions | Log every allow *and* deny with reasons; you'll need them for incidents |
| Exceptions that never expire | Time-limit every exception and review the register |
| Breaking the user experience | Fewer, smarter prompts; SSO everywhere; explain changes before enforcing |
| Ignoring legacy and OT | Wrap with gateways, isolate and monitor; record the residual risk |

## 20. Glossary

| Term | Meaning |
| --- | --- |
| **CAEP** | Continuous Access Evaluation Profile: a standard for sharing session-relevant events (part of the OpenID Shared Signals Framework) |
| **CASB** | Cloud Access Security Broker: visibility and control over SaaS use |
| **DAAS** | Data, applications, assets and services: what a protect surface contains |
| **EDR** | Endpoint Detection and Response |
| **FIDO2 / passkeys** | Phishing-resistant authentication bound to the real website |
| **IdP** | Identity provider: the central authentication service |
| **JIT / JEA** | Just-in-time / just-enough access |
| **mTLS** | Mutual TLS: both sides of a connection present certificates |
| **PAM** | Privileged access management |
| **PAW** | Privileged access workstation: a hardened device used only for admin work |
| **PDP / PE / PA / PEP** | Policy decision point (= policy engine + policy administrator) / policy enforcement point |
| **Protect surface** | A small set of critical data, applications, assets or services protected as one unit |
| **SASE / SSE** | Secure Access Service Edge / Security Service Edge: cloud-delivered network security including ZTNA |
| **SDP** | Software-defined perimeter |
| **SPIFFE / SPIRE** | Open standard and implementation for workload identity |
| **UEBA** | User and Entity Behaviour Analytics |
| **UEM / MDM** | Unified endpoint management / mobile device management |
| **ZTNA** | Zero Trust Network Access: per-application access instead of network access |

## 21. Sources and further reading

**Primary frameworks**

- [NIST SP 800-207, Zero Trust Architecture](https://csrc.nist.gov/pubs/sp/800/207/final) (August 2020)
- [NIST SP 800-207A, Zero Trust Architecture Model for Access Control in Cloud-Native Applications](https://csrc.nist.gov/pubs/sp/800/207/a/final) (September 2023)
- [NIST CSWP 20, Planning for a Zero Trust Architecture](https://csrc.nist.gov/pubs/cswp/20/planning-for-a-zero-trust-architecture/final) (May 2022)
- [NIST SP 1800-35, Implementing a Zero Trust Architecture](https://www.nccoe.nist.gov/zerotrust) and the [full web version](https://pages.nist.gov/zero-trust-architecture/) (final June 2025)
- [CISA Zero Trust Maturity Model](https://www.cisa.gov/publication/zero-trust-maturity-model) (v2.0, April 2023)
- [CISA, Microsegmentation in Zero Trust, Part One](https://www.cisa.gov/news-events/alerts/2025/07/29/cisa-releases-part-one-zero-trust-microsegmentation-guidance) (July 2025)
- [NSA Zero Trust Implementation Guideline Primer](https://media.defense.gov/2026/Jan/08/2003852320/-1/-1/0/CTR_ZERO_TRUST_IMPLEMENTATION_GUIDELINE_PRIMER.PDF) and [NSA announcement](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4378980/) (January 2026)
- [UK NCSC Zero Trust architecture design principles](https://www.ncsc.gov.uk/collection/zero-trust-architecture)
- [US DoD Zero Trust Strategy 2.0 announcement coverage, DefenseScoop](https://defensescoop.com/2025/12/09/dod-zero-trust-strategy-2-0-expected-early-2026/) and [SC Media](https://www.scworld.com/brief/updated-pentagon-zero-trust-strategy-release-imminent)

**Tools**

- [Open Policy Agent](https://www.openpolicyagent.org/) and its [documentation](https://www.openpolicyagent.org/docs/)
- [SPIFFE / SPIRE](https://spiffe.io/)
- [OpenID Shared Signals Working Group](https://openid.net/wg/sharedsignals/)

**Related files in this repository**

- [Zero Trust Security Policy](../policies/zero-trust-policy.md)
- [MITRE ATT&CK guide](./mitre-attack.md)

*Code in section 14 was tested with OPA 1.22.0 on 4 November 2026.*

---

<div align="center">

**Author | Gresa Hisa**

</div>
