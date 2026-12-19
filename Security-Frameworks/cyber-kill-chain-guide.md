# Cyber Kill Chain: A Practical Guide

**A general cybersecurity reference covering attack stages, defensive controls, investigation evidence, and practical examples.**

The **Cyber Kill Chain** is a framework developed by Lockheed Martin for understanding how an intrusion progresses. Its seven stages help defenders connect isolated events, identify opportunities to interrupt an attack, and explain what happened during an incident. [Official overview](https://www.lockheedmartin.com/en-us/capabilities/cyber/cyber-kill-chain.html)

This document is an educational guide, not a report of an assessment performed on a real organization. All incident examples and timelines below are fictional. The investigation questions, checklists, and suggested controls are practical guidance rather than mandatory requirements of the framework.

## Contents

- [1. The seven stages at a glance](#1-the-seven-stages-at-a-glance)
- [2. Reconnaissance](#2-reconnaissance)
- [3. Weaponization](#3-weaponization)
- [4. Delivery](#4-delivery)
- [5. Exploitation](#5-exploitation)
- [6. Installation](#6-installation)
- [7. Command and Control](#7-command-and-control)
- [8. Actions on Objectives](#8-actions-on-objectives)
- [9. Fictional incident walkthrough](#9-fictional-incident-walkthrough)
- [10. Applying the model to an investigation](#10-applying-the-model-to-an-investigation)
- [11. Interrupting the chain and validating defenses](#11-interrupting-the-chain-and-validating-defenses)
- [12. Limitations and common mistakes](#12-limitations-and-common-mistakes)
- [13. Defensive coverage checklist](#13-defensive-coverage-checklist)
- [14. Glossary](#14-glossary)
- [15. References and further reading](#15-references-and-further-reading)

## 1. The seven stages at a glance

| Stage | Main idea | Illustrative event | Useful defensive question |
| --- | --- | --- | --- |
| 1. Reconnaissance | Learn about a potential target | Researching employees and exposed services | What information and systems are exposed? |
| 2. Weaponization | Prepare the means of compromise | Preparing a malicious document | What can we infer about the prepared artifact? |
| 3. Delivery | Bring the attack material to the target | An attachment reaches a mailbox | Did it arrive, and who received it? |
| 4. Exploitation | Trigger the action that enables compromise | A document vulnerability leads to execution | Did the attempt succeed? |
| 5. Installation | Establish a foothold | A malicious component is placed on a host | What changed, and can access persist? |
| 6. Command and Control | Communicate with the compromised environment | An implant receives instructions over HTTPS | Which process is communicating, and why? |
| 7. Actions on Objectives | Carry out the attacker's goal | Theft, fraud, encryption, or disruption | What was accessed, changed, or lost? |

These are analytical stages, not a guaranteed sequence of observable alerts. An attacker may retry, change tools, or follow another route after a defensive control blocks one attempt. A detection also does not automatically mean prevention occurred.

For the original formulation and its intelligence-driven defense approach, see the [foundational Lockheed Martin paper](https://www.lockheedmartin.com/content/dam/lockheed-martin/rms/documents/cyber/LM-White-Paper-Intel-Driven-Defense.pdf).

## 2. Reconnaissance

### What happens

The attacker gathers information to choose targets and plan an approach. **Passive reconnaissance** uses existing information, such as public websites and published documents. **Active reconnaissance** interacts with target infrastructure, for example by probing exposed services.

An employee directory can reveal names and roles. A job advertisement can suggest technologies in use. Public DNS records and internet-facing applications can reveal parts of an organization's external footprint. Individually, these details may be harmless; together, they can help shape an attack.

### Fictional example

An attacker notices that a company is recruiting finance staff and identifies its invoice-processing team through public pages. The attacker uses this context to design a believable invoice-themed message.

### Evidence to examine

- Web and reverse-proxy logs showing unusual enumeration patterns.
- Firewall or network monitoring records showing service probing.
- Authentication logs containing repeated attempts against many usernames.
- Reports of impersonation or suspicious messages asking about internal processes.

Passive research may leave no trace in the organization's own logs. A scan also does not prove malicious intent: approved monitoring, research, and routine internet noise can look similar.

### Defensive priorities

Maintain an inventory of internet-facing assets and assign an owner to each. Remove abandoned services, restrict administrative interfaces, and review public material for unintended secrets or excessive technical detail. Establish a normal traffic baseline before treating every unusual request as an incident.

**Investigation question:** Is the activity broad background scanning, or does it show knowledge specific to this organization?

### Where this stage ends

Learning that a document viewer is used by the target is reconnaissance. Preparing a document intended to compromise that viewer belongs to weaponization. An external scan also differs from discovery performed after gaining access: record both activities, but preserve their position in the incident timeline.

## 3. Weaponization

### What happens

The attacker prepares an artifact or capability for the intended compromise. In the original model, this commonly means combining an exploit with a malicious payload in a deliverable object.

The important distinction is **preparation versus arrival**. Preparing a harmful attachment is weaponization; sending it to the recipient is delivery. These activities can happen in different places and at different times.

### Fictional example

An attacker prepares a document that appears to contain an invoice. It is designed to exploit a vulnerable document viewer and start a malicious component when opened.

### Evidence to examine

Direct visibility is often limited because preparation occurs outside the defender's environment. A recovered sample may still provide clues:

- File type, cryptographic hash, embedded objects, and document metadata.
- References to external infrastructure or additional components.
- Sandbox observations connecting the document to subsequent behavior.
- Similarities to previously analyzed samples.

Treat embedded timestamps and author fields as clues, not reliable attribution. They can be inaccurate or deliberately misleading.

### Defensive priorities

Reduce the chance that a prepared artifact will work: patch document handlers, constrain unnecessary scripting, and apply application control where practical. When analyzing suspicious material, use an isolated analysis environment and approved handling procedures.

**Investigation question:** What capabilities does the recovered artifact demonstrate, and which conclusions remain assumptions?

Related reference: [Lockheed Martin — Cyber Kill Chain](https://www.lockheedmartin.com/en-us/capabilities/cyber/cyber-kill-chain.html).

### What artifact analysis can and cannot establish

A recovered document may demonstrate a capability and reveal conditions needed for it to work. It does not necessarily reveal when the attacker prepared it, whether it was custom-built, or which person created it. Distinguish the sample's demonstrated behavior from assumptions about the preparation process.

## 4. Delivery

### What happens

The attack material reaches the target. Delivery can involve email attachments, links, downloads, messaging services, removable media, or traffic sent directly to an exposed application.

Phishing is one important delivery route, but it is not limited to conventional email. Delivery can involve attachments, links, third-party services, or conversations that persuade a recipient to take an unsafe action.

### Fictional example

The invoice document arrives in three finance employees' inboxes. One employee reports the message; another opens it before the security team removes the remaining copies.

### Evidence to examine

- Message headers, message identifiers, recipients, and delivery status.
- Attachment names, hashes, and actual file types.
- URL rewriting, click-tracking, proxy, and browser records.
- Email gateway verdicts and quarantine or removal actions.
- Application access logs for attacks directed at an exposed service.

### Defensive priorities

Combine email filtering, suspicious-file analysis, URL inspection, and a simple reporting process. Use SPF, DKIM, and DMARC to help address domain spoofing, while recognizing that these mechanisms do not establish that a message is harmless. Messages from compromised legitimate accounts can still be dangerous.

Search for the whole campaign, including similar messages, rather than investigating only the first reported recipient.

**Investigation question:** Was the material rejected, quarantined, delivered, clicked, or opened? These are different outcomes.

### Arrival is different from compromise

Record separate milestones for receipt, access, execution, and subsequent effects. A gateway may accept a message before quarantining it, and a recipient may click a link without a payload running. This distinction helps scope exposure without counting every recipient as a compromised endpoint.

## 5. Exploitation

### What happens

An attacker triggers a weakness or action that enables compromise. This may involve a software vulnerability, an unsafe configuration, or user-assisted execution. Some modern incidents instead begin with stolen credentials or sessions and fit the original exploit-centered model less neatly.

Internet-facing application exploitation can target software flaws or misconfigurations and may lead into a host, container, or cloud environment.

### Fictional example

Opening the invoice triggers a flaw in an unpatched viewer. Endpoint telemetry shows that the viewer launches an unexpected child process.

### Evidence to examine

- Process ancestry: which process started which child process?
- Endpoint prevention events and execution records.
- Application crashes or exploit-protection alerts.
- Suspicious requests correlated with server-side behavior.
- Identity events when account access, rather than a software exploit, is involved.

A suspicious request proves an attempt was received. It does not, by itself, prove code execution or data access. Correlate it with endpoint, application, or identity evidence.

### Defensive priorities

Prioritize updates using exposure, business importance, and exploitation evidence. The [CISA Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) is a useful prioritization input, rather than a complete inventory of organizational risk. Restrict privileges, harden applications, and use exploit mitigations appropriate to the platform.

For account security, prefer phishing-resistant MFA where supported. FIDO/WebAuthn-based authentication helps resist credential phishing; securing sessions, recovery methods, and endpoints remains necessary. [CISA phishing-resistant MFA guidance](https://www.cisa.gov/sites/default/files/2023-01/fact-sheet-implementing-phishing-resistant-mfa-508c.pdf)

**Investigation question:** What evidence shows the transition from attempted access to successful compromise?

### Confirm the transition to compromise

Compare the attempted action with a concrete effect: unexpected execution, unauthorized application behavior, or access beyond the intended permission boundary. A prevention alert can mean the control worked. Verify its disposition and correlate subsequent activity before stating that exploitation succeeded.

## 6. Installation

### What happens

The attacker establishes a foothold, often by placing a malicious component on a system. Persistence mechanisms may help retain access after a restart or user logout, although installation and persistence are not identical concepts.

Examples to investigate include unexpected services, startup entries, scheduled jobs, and changes to application files. Task scheduling can support recurring execution and persistence, but it is also extensively used for legitimate administration.

### Fictional example

After execution, a malicious component is written to disk and a new scheduled task is created to launch it later.

### Evidence to examine

- File creation records and file integrity changes.
- Service, scheduled-task, and startup configuration changes.
- The creating process, account, and permissions.
- Endpoint alerts and associated process trees.
- Changes to application deployments or system configuration.

### Defensive priorities

Limit unnecessary administrative privileges and monitor changes to persistence locations. Review application-control policies and investigate execution from unusual locations in context. A legitimate signed executable is not automatically safe if its arguments or loaded content are malicious.

Contain active threats and preserve relevant evidence under the incident plan. Removing one file is insufficient if other access methods, accounts, or affected hosts remain.

**Investigation question:** What would allow the attacker to return after the visible process is terminated?

### Check duration and repeatability of access

Determine whether the observed component ran once, remains active, or can restart automatically. Document the mechanism and its dependencies. A new file is not automatically persistence, and a machine restart is not a reliable cleanup method. Check the relevant user and system contexts when assessing whether access remains.

## 7. Command and Control

### What happens

**Command and Control (C2)** is communication used to direct activity in a compromised environment. It may carry instructions, status information, or results.

Attackers can use common application protocols to blend into ordinary traffic. Therefore, HTTPS or DNS traffic can require investigation even when the protocol itself is expected.

### Fictional example

A newly created process repeatedly connects to an external HTTPS destination. The destination is unusual for the host, and the connections begin shortly after the suspicious document executes.

### Evidence to examine

- DNS queries, proxy records, firewall logs, and network flow data.
- Destination domains and addresses, connection timing, and transfer volume.
- Endpoint evidence identifying the process responsible for the connection.
- TLS metadata where available and collected under organizational policy.

Regularly timed connections can support a beaconing hypothesis, but update clients, health checks, and monitoring agents can also be periodic. Encrypted traffic can hide contents; metadata alone may not establish the purpose of a connection.

### Defensive priorities

Control unnecessary outbound access, use managed DNS and proxy services where appropriate, and correlate network alerts with host behavior. Investigate suspicious use of legitimate hosting services instead of assuming that a familiar provider makes traffic safe.

Blocking a destination may interrupt a channel. It does not remove the foothold or rule out alternate channels.

**Investigation question:** Which application initiated the connection, and is there a legitimate business explanation?

### Separate control traffic from data theft

A connection may deliver instructions, return execution results, transfer stolen records, or serve multiple purposes. Classify the observed behavior rather than assigning a purpose from the destination alone. An autonomous payload can also continue its programmed actions without an ongoing control channel.

## 8. Actions on Objectives

### What happens

The attacker pursues the intended outcome. Goals may include stealing information, manipulating transactions, disrupting operations, or destroying data. This stage is broader than data exfiltration.

Encryption can be used to deny access to files and systems. It is one possible impact behavior, rather than a required ending for every intrusion.

### Fictional example

The attacker uses the compromised host to access a shared finance folder, gathers sensitive records, and transfers them outside the organization.

### Evidence to examine

- File-access, database, and cloud audit records.
- Unusual searches, exports, downloads, or archive creation.
- Outbound transfers correlated with data access.
- Permission changes, file modifications, and business-process anomalies.
- Backup access or deletion attempts and abnormal encryption activity.

Distinguish between **accessed**, **collected**, **staged**, and **exfiltrated**. Finding an archive supports a collection or staging conclusion; it does not alone establish that the archive left the environment.

### Defensive priorities

Restrict access to sensitive data and separate systems so that one compromised account cannot reach everything. Review risky exports and changes to critical business workflows. Protect backups from the production environment and regularly validate restoration. Backups improve recovery; they cannot undo information disclosure. [CISA/MS-ISAC ransomware guide](https://www.cisa.gov/sites/default/files/2023-01/CISA_MS-ISAC_Ransomware%20Guide_S508C.pdf)

**Investigation question:** What is the confirmed business impact, and what additional impact remains possible?

### Translate technical events into business impact

Identify the data owners, affected services, exposure period, and permissions involved. Explain whether confidentiality, integrity, or availability was affected. Unauthorized record reading, fraudulent changes, and service outages require different impact statements, even when they follow similar earlier intrusion stages.

## 9. Fictional incident walkthrough

The following timeline illustrates one possible path. It is not a reconstruction of a real event, and the times do not represent typical attack durations.

| Time | Observation | Possible stage | Assessment |
| --- | --- | --- | --- |
| Before incident | Public finance-team details are available | Reconnaissance | Potential source of targeting information; actual use is unconfirmed |
| Before incident | An invoice-themed malicious document is prepared | Weaponization | Preparation inferred from the recovered artifact |
| 09:12 | Three mailboxes receive the attachment | Delivery | Confirmed by message tracing |
| 09:16 | A viewer launches an unexpected process | Exploitation | Evidence of execution; exact vulnerability still requires validation |
| 09:17 | A new component and scheduled task appear | Installation | Changes confirmed; malicious purpose assessed from related evidence |
| 09:18 | That process connects to an unusual external destination | C2 | Suspicious channel; network and process evidence should be correlated |
| 09:31 | Finance records are gathered into an archive | Actions on Objectives | Collection/staging confirmed; exfiltration not yet established |
| 09:34 | A transfer is recorded to the same destination | Actions on Objectives | Supports exfiltration assessment; identify contents and scope where possible |

### What the defender can learn

The initial report might mention only the 09:18 network alert. Working backward can reveal the document and other recipients. Working forward can identify accessed files and additional systems.

Useful response decisions include containing the affected endpoint, searching for the message across mailboxes, checking other execution events, and reviewing accounts used from the host. The response team should prioritize active harm while preserving evidence where feasible.

Avoid concluding that all seven stages occurred merely because the framework contains seven stages. Record unknowns explicitly.

## 10. Applying the model to an investigation

### Step 1: Establish the facts

Record the alert, affected assets, users, event times, and available evidence. Preserve original records and document collection methods. Normalize timestamps for analysis while retaining original timezone information.

### Step 2: Build a timeline

Separate the time an action occurred from the time a tool ingested or detected it. Note clock differences, retention gaps, and missing telemetry. An event absent from logs may have been unrecorded rather than absent from the incident.

### Step 3: Separate evidence from interpretation

Use explicit labels such as **confirmed**, **suspected**, and **unknown**. A process record can confirm execution without proving who controlled the process. An external IP address may identify infrastructure without identifying the responsible person or group.

### Step 4: Expand scope

Search related accounts, hosts, messages, files, and destinations. Include identity providers, SaaS platforms, and cloud control-plane records when relevant. Shared indicators are useful leads, but shared infrastructure can also create false associations.

### Step 5: Contain, remove access, and recover

Choose actions according to the active threat and operational impact. Depending on the evidence, these may include isolating hosts, revoking sessions, restricting accounts, removing persistence, rotating exposed secrets, patching entry points, and rebuilding affected systems.

Check the effect of each action. A password change may leave an existing session valid; a rebuilt endpoint may still authenticate to a compromised account.

### Step 6: Improve coverage

Identify which controls prevented activity, which only detected it, and which were absent. Assign owners to improvements and validate them through a safe exercise. Prioritize meaningful attack paths rather than trying to produce one alert for every framework stage.

The Kill Chain helps organize attacker activity. For a broader incident-response and risk-management approach, use [NIST SP 800-61 Rev. 3](https://csrc.nist.gov/pubs/sp/800/61/r3/final), published in April 2025 and aligned with the NIST Cybersecurity Framework 2.0.

### Reusable evidence worksheet

| Field | What to record |
| --- | --- |
| Event time | Original timestamp, timezone, normalized time, and known clock issues |
| Asset and identity | Host, application, tenant, account, and relevant privileges |
| Observation | What the source actually records |
| Evidence reference | Log source, event ID, file hash, or case attachment |
| Interpretation | Proposed stage and explanation |
| Confidence | Confirmed fact, suspected relationship, or unknown |
| Alternatives | Legitimate explanations or conflicting evidence |
| Action and owner | Next task, assigned person, and status |

## 11. Interrupting the chain and validating defenses

The model becomes useful when each observed stage is connected to a defensive decision. A control that generates an alert creates an opportunity to respond; a control that prevents execution changes the attack path directly. Record which outcome actually occurred.

### Distinguish different defensive outcomes

| Outcome | Meaning in practice | Example | What still needs checking |
| --- | --- | --- | --- |
| Detect | Produce evidence or an alert | A suspicious attachment is identified | Did anyone receive or open it before the alert? |
| Prevent | Stop a particular action | Application control blocks the payload | Did another process or delivery route succeed? |
| Disrupt | Interrupt activity already in progress | A compromised host is isolated | Are other hosts or accounts involved? |
| Constrain | Reduce reachable resources or available privileges | Segmentation blocks access to a sensitive server | What remains accessible through the compromised identity? |
| Recover | Restore trusted operations after impact | A critical service is rebuilt and restored | Is the original access route closed, and is restored data trustworthy? |

These are practical descriptions for this guide. They are not additional Kill Chain stages. Recovery is part of the defender's work, not an eighth step in the attacker's sequence.

### Ask what must happen next

For each suspected stage, identify the next action the attacker would need and the evidence that would reveal it. For example, a delivered document might need to be opened; execution might need network access; data theft might require access to a particular store and an outbound channel.

This is a hypothesis to test, not a prediction that every attack will follow the same route. Use the actual artifact, permissions, and environment to narrow the possibilities.

| Current observation | Next question | Validation target |
| --- | --- | --- |
| Targeted information gathering | Which exposed system or employee is relevant? | Asset inventory and reporting coverage |
| Suspicious artifact recovered | What conditions would allow it to function? | Patching, application policy, and analysis findings |
| Material delivered | Was it accessed, and by whom? | Message tracing and endpoint correlation |
| Execution confirmed | What access did the executing account have? | Process activity and effective privileges |
| Foothold established | How can it survive or be recreated? | Files, services, tasks, and other access paths |
| Suspicious external communication | Can the process still receive instructions? | Egress controls and host isolation effectiveness |
| Sensitive data gathered | Did it leave, change, or become unavailable? | Data audit trails and impact assessment |

### Validate a control without creating a real incident

Use a benign attachment, an approved test application, a controlled network destination, and synthetic data in an isolated or explicitly designated test environment. The goal is to verify visibility and response, not to introduce a harmful payload.

For each exercise, record:

1. **Expected event:** what action should the environment observe?
2. **Expected outcome:** should the action be allowed, alerted on, or blocked?
3. **Actual evidence:** which logs, alerts, and response records were produced?
4. **Human response:** who investigated, and was the context sufficient?
5. **Gap and owner:** what failed, who will fix it, and how will the fix be checked?

An installed product is not evidence that the relevant attack behavior is covered. Check configuration, collection, alert routing, and the response workflow together.

### Measure the specific path

Record the earliest event your environment could actually observe, the first alert, the investigation start, and verified containment. Do not claim to measure from reconnaissance when the only available evidence begins at delivery.

Track whether each stage is **visible**, **prevented in the tested scenario**, **investigated manually**, or **unknown**. These states help explain coverage without claiming that one successful test proves protection against every variant.

For the framework's defensive application, see [Lockheed Martin — Gaining the Advantage (PDF)](https://www.lockheedmartin.com/content/dam/lockheed-martin/rms/documents/cyber/Gaining_the_Advantage_Cyber_Kill_Chain.pdf).

## 12. Limitations and common mistakes

### Real attacks do not always form a clean sequence

Activity may overlap or repeat. An attacker can research additional internal targets after initial compromise. New delivery attempts can occur after the first endpoint has been contained.

### Cloud and identity attacks can fit awkwardly

A stolen session may provide SaaS access without exploiting a host vulnerability or installing malware. Describe those facts directly instead of inventing missing stages to complete the model.

### Some activity may be outside your visibility

Weapon preparation and passive research commonly happen elsewhere. Mark these stages as inferred or unknown when evidence is unavailable.

### The final stage is very broad

Credential theft, internal discovery, movement between systems, collection, and impact deserve separate analysis in many investigations. Break this stage into a documented sequence of supported events rather than labeling everything simply as the final objective.

### An indicator is not a verdict

A rare domain, unusual filename, failed login, or scheduled task can be legitimate. Combine observations with asset context, user activity, and corroborating evidence.

### Blocking one path is not proof of eradication

The attacker may have alternate infrastructure or access. Validate containment across affected endpoints, identities, applications, and data stores.

### Attribution requires more than resemblance

Similar malware or infrastructure can suggest relationships, but tools are reused and infrastructure can be shared or compromised. Keep confidence in attribution separate from confidence that a compromise occurred.

## 13. Defensive coverage checklist

Use this as a discussion and validation aid, not a compliance certification.

- [ ] Internet-facing systems have owners and an up-to-date inventory.
- [ ] Unnecessary public services and administrative interfaces are restricted.
- [ ] Patching priorities account for exposure, active exploitation, and business impact.
- [ ] Email and web protections are configured, monitored, and exercised.
- [ ] Users have a straightforward way to report suspicious activity.
- [ ] Phishing-resistant MFA is deployed where supported, with secure recovery methods.
- [ ] Administrative access is limited and separated from routine use.
- [ ] Endpoint telemetry can connect processes, files, and network activity.
- [ ] Changes to services, tasks, and other persistence locations can be investigated.
- [ ] DNS, proxy, firewall, and identity records are available with useful retention.
- [ ] Critical cloud and SaaS audit logs are enabled where available.
- [ ] Sensitive data access and significant exports can be reviewed.
- [ ] Segmentation limits access between systems and sensitive environments.
- [ ] Backups are protected and restoration is tested.
- [ ] Incident roles, containment procedures, and escalation paths are understood.
- [ ] Detection and response controls have been validated in safe exercises.

**Possible measurements:** time from first observable event to detection, time from detection to containment, percentage of relevant assets providing telemetry, and successful restoration of priority services. Define the timestamps and scope before comparing results; different definitions can produce misleading improvements.

## 14. Glossary

| Term | Meaning |
| --- | --- |
| Attack surface | Systems, interfaces, and information that could provide opportunities for attack |
| Payload | A component or action intended to perform the attacker's desired behavior |
| Exploit | A means of taking advantage of a vulnerability |
| Foothold | An initial position of access within an environment |
| Persistence | Methods used to retain access over time or interruptions |
| C2 | Command and Control: communication used to direct compromised resources |
| Lateral movement | Movement from one compromised resource to other resources |
| Exfiltration | Unauthorized transfer of data out of the relevant environment |
| IOC | Indicator of Compromise: an observable artifact that may help identify compromise |
| TTPs | Tactics, Techniques, and Procedures: goals, methods, and implementation details of adversary behavior |
| EDR | Endpoint Detection and Response: endpoint telemetry, investigation, and response capabilities |
| SIEM | Security Information and Event Management: centralized collection and analysis of security records |
| Least privilege | Granting only the access needed for an authorized task |

## 15. References and further reading

### Original Cyber Kill Chain publications

1. [Lockheed Martin - Cyber Kill Chain official overview](https://www.lockheedmartin.com/en-us/capabilities/cyber/cyber-kill-chain.html): framework background and seven-stage overview.
2. [Hutchins, Cloppert, and Amin - Intelligence-Driven Computer Network Defense Informed by Analysis of Adversary Campaigns and Intrusion Kill Chains (PDF)](https://www.lockheedmartin.com/content/dam/lockheed-martin/rms/documents/cyber/LM-White-Paper-Intel-Driven-Defense.pdf): foundational paper describing the intrusion model and intelligence-driven defense.
3. [Lockheed Martin - Gaining the Advantage: Applying Cyber Kill Chain Methodology to Network Defense (PDF)](https://www.lockheedmartin.com/content/dam/lockheed-martin/rms/documents/cyber/Gaining_the_Advantage_Cyber_Kill_Chain.pdf): defensive application and investigation questions across the stages.

### Supporting defensive references

These resources support particular controls discussed in the guide; they are not additional stages or replacements for the Cyber Kill Chain.

4. [NIST SP 800-61 Rev. 3 - Incident Response Recommendations and Considerations for Cybersecurity Risk Management](https://csrc.nist.gov/pubs/sp/800/61/r3/final): incident handling and recovery guidance.
5. [CISA - Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog): an input to vulnerability prioritization relevant to exploitation prevention.
6. [CISA - Implementing Phishing-Resistant MFA (PDF)](https://www.cisa.gov/sites/default/files/2023-01/fact-sheet-implementing-phishing-resistant-mfa-508c.pdf): authentication protections relevant to account-based intrusion paths.
7. [CISA and partners - Identity and Access Management: Recommended Best Practices for Administrators (PDF)](https://www.cisa.gov/sites/default/files/2023-12/ESF%20IDENTITY%20AND%20ACCESS%20MANAGEMENT%20RECOMMENDED%20BEST%20PRACTICES%20FOR%20ADMINISTRATORS%20PP-23-0248_508C.pdf): identity and privilege controls.
8. [CISA - #StopRansomware Guide](https://www.cisa.gov/stopransomware/ransomware-guide): prevention, containment, and recovery guidance relevant to impact objectives.

Some publisher sites restrict automated access or move documents. If a direct PDF is unavailable, use the publisher's overview page or search the exact document title on its official site.

---

Cyber Kill Chain is a Lockheed Martin framework. This guide is an independent educational explanation and does not imply endorsement by Lockheed Martin.

---

<div align="center">

**Author / Gresa Hisa**

</div>
