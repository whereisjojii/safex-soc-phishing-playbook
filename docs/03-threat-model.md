# SafeX Phishing Threat Model

## Document Information

| Field | Value |
|---|---|
| Project | SafeX Solutions Blue Team – Defensive Exercise |
| Module | SOC-PLB-001: Phishing Email Investigation and Response |
| Group | Group 14 |
| Author | Hammad |
| Version | 0.1 |
| Status | Draft |
| Classification | Internal / Academic Use |

---

## 1. Purpose

This threat model identifies the assets, users, systems, attack paths, trust
boundaries, indicators, impacts, defensive controls, and response requirements
associated with phishing attacks against SafeX Solutions.

The threat model supports the SOC playbook by defining:

- what must be protected;
- how phishing attacks may enter the environment;
- which actions create the greatest risk;
- which evidence sources are required;
- when incidents must be escalated;
- which teams are responsible for containment and recovery.

---

## 2. Threat Model Scope

This threat model covers phishing attacks delivered through:

- email;
- links;
- attachments;
- QR codes;
- cloud-sharing services;
- fake login pages;
- OAuth consent requests;
- business email compromise;
- executive impersonation;
- third-party account compromise;
- voice or helpdesk follow-up after an email;
- MFA fatigue following credential theft.

The model includes potential impact to:

- employee accounts;
- privileged accounts;
- endpoints;
- customer information;
- internal documents;
- financial processes;
- cloud services;
- SafeX branding and reputation.

---

## 3. Protected Assets

| Asset | Description | Security Importance |
|---|---|---|
| Employee email accounts | Business communication accounts used by staff | High |
| Privileged accounts | Administrative and security-management identities | Critical |
| Cloud sessions | Authenticated sessions and refresh tokens | Critical |
| MFA registrations | Authentication devices and approval mechanisms | Critical |
| Customer information | Customer records, correspondence, and project data | Critical |
| Internal documents | Policies, contracts, reports, and operational files | High |
| Source code | Internal or customer-related software and scripts | High |
| End-user workstations | Laptops and desktops used by employees | High |
| Email infrastructure | Mailboxes, gateways, filtering, and message-trace systems | Critical |
| Security telemetry | SIEM, EDR, proxy, DNS, identity, and audit logs | High |
| Financial processes | Invoices, payroll, vendor payments, and bank changes | Critical |
| SafeX brand | Company name, domains, logos, and public trust | High |
| Incident evidence | Original emails, logs, hashes, screenshots, and tickets | High |

---

## 4. Threat Actors

### 4.1 Opportunistic Cybercriminal

Likely objectives:

- credential theft;
- financial fraud;
- malware delivery;
- account resale;
- spam distribution.

Typical characteristics:

- high-volume campaigns;
- generic templates;
- common brands;
- weak personalization;
- disposable infrastructure.

### 4.2 Targeted Phishing Actor

Likely objectives:

- SafeX account compromise;
- internal data theft;
- customer access;
- persistence;
- lateral movement.

Typical characteristics:

- employee research;
- personalized messages;
- SafeX branding;
- role-specific lures;
- lookalike domains.

### 4.3 Business Email Compromise Actor

Likely objectives:

- invoice fraud;
- payroll diversion;
- unauthorized bank-detail changes;
- gift-card fraud;
- confidential financial information.

Typical characteristics:

- executive impersonation;
- vendor impersonation;
- compromised trusted mailbox;
- urgency and secrecy;
- limited use of malware.

### 4.4 Malware Distributor

Likely objectives:

- remote-access deployment;
- information theft;
- ransomware preparation;
- botnet installation;
- persistence.

Typical characteristics:

- malicious documents;
- archives;
- script files;
- password-protected attachments;
- fake invoices or delivery notices.

### 4.5 Compromised Third Party

A legitimate supplier, partner, customer, or cloud account may be compromised
and used to send phishing messages from a trusted address.

This scenario is particularly dangerous because:

- SPF, DKIM, and DMARC may pass;
- the sender may already be trusted;
- the message may match existing business activity;
- traditional domain-reputation checks may not identify the threat.

---

## 5. Entry Points

Phishing may enter SafeX through:

- employee email inboxes;
- shared mailboxes;
- contact forms;
- support addresses;
- recruitment addresses;
- cloud collaboration invitations;
- messaging applications;
- SMS or QR-code follow-up;
- compromised partner accounts;
- forwarded personal email;
- executive or finance communication channels.

---

## 6. Trust Boundaries

The following trust boundaries must be considered:

### Boundary 1 — Internet to Email Infrastructure

Untrusted external messages enter the company email environment through the
mail gateway.

Relevant controls:

- anti-spam;
- anti-phishing;
- malware scanning;
- attachment filtering;
- URL rewriting;
- SPF;
- DKIM;
- DMARC.

### Boundary 2 — Email Infrastructure to Employee Mailbox

A message that passes or bypasses filtering becomes visible to the employee.

Relevant risks:

- display-name impersonation;
- trusted-domain compromise;
- malicious attachment delivery;
- credential-harvesting links.

### Boundary 3 — Employee Mailbox to Web Browser

The user may open a link or scan a QR code.

Relevant risks:

- credential harvesting;
- browser exploitation;
- malicious download;
- OAuth consent;
- session theft.

### Boundary 4 — Employee Mailbox to Endpoint

The user may download or open an attachment.

Relevant risks:

- script execution;
- malware installation;
- persistence;
- credential theft;
- ransomware.

### Boundary 5 — Employee Identity to Cloud Services

Stolen credentials or session tokens may be used to access cloud applications.

Relevant risks:

- mailbox access;
- inbox-rule creation;
- data theft;
- OAuth abuse;
- internal phishing;
- privilege escalation.

### Boundary 6 — SafeX to External Analysis Services

Evidence may be submitted to third-party analysis platforms.

Relevant risks:

- disclosure of confidential documents;
- exposure of customer information;
- publication of internal URLs;
- loss of evidence control.

No confidential sample may be uploaded externally without authorization.

---

## 7. Primary Attack Scenarios

### Scenario PH-01 — Suspicious Email Delivered, No Interaction

**Description:**  
A phishing email reaches one or more employee inboxes, but no recipient clicks,
opens, scans, downloads, or submits information.

**Potential impact:**  
Limited, provided the message is identified and removed quickly.

**Required evidence:**

- original email;
- headers;
- recipient list;
- message trace;
- sender and domain information;
- embedded URLs;
- attachment metadata.

**Response priority:** Medium

**Primary actions:**

- preserve the message;
- validate maliciousness;
- identify all recipients;
- remove matching messages;
- block confirmed indicators;
- notify affected users;
- monitor for recurrence.

---

### Scenario PH-02 — Link Clicked, No Credentials Entered

**Description:**  
A user opens a link but reports that no credentials or sensitive information
were submitted.

**Potential impact:**

- browser-based download;
- tracking;
- redirect chain;
- session exposure;
- drive-by compromise.

**Required evidence:**

- URL;
- redirect information;
- DNS and proxy logs;
- browser history where authorized;
- download history;
- endpoint telemetry;
- user interview.

**Response priority:** High

**Primary actions:**

- block the URL and domain;
- review proxy and DNS activity;
- confirm whether any file was downloaded;
- review endpoint telemetry;
- review related authentication events;
- monitor the account and device.

---

### Scenario PH-03 — Credentials Entered

**Description:**  
A user submits credentials to a suspected phishing page.

**Potential impact:**

- account takeover;
- mailbox access;
- cloud data theft;
- internal phishing;
- MFA abuse;
- financial fraud.

**Required evidence:**

- user statement;
- target URL;
- identity-provider logs;
- login history;
- session records;
- MFA activity;
- mailbox rules;
- forwarding rules;
- OAuth permissions.

**Response priority:** Critical

**Primary actions:**

- reset the password;
- revoke active sessions;
- review MFA registrations;
- re-register MFA where required;
- review inbox and forwarding rules;
- review OAuth consent;
- identify unauthorized login activity;
- search for internal messages sent by the account;
- escalate to identity and incident-response teams.

---

### Scenario PH-04 — Attachment Downloaded but Not Opened

**Description:**  
The user downloads an attachment but reports that it was not opened.

**Potential impact:**

- accidental later execution;
- endpoint storage of malicious content;
- false user recollection.

**Required evidence:**

- attachment filename;
- attachment hash;
- download location;
- EDR telemetry;
- file-system metadata;
- email evidence.

**Response priority:** High

**Primary actions:**

- quarantine or delete the file through authorized tools;
- validate the file hash;
- review EDR telemetry;
- confirm no execution occurred;
- search other endpoints for the same hash.

---

### Scenario PH-05 — Attachment Opened or Executed

**Description:**  
A suspicious attachment is opened or executed.

**Potential impact:**

- malware execution;
- persistence;
- credential theft;
- command-and-control activity;
- ransomware;
- lateral movement.

**Required evidence:**

- file hash;
- process tree;
- command-line activity;
- network connections;
- EDR alerts;
- user and device details;
- related files and persistence indicators.

**Response priority:** Critical

**Primary actions:**

- isolate the endpoint where justified;
- escalate to EDR or malware-response personnel;
- preserve telemetry;
- search for related indicators;
- investigate credential exposure;
- begin endpoint containment and recovery.

---

### Scenario PH-06 — Business Email Compromise

**Description:**  
An attacker impersonates or compromises an executive, finance employee, vendor,
or trusted business contact.

**Potential impact:**

- fraudulent payment;
- payroll redirection;
- bank-detail modification;
- confidential data disclosure;
- reputational damage.

**Required evidence:**

- conversation history;
- sender and reply path;
- mailbox audit logs;
- payment request;
- account-change request;
- forwarding rules;
- authentication events;
- voice or secondary-channel verification.

**Response priority:** Critical

**Primary actions:**

- stop or verify financial activity;
- contact finance through an independent channel;
- preserve the entire email thread;
- review mailbox activity;
- review account rules and delegations;
- escalate to management and finance;
- contact banking or legal teams only through approved authority.

---

### Scenario PH-07 — QR-Code Phishing

**Description:**  
A QR code directs the user to a phishing or malicious page.

**Potential impact:**

- bypass of email URL scanning;
- mobile credential theft;
- MFA capture;
- personal-device exposure.

**Required evidence:**

- original image or email;
- decoded destination;
- mobile-device context;
- user interaction;
- destination-domain information.

**Response priority:** High or Critical depending on interaction

**Primary actions:**

- decode safely without visiting;
- investigate the destination passively;
- determine whether credentials were submitted;
- review mobile and identity activity;
- block the destination where approved.

---

### Scenario PH-08 — OAuth Consent Phishing

**Description:**  
A user grants a malicious cloud application access to their account.

**Potential impact:**

- persistent access without password reuse;
- mailbox reading;
- file access;
- contact access;
- data exfiltration.

**Required evidence:**

- application name;
- application ID;
- consent time;
- granted permissions;
- audit logs;
- affected user;
- cloud activity.

**Response priority:** Critical

**Primary actions:**

- revoke application consent;
- revoke sessions;
- review account activity;
- remove unauthorized tokens;
- review files and mailbox access;
- identify other users who granted consent.

---

### Scenario PH-09 — MFA Fatigue or Approval

**Description:**  
The user receives repeated MFA prompts or approves an unexpected request after
credential theft.

**Potential impact:**

- successful account takeover;
- session creation;
- cloud access;
- internal phishing.

**Required evidence:**

- MFA logs;
- device information;
- location;
- IP address;
- authentication timeline;
- user interview.

**Response priority:** Critical

**Primary actions:**

- revoke active sessions;
- reset credentials;
- reset or review MFA;
- investigate successful authentication;
- search for post-login activity;
- escalate immediately.

---

### Scenario PH-10 — Compromised Trusted Sender

**Description:**  
A phishing email is sent from a legitimate but compromised partner or employee
account.

**Potential impact:**

- high user trust;
- authentication checks may pass;
- conversation hijacking;
- payment fraud;
- malware delivery.

**Required evidence:**

- sender relationship;
- previous conversation;
- authentication results;
- writing-style differences;
- unusual request;
- independent sender verification.

**Response priority:** High or Critical

**Primary actions:**

- verify through a separate trusted channel;
- preserve the full conversation;
- avoid relying only on SPF, DKIM, or DMARC;
- search for other recipients;
- notify the partner through approved contacts.

---

## 8. Key Indicators

### 8.1 Email Indicators

- display-name and sender mismatch;
- sender and Reply-To mismatch;
- unusual Return-Path;
- authentication failures;
- unusual Message-ID domain;
- unexpected external sender;
- unusual urgency;
- secrecy request;
- payment or credential request;
- unexpected attachment;
- unusual language or formatting;
- conversation-history inconsistency.

### 8.2 URL and Domain Indicators

- lookalike domain;
- newly registered domain;
- unusual subdomain depth;
- misleading path;
- URL shortener;
- raw IP address;
- encoded redirect;
- unusual top-level domain;
- mismatch between visible and actual URL;
- certificate issued recently;
- domain hosted on suspicious infrastructure.

### 8.3 Attachment Indicators

- executable file;
- script file;
- macro-enabled document;
- archive;
- disk-image file;
- password-protected archive;
- double extension;
- unusual icon;
- HTML attachment;
- shortcut file;
- unexpected invoice or payroll document.

### 8.4 Identity Indicators

- unfamiliar login location;
- impossible travel;
- new device;
- unusual browser;
- repeated MFA prompts;
- MFA approval without user initiation;
- new inbox rule;
- new forwarding rule;
- unusual OAuth consent;
- internal phishing sent from the account.

### 8.5 Endpoint Indicators

- Office application spawning a command interpreter;
- PowerShell execution;
- script interpreter activity;
- suspicious child process;
- file written to a temporary directory;
- unusual scheduled task;
- persistence mechanism;
- outbound connection to a new domain;
- credential-access activity.

---

## 9. Required Data Sources

| Data Source | Purpose |
|---|---|
| Original `.eml` file | Preserve complete message and headers |
| Email gateway logs | Delivery and filtering evidence |
| Message trace | Identify recipients and delivery status |
| SIEM | Correlate events across systems |
| DNS logs | Identify domain resolution |
| Proxy logs | Identify URL access and downloads |
| EDR telemetry | Identify process execution and endpoint impact |
| Identity logs | Identify account compromise |
| MFA logs | Identify unexpected approvals |
| Mailbox audit logs | Identify rule changes and account misuse |
| WHOIS | Review registration context |
| `crt.sh` | Review certificate history and subdomains |
| Shodan | Review passively indexed infrastructure |
| User interview | Determine interaction and business context |
| Ticketing system | Maintain response record |

---

## 10. Existing and Assumed Controls

The threat model assumes the possible presence of:

- anti-spam filtering;
- anti-phishing filtering;
- malware scanning;
- SPF;
- DKIM;
- DMARC;
- antivirus or EDR;
- SIEM;
- DNS logging;
- proxy logging;
- identity-provider logging;
- MFA;
- user-reporting process;
- incident ticketing.

Task 1 previously identified that SafeX had SPF and DKIM configured but DMARC
was not yet enforcing rejection. This makes phishing detection and response
particularly relevant until stronger preventive enforcement is confirmed.

---

## 11. Risk Factors

Risk increases when:

- credentials were entered;
- MFA was approved;
- an attachment was executed;
- a privileged account is involved;
- an executive is involved;
- a finance process is involved;
- multiple recipients interacted;
- the message came from a trusted compromised account;
- suspicious account activity is confirmed;
- endpoint execution is confirmed;
- customer information may be exposed;
- business operations are disrupted.

---

## 12. Severity Guidance

| Severity | Threat-Model Condition |
|---|---|
| Informational | Benign or unwanted message with no security impact |
| Low | Suspicious message blocked before delivery |
| Medium | Malicious message delivered with no known interaction |
| High | Link clicked, QR code scanned, or attachment downloaded |
| Critical | Credentials entered, MFA approved, attachment executed, BEC, privileged-account compromise, or confirmed malicious activity |

Severity may be increased based on:

- business impact;
- affected-user privilege;
- number of users;
- customer exposure;
- regulatory impact;
- financial impact;
- confirmed persistence or lateral movement.

---

## 13. Response Dependencies

The phishing playbook depends on:

- email administration for message search and removal;
- identity administration for account containment;
- EDR or endpoint teams for host investigation;
- malware-response personnel for malicious-file analysis;
- finance for payment-fraud response;
- management for major-incident decisions;
- legal or compliance for regulated-data issues;
- communications for broad employee notifications.

---

## 14. Threat-Model Limitations

This threat model is based on an assumed SafeX environment because full
enterprise architecture and telemetry access are not available.

The model does not confirm:

- the email platform in use;
- specific SIEM technology;
- specific EDR technology;
- exact log retention;
- exact response authority;
- exact network architecture;
- exact cloud provider;
- availability of automated message removal.

These details must be updated when confirmed by Group 14 or SafeX supervisors.

---

## 15. Conclusion

Phishing represents a multi-stage threat rather than a single suspicious
message.

The highest-risk transitions occur when:

1. the user interacts with a link or attachment;
2. credentials or MFA approval are provided;
3. endpoint execution occurs;
4. trusted accounts or financial workflows are abused.

The SOC playbook must therefore correlate:

- email evidence;
- user interaction;
- passive infrastructure intelligence;
- identity activity;
- endpoint activity;
- business impact.

This threat model will be used to design the detailed response procedures,
decision trees, severity model, technical script, and demonstration scenario.

---

## Appendix A — High-Level Attack Path

```mermaid
flowchart LR
    A[Threat Actor] --> B[Phishing Message]
    B --> C[Email Gateway]
    C --> D[Employee Mailbox]
    D --> E{User Interaction}

    E -->|No Interaction| F[Preserve and Remove Message]
    E -->|Link or QR Opened| G[Web and Identity Investigation]
    E -->|Credentials Entered| H[Account Containment]
    E -->|Attachment Opened| I[Endpoint Investigation]
    E -->|Payment Request| J[BEC and Finance Escalation]

    G --> K{Compromise Confirmed}
    H --> K
    I --> K
    J --> K

    K -->|No| L[Monitor and Close]
    K -->|Yes| M[Contain and Eradicate]
    M --> N[Recover]
    N --> O[Lessons Learned]
