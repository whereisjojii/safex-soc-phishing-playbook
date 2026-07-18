# Reference Gap Analysis — SOCFortress IRP-Phishing

## Document Information

| Field | Value |
|---|---|
| Project | SafeX Solutions Blue Team – Defensive Exercise |
| Module | SOC-PLB-001: Phishing Email Investigation and Response |
| Group | Group 14 |
| Author | Hammad |
| Version | 0.1 |
| Status | Draft |
| Reference reviewed | SOCFortress IRP-Phishing |
| Review purpose | Identify reusable concepts, missing requirements, and SafeX-specific improvements |

---

## 1. Purpose

This document evaluates the public SOCFortress `IRP-Phishing` playbook as a
research reference for the SafeX Solutions phishing incident-response module.

The purpose of the review is to:

- identify useful incident-response concepts;
- determine which areas are too generic for direct use;
- identify missing SafeX assignment requirements;
- avoid copying or redistributing unlicensed material;
- define the original components that must be developed;
- establish a stronger and more detailed SafeX implementation.

The SOCFortress repository is treated as an external research reference only.
Its text, images, and editable workflow diagrams will not be redistributed in
the SafeX repository.

---

## 2. Reference Overview

The reviewed phishing playbook is organized into the following phases:

1. Preparation
2. Detect
3. Analyze
4. Contain / Eradicate
5. Recover
6. Post Incident

The repository contains:

- one main phishing playbook in Markdown;
- five exported phishing workflow diagrams;
- one editable Draw.io workflow file.

The reviewed workflow images cover:

- detection;
- analysis;
- containment and eradication;
- recovery;
- post-incident activities.

No licence file was located during the local repository review. Therefore, the
SafeX project will not directly copy or redistribute the upstream text,
workflow images, or editable diagrams.

---

## 3. Useful Reference Content

### 3.1 Preparation

The reference recommends:

- maintaining a list of company-owned domains;
- defining authorized domain-registration personnel;
- preparing employee and third-party notification templates;
- deploying anti-malware, anti-spam, and anti-phishing controls;
- ensuring users know how to report suspicious emails;
- detecting Office applications that spawn command interpreters;
- conducting phishing incident-response exercises;
- reviewing threat intelligence;
- maintaining asset inventories and contact lists.

These are useful preparation concepts and will be redesigned for the SafeX
environment.

### 3.2 Detection

The reference identifies several alert sources:

- user-submitted tickets;
- SIEM alerts;
- antivirus and EDR alerts;
- DNS reports;
- proxy reports;
- mail-server errors;
- third-party notifications;
- ISP and mail-provider notifications.

It also identifies major phishing risks, including:

- credential theft;
- malware delivery;
- financial loss;
- data loss;
- regulatory impact.

### 3.3 Initial Data Collection

The reference recommends collecting contextual information about:

- domains;
- registrars;
- domain ownership;
- IP addresses;
- redirects;
- website technologies;
- IP ownership;
- geolocation;
- other domains hosted on the same IP.

This supports the SafeX requirement to use passive OSINT tools.

### 3.4 Categorization and Triage

The reference distinguishes between:

- phishing;
- spear phishing;
- whaling;
- spam;
- business email compromise;
- malicious forwarding rules.

It also recommends determining:

- message impact;
- financial impact;
- data-loss impact;
- number of recipients;
- users who opened attachments;
- users who clicked links;
- users who submitted information.

### 3.5 Analysis

The reference recommends:

- senior analyst validation;
- false-positive review;
- hash validation;
- URL validation;
- sender, subject, attachment, domain, IP, and address extraction;
- threat-intelligence searches;
- endpoint forensics;
- enterprise-wide IOC searches;
- mail filtering updates;
- firewall and IDS rule updates;
- EDR searches;
- repeated scope validation.

### 3.6 Containment and Eradication

The reference recommends:

- updating spam filters;
- updating firewall and proxy rules;
- DNS blocking;
- reporting malicious sites to third parties;
- determining whether messages were read;
- determining whether links were clicked;
- determining whether attachments were opened;
- escalating malicious attachments to a malware playbook;
- deleting malicious emails from inboxes;
- deleting downloaded attachments;
- monitoring for related messages, connections, and files.

### 3.7 Recovery

The reference recommends:

- reviewing temporary blocking rules;
- determining which defensive rules should remain;
- validating that legitimate activity is not blocked;
- confirming endpoint recovery;
- reviewing spam-filter, firewall, proxy, and EDR changes.

### 3.8 Post-Incident Activity

The reference recommends:

- documenting what worked;
- documenting what failed;
- updating policies and procedures;
- updating playbooks and runbooks;
- updating SIEM, anti-spam, gateway, and EDR detections;
- reviewing defensive controls after six months;
- providing phishing awareness training.

---

## 4. Gap Analysis

| Requirement | SOCFortress coverage | Gap identified | SafeX improvement |
|---|---|---|---|
| Project scope | Very general | No SafeX-specific boundaries | Create formal scope, exclusions, assumptions, and acceptance criteria |
| Group integration | Not covered | No ownership model for seven members | Add Group 14 responsibility and interface matrix |
| Analyst roles | Partial | No clear Tier 1/Tier 2 ownership per step | Assign owner, input, action, evidence, output, and escalation to each procedure |
| Numbered procedure | Not covered | Primarily checklist-style guidance | Create unique procedure IDs such as PH-INT-01 and PH-ANL-01 |
| Email preservation | Limited | No detailed original-message preservation process | Add `.eml` preservation, hashing, storage, and evidence logging |
| Header analysis | Minimal | No detailed header workflow | Add From, Reply-To, Return-Path, Received, Message-ID, and Authentication-Results analysis |
| SPF analysis | Not detailed | No interpretation guidance | Add SPF result interpretation and limitations |
| DKIM analysis | Not detailed | No signature interpretation | Add DKIM validation workflow and limitations |
| DMARC analysis | Not detailed | No alignment interpretation | Add DMARC alignment and policy interpretation |
| Passive WHOIS | Partial concept | No exact analyst procedure | Add command, evidence fields, interpretation, and limitations |
| Certificate Transparency | Not covered | Required technology missing | Add `crt.sh` methodology and evidence table |
| Shodan | Not covered | Required technology missing | Add passive Shodan methodology and safety restrictions |
| Domain age | Mentioned indirectly | No risk interpretation | Add domain-age context without treating it as proof |
| User interview | Very limited | No structured questionnaire | Create user-interview template and interaction decision tree |
| Link-click response | Partial | No detailed identity review | Add login, proxy, browser, token, and session-review actions |
| Credential submission | Insufficient | No full account-containment workflow | Add password reset, session revocation, MFA review, inbox-rule review, and OAuth review |
| Attachment opened | Partial | Only redirects to malware playbook | Add endpoint isolation and EDR escalation criteria |
| QR phishing | Not covered | Modern phishing type missing | Add QR-code phishing branch |
| OAuth phishing | Not covered | Cloud account risk missing | Add malicious consent and token-revocation procedure |
| MFA fatigue | Not covered | Identity attack branch missing | Add MFA approval and account-compromise branch |
| Business email compromise | Mentioned | No detailed BEC procedure | Add financial transaction, mailbox rule, and executive escalation checks |
| Evidence handling | Not detailed | No chain-of-custody process | Add evidence log, timestamps, SHA-256, storage location, and collector details |
| External upload safety | Not addressed | Public-analysis tools may expose confidential data | Require authorization and sanitization before VirusTotal, URLScan, or sandbox submission |
| Risk scoring | Not covered | No transparent scoring method | Create indicator-based risk score |
| Severity matrix | Not detailed | No consistent classification criteria | Define informational, low, medium, high, and critical levels |
| Escalation criteria | General | No measurable triggers | Define escalation based on credentials, execution, executives, scope, and business impact |
| Responsible disclosure | Minimal | No authorization and communication limits | Add legal, privacy, and authorized third-party reporting guidance |
| Source code | Not provided | Assignment requires working files | Build original `.eml` parser and IOC extraction script |
| Sample data | Not provided | No controlled demonstration package | Create fictional benign, suspicious, and confirmed-phishing samples |
| Automated tests | Not provided | No validation evidence | Add unit tests and manual test matrix |
| Screenshots | Reference diagrams only | No SafeX demonstration evidence | Capture numbered project screenshots |
| Progress report | Not covered | Mandatory deliverable missing | Maintain daily and final progress reports |
| Explanation video | Not covered | Mandatory deliverable missing | Create 7–10 minute script and shot list |
| Current framework mapping | Traditional incident phases | Needs modern standards alignment | Map operational procedures to current NIST incident-response concepts |
| Metrics | Minimal | No operational KPIs | Add acknowledgement, triage, containment, removal, and recovery metrics |
| Closure criteria | Weak | No formal definition of completion | Add closure checklist and recovery validation |
| False-positive handling | Mentioned briefly | No closure process | Add benign classification and false-positive closure path |
| Diagram originality | Existing upstream diagrams | Reuse permission unclear | Create original SafeX Draw.io or Mermaid diagrams |

---

## 5. Quality Issues Identified in the Reference

The reviewed material contains several issues that prevent it from being used
directly as a professional SafeX deliverable:

- generic placeholders such as `Tool1` and `Tool2`;
- incomplete scope statement;
- inconsistent spelling and grammar;
- duplicated `Update Scope` section;
- malformed Markdown tags;
- vague action ownership;
- limited evidence-preservation guidance;
- no detailed email-header analysis;
- no passive Certificate Transparency procedure;
- no Shodan methodology;
- no source code;
- no automated tests;
- no SafeX-specific environment assumptions;
- no Group 14 integration model;
- no video or progress-report material;
- no clear licence file found during local inspection.

These issues do not make the reference unusable. They mean it should be used as
a conceptual baseline rather than as a submission-ready playbook.

---

## 6. SafeX Design Decisions

The SafeX phishing module will use the following design decisions:

1. Every operational action will have a unique procedure ID.
2. Every procedure will identify an owner.
3. Every procedure will define required evidence.
4. Every procedure will identify escalation conditions.
5. Passive OSINT observations will be separated from analyst conclusions.
6. Suspicious links and attachments will not be opened directly.
7. Public file-analysis services will not receive confidential material
   without authorization.
8. All demonstration infrastructure will be fictional or sanitized.
9. Original SafeX workflows will be created rather than copying upstream
   diagrams.
10. The playbook will support junior analysts while retaining escalation paths
    for senior analysts.
11. Risk scoring will support, but not replace, analyst judgment.
12. Closure will require documented containment and recovery validation.

---

## 7. Components to Be Independently Developed

The following SafeX components will be created independently:

- project scope;
- Group 14 integration matrix;
- phishing threat model;
- numbered SOC procedures;
- alert intake workflow;
- email-header analysis workflow;
- SPF, DKIM, and DMARC guidance;
- WHOIS procedure;
- `crt.sh` procedure;
- Shodan procedure;
- user-interview process;
- severity matrix;
- risk-scoring model;
- credential-compromise response;
- endpoint-compromise escalation;
- evidence-preservation process;
- incident templates;
- analyst checklists;
- `.eml` parsing source code;
- IOC extraction;
- automated tests;
- fictional demonstration data;
- original diagrams;
- final report;
- progress report;
- explanation-video script.

---

## 8. Reference-Use Decision

The SOCFortress IRP-Phishing repository will be used only as a public research
reference.

The SafeX project will not redistribute:

- upstream workflow PNG files;
- the upstream Draw.io file;
- copied sections of the upstream README;
- upstream project structure presented as original work.

All SafeX procedures, diagrams, templates, scripts, tests, screenshots, and
demonstration artefacts will be independently created.

---

## 9. Conclusion

The SOCFortress phishing playbook provides a useful high-level incident
response lifecycle and several practical defensive ideas. However, it does not
fully satisfy the SafeX assignment requirements.

The SafeX implementation must significantly extend the reference by adding:

- detailed analyst-level instructions;
- role-based ownership;
- email-header and authentication analysis;
- required passive OSINT technologies;
- evidence handling;
- risk and severity assessment;
- source code;
- testing;
- demonstration artefacts;
- Group 14 integration;
- progress documentation;
- explanation-video material.

The final SafeX playbook will therefore be an original, more detailed, safer,
and academically defensible implementation.
