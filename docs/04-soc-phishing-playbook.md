# SOC-PLB-001: Phishing Email Investigation and Response Playbook

## Document Control

| Field | Value |
|---|---|
| Organization | SafeX Solutions |
| Project | Blue Team – Defensive Exercise |
| Group | Group 14 |
| Playbook ID | SOC-PLB-001 |
| Incident Type | Phishing |
| Author | Hammad |
| Version | 0.1 |
| Status | Draft |
| Classification | Internal / Academic Use |
| Review Frequency | Every six months or after a major phishing incident |
| Approved By | TBC |
| Effective Date | TBC |

## Version History

| Version | Date | Author | Description |
|---|---|---|---|
| 0.1 | 2026-07-19 | Hammad | Initial playbook structure |
| 0.2 | TBC | Hammad | Investigation and containment procedures |
| 1.0 | TBC | Hammad | Final approved submission |

---

# 1. Purpose

This playbook provides a repeatable procedure for detecting, validating,
investigating, containing, eradicating, recovering from, and documenting
phishing incidents affecting SafeX Solutions.

It is designed to help SOC analysts:

- preserve evidence correctly;
- distinguish benign, suspicious, and malicious emails;
- identify user interaction;
- extract and enrich indicators of compromise;
- assess account and endpoint impact;
- assign severity consistently;
- escalate to the correct team;
- document containment and recovery;
- close incidents using defined criteria.

---

# 2. Scope

This playbook applies to:

- generic phishing;
- spear phishing;
- whaling;
- business email compromise;
- credential-harvesting links;
- malicious attachments;
- QR-code phishing;
- OAuth consent phishing;
- display-name impersonation;
- lookalike domains;
- email spoofing;
- MFA fatigue following credential theft;
- malicious forwarding and inbox rules;
- phishing sent from compromised trusted accounts.

This playbook covers the response lifecycle from initial alert through
post-incident review.

---

# 3. Out-of-Scope Activities

This playbook does not authorize analysts to:

- actively scan third-party infrastructure;
- exploit suspicious systems;
- test credentials;
- execute unknown attachments;
- detonate malware outside an approved sandbox;
- perform full malware reverse engineering;
- contact suspected attackers;
- remove production data without approval;
- make production firewall or email changes without authority;
- disclose incidents publicly;
- contact law enforcement without management approval.

These activities must be escalated to authorized personnel.

---

# 4. Intended Audience

This playbook is intended for:

- Tier 1 SOC analysts;
- Tier 2 SOC analysts;
- incident responders;
- email administrators;
- identity administrators;
- endpoint and EDR teams;
- security managers;
- junior analysts and interns.

---

# 5. Roles and Responsibilities

## 5.1 Tier 1 SOC Analyst

The Tier 1 analyst is responsible for:

- receiving the alert;
- creating the incident record;
- preserving the original message;
- performing initial header analysis;
- extracting indicators;
- conducting approved passive OSINT;
- interviewing the affected user;
- assigning preliminary severity;
- escalating when required.

## 5.2 Tier 2 SOC Analyst

The Tier 2 analyst is responsible for:

- confirming maliciousness;
- validating scope;
- correlating email, identity, and endpoint evidence;
- directing containment;
- approving IOC blocking recommendations;
- coordinating with other teams;
- approving closure or further escalation.

## 5.3 Email Administrator

The email administrator is responsible for:

- message tracing;
- mailbox searches;
- recipient identification;
- malicious email removal;
- approved sender, domain, or URL blocking;
- providing delivery evidence.

## 5.4 Identity Administrator

The identity administrator is responsible for:

- password resets;
- session revocation;
- MFA review and re-registration;
- inbox and forwarding-rule review;
- OAuth permission review;
- account recovery validation.

## 5.5 Endpoint or EDR Team

The endpoint or EDR team is responsible for:

- endpoint telemetry review;
- host isolation;
- malicious process investigation;
- persistence review;
- file removal;
- endpoint recovery validation.

## 5.6 Incident Manager

The incident manager is responsible for:

- major-incident coordination;
- management communication;
- cross-team assignment;
- approval of high-impact actions;
- post-incident review oversight.

---

# 6. Authority Levels

## 6.1 Actions Tier 1 May Perform

Tier 1 may:

- create and update the incident ticket;
- preserve the original email;
- extract headers and IOCs;
- perform passive WHOIS, crt.sh, DNS, and Shodan research;
- interview the user;
- assign preliminary severity;
- recommend containment;
- escalate the case.

## 6.2 Actions Requiring Tier 2 or Management Approval

The following normally require approval:

- production domain or URL blocking;
- enterprise-wide email removal;
- endpoint isolation;
- password reset for privileged users;
- organization-wide notification;
- third-party takedown requests;
- external disclosure;
- legal or regulatory notification.

## 6.3 Actions Performed by Other Teams

The SOC analyst may request, but not necessarily perform:

- mailbox purge;
- password reset;
- session revocation;
- MFA reset;
- OAuth revocation;
- endpoint containment;
- malware analysis;
- financial transaction suspension.

---

# 7. Required Tools and Access

The analyst should have authorized access to:

- incident-ticketing system;
- email gateway or message-trace system;
- original email export capability;
- SIEM;
- DNS logs;
- proxy logs;
- identity-provider logs;
- MFA logs;
- mailbox audit logs;
- EDR or endpoint telemetry;
- approved evidence-storage location;
- WHOIS client or public WHOIS service;
- crt.sh;
- Shodan;
- approved text editor;
- local Python environment;
- SafeX phishing triage script.

Absence of a tool must be documented in the ticket.

---

# 8. Required Data Sources

| Data Source | Purpose |
|---|---|
| Original `.eml` file | Preserve the complete message and headers |
| Email gateway logs | Review filtering and delivery |
| Message trace | Identify recipients |
| SIEM | Correlate related activity |
| DNS logs | Review suspicious domain resolution |
| Proxy logs | Review link access and downloads |
| Identity logs | Review suspicious authentication |
| MFA logs | Review unexpected prompts or approvals |
| Mailbox audit logs | Review rule and forwarding changes |
| EDR telemetry | Review endpoint activity |
| WHOIS | Review registration context |
| crt.sh | Review certificates and related subdomains |
| Shodan | Review passively indexed infrastructure |
| User interview | Confirm interaction and business context |
| Evidence log | Track collected evidence |

---

# 9. Preparation

## PH-PRE-01 — Maintain Contact and Escalation Paths

**Owner:** Incident Manager  
**Frequency:** Quarterly and after organizational changes

**Action:**

Maintain current contact information for:

- SOC Tier 1;
- SOC Tier 2;
- email administration;
- identity administration;
- endpoint or EDR team;
- finance;
- legal or compliance;
- management;
- communications.

**Evidence:**

- reviewed contact list;
- review date;
- reviewer name.

**Output:** Current escalation directory.

---

## PH-PRE-02 — Confirm Evidence Storage

**Owner:** SOC Lead  
**Frequency:** Quarterly

**Action:**

Confirm that analysts have access to an approved evidence-storage location
that supports:

- access control;
- timestamp preservation;
- file hashing;
- case-based organization;
- retention requirements.

**Output:** Verified evidence-storage location.

---

## PH-PRE-03 — Validate Required Access

**Owner:** SOC Lead  
**Frequency:** Quarterly

**Action:**

Confirm analysts can access:

- ticketing;
- message trace;
- email headers;
- SIEM;
- identity logs;
- EDR telemetry;
- passive OSINT tools.

Document missing access and assign remediation.

---

## PH-PRE-04 — Maintain Company Domain Inventory

**Owner:** Security or IT Administration  
**Frequency:** Monthly

**Action:**

Maintain a list of:

- official SafeX domains;
- approved subdomains;
- approved email domains;
- authorized sending services;
- authorized certificate authorities;
- domain owners and administrators.

**Reason:**

This prevents analysts from incorrectly blocking legitimate SafeX assets.

---

## PH-PRE-05 — Maintain User Reporting Process

**Owner:** Security Awareness and SOC  
**Frequency:** Continuous

**Action:**

Ensure users know how to report suspicious messages through an approved
channel.

The reporting process should instruct users to:

- avoid forwarding the email normally;
- avoid clicking links;
- avoid opening attachments;
- preserve the message;
- report whether they interacted.

---

## PH-PRE-06 — Conduct Playbook Exercise

**Owner:** SOC Lead  
**Frequency:** At least annually

**Action:**

Conduct a controlled phishing-response tabletop or technical exercise.

Validate:

- contact paths;
- evidence handling;
- email removal;
- identity containment;
- endpoint escalation;
- communication templates;
- analyst understanding.

**Output:** Exercise report and improvement actions.

---

# 10. Alert Intake

## PH-INT-01 — Receive the Alert

**Owner:** Tier 1 SOC Analyst  
**Input:** User report, email alert, SIEM alert, EDR alert, or third-party notice

**Action:**

Record:

- alert source;
- date and time received;
- reporter;
- affected user;
- affected mailbox;
- affected device if known;
- subject;
- sender;
- reason for suspicion.

**Output:** Initial incident record.

**Escalate immediately when:**

- an executive or privileged account is involved;
- credentials were submitted;
- MFA was approved;
- an attachment was executed;
- financial activity is involved;
- multiple users are affected.

---

## PH-INT-02 — Assign a Case ID

**Owner:** Tier 1 SOC Analyst

Use the format:

```text
PH-YYYY-NNN

---

# 13. Email Validation and Header Analysis

## 13.1 Objective

The purpose of this phase is to determine whether the reported message is:

- benign;
- unwanted but non-malicious;
- suspicious;
- confirmed phishing;
- part of a wider compromise.

The analyst must evaluate the complete message rather than relying on one
indicator.

A failed SPF, DKIM, or DMARC result increases suspicion but does not by itself
prove that a message is malicious.

Similarly, successful email authentication does not prove that a message is
safe because a legitimate sender account or domain may be compromised.

---

## PH-ANL-01 — Create a Working Copy

**Owner:** Tier 1 SOC Analyst  
**Input:** Preserved original `.eml` evidence

**Action:**

1. Confirm the original evidence hash.
2. Copy the original `.eml` file into the working-evidence directory.
3. Perform analysis only on the working copy.
4. Record the working-copy path in the incident ticket.

Example:

```bash
cp evidence/original/PH-2026-001_original-message_20260719T120000Z.eml \
   evidence/working/PH-2026-001_analysis-copy.eml
