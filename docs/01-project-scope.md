# SafeX SOC Phishing Playbook — Project Scope

## Document Information

| Field | Value |
|---|---|
| Project | Blue Team – Defensive Exercise |
| Organization | SafeX Solutions |
| Module ID | SOC-PLB-001 |
| Module Title | Phishing Email Investigation and Response Playbook |
| Group | Group 14 |
| Author | Hammad |
| Contribution | Individual Week 2 Module |
| Version | 0.1 |
| Status | Draft |
| Classification | Internal / Academic Use |

---

## 1. Purpose

This document defines the scope, objectives, boundaries, assumptions,
responsibilities, interfaces, acceptance criteria, and expected outputs of the
SafeX phishing incident-response module.

The module is intended to provide a repeatable SOC procedure for investigating
and responding to phishing emails and related account or endpoint compromise.

---

## 2. Selected Incident Type

The selected incident type is:

**Phishing email and related identity or endpoint compromise**

The module covers common phishing variants including:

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
- malicious forwarding or inbox rules.

---

## 3. Project Objective

The primary objective is to design, build, test, and document a professional
SOC playbook that enables an analyst to:

1. Receive and record a phishing alert.
2. Preserve the original email and related evidence.
3. Determine whether the email is benign, suspicious, or malicious.
4. Extract relevant indicators of compromise.
5. Investigate suspicious infrastructure using passive OSINT.
6. Determine whether users interacted with the email.
7. Identify affected recipients, accounts, and endpoints.
8. Assign an appropriate risk and severity level.
9. Recommend or initiate authorized containment actions.
10. Escalate identity, endpoint, malware, or business-impact cases.
11. Support recovery and validation.
12. Document the incident and lessons learned.

---

## 4. Deliverables

The module will produce:

- a structured SOC phishing-response report;
- a detailed analyst playbook;
- passive OSINT methodology;
- email parsing and IOC extraction source code;
- fictional `.eml` samples;
- automated tests;
- severity and risk-scoring methodology;
- workflow diagrams;
- analyst checklists;
- incident-response templates;
- demonstration evidence;
- screenshots;
- GitHub-ready repository;
- daily and final progress reports;
- explanation-video script;
- final working demonstration.

---

## 5. In-Scope Activities

### 5.1 Alert Intake

- user-reported suspicious emails;
- email-security alerts;
- SIEM-generated phishing alerts;
- EDR notifications related to email activity;
- identity alerts following suspected phishing;
- third-party notifications;
- threat-intelligence notifications.

### 5.2 Email Preservation

- saving the original email as `.eml`;
- recording the collection time;
- calculating a SHA-256 hash;
- preserving the original message headers;
- recording storage location;
- maintaining an evidence log.

### 5.3 Email Analysis

- sender address analysis;
- display-name analysis;
- Reply-To analysis;
- Return-Path analysis;
- Message-ID review;
- Received-header review;
- Authentication-Results review;
- SPF interpretation;
- DKIM interpretation;
- DMARC interpretation;
- subject-line review;
- URL extraction;
- domain extraction;
- IP extraction;
- attachment identification;
- attachment hash calculation without execution.

### 5.4 Passive OSINT

- WHOIS domain-registration review;
- Certificate Transparency review using `crt.sh`;
- passive Shodan review;
- public DNS analysis;
- registrar and nameserver review;
- certificate-history review;
- domain-age assessment;
- hosting and ASN context;
- related-subdomain identification.

### 5.5 User Interaction Assessment

- whether the email was opened;
- whether a link was clicked;
- whether a QR code was scanned;
- whether an attachment was downloaded;
- whether an attachment was opened;
- whether credentials were entered;
- whether MFA was approved;
- whether software was installed;
- whether unusual account activity was observed.

### 5.6 Incident Scoping

- identifying all recipients;
- identifying users who interacted;
- identifying affected mailboxes;
- identifying affected endpoints;
- identifying business units involved;
- identifying executives or privileged accounts;
- identifying related messages;
- identifying related IOCs.

### 5.7 Risk and Severity Assessment

- transparent indicator-based scoring;
- analyst validation;
- business-impact consideration;
- account-compromise consideration;
- endpoint-compromise consideration;
- scope consideration;
- classification as informational, low, medium, high, or critical.

### 5.8 Response

- malicious-email removal recommendation;
- sender, domain, URL, IP, and hash blocking recommendation;
- password-reset recommendation;
- session-revocation recommendation;
- MFA review and re-registration recommendation;
- inbox-rule review;
- forwarding-rule review;
- OAuth permission review;
- endpoint-isolation escalation;
- malware-analysis escalation;
- management escalation;
- user notification;
- recovery validation;
- case closure.

### 5.9 Documentation

- incident ticket;
- evidence log;
- user-interview form;
- escalation form;
- containment checklist;
- recovery checklist;
- closure checklist;
- lessons-learned report;
- progress documentation.

---

## 6. Out-of-Scope Activities

The module does not directly perform:

- unauthorized active scanning;
- exploitation;
- password cracking;
- credential testing;
- destructive malware execution;
- uncontrolled malware detonation;
- full malware reverse engineering;
- full disk imaging;
- enterprise-wide forensic acquisition;
- network-wide packet capture;
- email-server administration;
- production firewall changes;
- production EDR policy changes;
- legal investigation;
- law-enforcement notification;
- public disclosure without authorization;
- real-world phishing campaigns;
- phishing delivery to employees;
- active interaction with attacker infrastructure.

The playbook may recommend or escalate these activities to authorized teams.

---

## 7. Safety and Ethical Boundaries

The project will use:

- fictional or sanitized email samples;
- reserved example domains;
- passive public-information sources;
- non-malicious attachments;
- simulated user interaction;
- simulated incident tickets;
- controlled local testing.

The project will not:

- open suspicious URLs in a normal browser;
- execute unknown attachments;
- upload confidential files to public analysis services;
- include credentials, tokens, or secrets;
- expose personal employee information;
- contact suspected attackers;
- perform unauthorized scanning;
- publish private company communications.

---

## 8. Intended Audience

The playbook is intended for:

- Tier 1 SOC analysts;
- Tier 2 SOC analysts;
- incident responders;
- email administrators;
- identity administrators;
- endpoint and EDR teams;
- security managers;
- interns and junior analysts;
- university evaluators.

The document will be written so that a junior analyst can follow it while a
senior analyst can verify the reasoning and escalation decisions.

---

## 9. Roles and Responsibilities

### 9.1 Tier 1 SOC Analyst

Responsible for:

- receiving the alert;
- creating the incident record;
- preserving the original message;
- performing initial header analysis;
- extracting IOCs;
- conducting approved passive OSINT;
- interviewing the user;
- assigning preliminary severity;
- escalating when required.

### 9.2 Tier 2 SOC Analyst

Responsible for:

- confirming maliciousness;
- validating scope;
- correlating email, identity, and endpoint evidence;
- directing containment;
- coordinating with other teams;
- approving closure or further escalation.

### 9.3 Email Administrator

Responsible for:

- searching mailboxes;
- tracing message delivery;
- removing confirmed malicious emails;
- blocking approved sender or domain indicators;
- providing recipient and delivery details.

### 9.4 Identity Administrator

Responsible for:

- password resets;
- session revocation;
- MFA review or re-registration;
- account recovery-method review;
- inbox and forwarding-rule review;
- OAuth permission review.

### 9.5 Endpoint or EDR Team

Responsible for:

- endpoint telemetry review;
- endpoint isolation;
- process and persistence analysis;
- malicious-file removal;
- endpoint recovery validation.

### 9.6 Incident Manager or Group Leader

Responsible for:

- major-incident coordination;
- cross-team task assignment;
- management communication;
- approval of high-impact actions;
- post-incident review oversight.

---

## 10. Module Inputs

The phishing module may receive:

- a suspicious `.eml` file;
- a user report;
- a mail-gateway alert;
- a SIEM alert;
- an EDR alert;
- an identity alert;
- threat-intelligence indicators;
- message-trace information;
- recipient lists;
- user-interaction details;
- account-login information;
- endpoint information.

---

## 11. Module Outputs

The phishing module will produce:

- incident classification;
- severity level;
- risk score;
- extracted IOCs;
- header-analysis findings;
- passive OSINT findings;
- user-interaction status;
- recipient scope;
- containment recommendations;
- identity-response request;
- endpoint-investigation request;
- evidence package;
- completed incident ticket;
- recovery-validation record;
- closure report;
- lessons learned;
- detection-improvement recommendations.

---

## 12. Group 14 Integration Matrix

The table below is provisional until all Group 14 module assignments are
confirmed.

| Security Area | Phishing Module Ownership | External Module Interface |
|---|---|---|
| Phishing alert intake | Full ownership | SIEM module may provide initial alert |
| Email-header analysis | Full ownership | Results may feed threat intelligence or SIEM |
| IOC extraction | Full ownership | IOCs may be consumed by detection modules |
| Passive OSINT | Phishing-specific ownership | Shared OSINT module may provide standards |
| Risk scoring | Phishing-specific ownership | Group risk model may provide common severity scale |
| User interview | Full ownership | Awareness module may use recurring findings |
| Email containment | Procedure and escalation | Email administration performs changes |
| Identity containment | Detection and escalation | IAM module performs account actions |
| Endpoint compromise | Initial decision and escalation | EDR or forensics module performs deeper analysis |
| Malware analysis | Metadata and hash collection only | Malware module handles detonation or reversing |
| Communications | Phishing-specific templates | Communications module may handle broad notices |
| Lessons learned | Phishing-specific findings | Governance module may consolidate results |
| Final reporting | Individual module report | Group leader may merge all modules |

Unconfirmed assignments will remain marked as:

**TBC — pending Group 14 confirmation**

---

## 13. Assumptions

The project currently assumes that:

1. SafeX Solutions uses business email.
2. Employees can report suspicious emails.
3. SOC personnel can obtain original message headers.
4. Authorized administrators can review authentication records.
5. Email administrators can search for delivered messages.
6. Password resets and session revocation are available.
7. Endpoints use antivirus or EDR.
8. Production changes require authorization.
9. The demonstration will use fictional or sanitized information.
10. GitHub will not contain confidential information.
11. Shodan use will remain passive.
12. WHOIS and Certificate Transparency findings are contextual evidence.
13. OSINT observations alone do not prove maliciousness.
14. The final playbook must integrate with other Group 14 modules.

---

## 14. Constraints

The project is constrained by:

- a five-to-seven-day completion period;
- individual Week 2 contribution requirements;
- coordination with six other members;
- limited access to enterprise systems;
- passive-only OSINT requirements;
- no authorization for active testing;
- mandatory source code;
- mandatory screenshots;
- mandatory GitHub repository;
- mandatory working demonstration;
- mandatory progress report;
- mandatory explanation video;
- privacy and confidentiality requirements.

---

## 15. Acceptance Criteria

The module will be accepted when:

1. A junior analyst can follow the procedure without guessing.
2. Every major action has an assigned owner.
3. Every major action identifies required evidence.
4. Escalation criteria are clearly defined.
5. Passive and active activities are clearly distinguished.
6. WHOIS, `crt.sh`, and Shodan are documented.
7. Original emails and evidence are preserved safely.
8. Links and attachments are handled without unsafe execution.
9. The playbook integrates with other SOC functions.
10. The demonstration is repeatable.
11. Conclusions are based on evidence.
12. Limitations are documented.
13. Source code works on at least one fictional `.eml` sample.
14. Automated tests pass.
15. Screenshots show the module working.
16. The repository is organized and free of secrets.
17. The explanation video covers architecture, tools, challenges, and demo.

---

## 16. Definition of Done

The module is complete only when all of the following are finished:

### Documentation

- scope approved;
- roles documented;
- incident lifecycle documented;
- severity model documented;
- escalation criteria documented;
- evidence handling documented;
- references included.

### Technical Component

- `.eml` parser implemented;
- IOC extraction implemented;
- malformed input handled safely;
- output reproducible;
- no suspicious content executed;
- tests completed.

### SOC Workflow

- alert intake demonstrated;
- triage demonstrated;
- header analysis demonstrated;
- passive OSINT demonstrated;
- severity assigned;
- containment selected;
- escalation demonstrated;
- recovery validated;
- closure documented.

### Submission Package

- report completed;
- README completed;
- screenshots numbered;
- GitHub-ready repository prepared;
- progress report completed;
- video recorded;
- sensitive-data review completed;
- group integration confirmed;
- leader feedback submitted privately.

---

## 17. Project Risks

| Risk | Impact | Mitigation |
|---|---|---|
| Another member selects phishing | High | Confirm module ownership immediately |
| Group responsibilities remain unclear | High | Maintain written integration matrix |
| No enterprise email access | Medium | Use controlled `.eml` samples |
| Shodan data is limited or outdated | Low | Record limitations honestly |
| Screenshots are collected too late | Medium | Capture evidence during each phase |
| Report becomes overly theoretical | High | Include code, samples, templates, and completed forms |
| Unsafe attachment handling | High | Parse only and never execute |
| Sensitive information enters GitHub | High | Use fictional data and inspect before upload |
| Video exceeds time limit | Medium | Use a timed script and rehearse |
| Module overlaps another member | High | Confirm ownership before finalizing interfaces |

---

## 18. Immediate Dependencies

The following information is still required from Group 14:

- module title of each member;
- one-line scope of each module;
- Group Leader name;
- common risk scale, if one exists;
- shared repository or individual repository decision;
- final deadline;
- report template requirements;
- demo operating-system requirements;
- screenshot naming requirements.

---

## 19. Administrative Requirement

Anonymous Group Leader feedback must be submitted through the official weekly
feedback form by Friday.

This feedback is private and must not be committed to the GitHub repository.

---

## 20. Current Status

| Component | Status |
|---|---|
| Incident selected | Complete |
| Initial scope | Complete |
| Out-of-scope boundaries | Complete |
| Roles defined | Draft complete |
| Inputs and outputs | Draft complete |
| Integration matrix | Awaiting Group 14 confirmation |
| Assumptions | Draft complete |
| Acceptance criteria | Complete |
| Definition of done | Complete |
| Group confirmation | Pending |

