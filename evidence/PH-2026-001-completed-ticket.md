# SafeX Phishing Incident Ticket

## 1. Case Details

| Field | Value |
|---|---|
| Case ID | PH-2026-001 |
| Date/Time Opened UTC | 2026-07-19 10:35 UTC |
| Analyst | Hammad |
| Alert Source | User-reported suspicious email |
| Reporter | employee@safexsolutions.example |
| Affected User | employee@safexsolutions.example |
| Affected Mailbox | employee@safexsolutions.example |
| Affected Device | SAFEX-WS-014 |
| Preliminary Severity | High |
| Final Severity | Critical |
| Status | Contained / Demo Closed |

---

## 2. Email Details

| Field | Value |
|---|---|
| Subject | URGENT: Payroll account verification required |
| From | SafeX Human Resources `<hr@safex-payroll.example>` |
| Reply-To | payroll-support@account-verification.invalid |
| Return-Path | bounce@secure-payroll.invalid |
| Message-ID | `<20260719102900.48291@secure-payroll.invalid>` |
| Date Header | Sun, 19 Jul 2026 10:29:00 +0000 |
| Recipients | employee@safexsolutions.example |
| CC | None |
| Attachment Names | Payroll-Instructions.txt |

---

## 3. Authentication Results

| Control | Result | Relevant Domain | Notes |
|---|---|---|---|
| SPF | Fail | secure-payroll.invalid | Sending IP not authorized |
| DKIM | None | N/A | No DKIM signature found |
| DMARC | Fail | safex-payroll.example | No aligned SPF or DKIM pass |

---

## 4. Indicators of Compromise

### URLs

- `https://safex-payroll-login.example.invalid/office365/verify-account`

### Domains

- `account-verification.invalid`
- `safex-payroll-login.example.invalid`
- `safex-payroll.example`
- `safexsolutions.example`

### IP Addresses

- `198.51.100.45`

### Attachments and Hashes

| Filename | MIME Type | Size | SHA-256 | High Risk |
|---|---|---:|---|---|
| Payroll-Instructions.txt | text/plain | 102 bytes | c3fed64417b7b5089c93dbdee65c9fb3f906467c58dd05d321fa7b37b8ba5236 | No |

---

## 5. Passive OSINT Findings

| Indicator | Source | Observation | Analytical Value | Limitation |
|---|---|---|---|---|
| safex-payroll.example | WHOIS | Reserved example domain used for training | Confirms demo is non-production | Not representative of a real registration |
| safex-payroll.example | crt.sh | No meaningful production certificate history expected | Demonstrates CT review process | Reserved domain produces limited evidence |
| 198.51.100.45 | Shodan | Documentation-range IP used for simulation | Confirms no real target was investigated | No live infrastructure context |

---

## 6. User Interaction

| Question | Response |
|---|---|
| Email opened? | Yes |
| Link clicked? | Yes |
| QR code scanned? | No |
| Attachment downloaded? | No |
| Attachment opened? | No |
| Credentials entered? | No |
| MFA approved? | No |
| Payment or sensitive information submitted? | No |
| Approximate interaction time | 2026-07-19 10:33 UTC |

---

## 7. Scope

- **Number of recipients:** 1
- **Number of interacting users:** 1
- **Affected mailboxes:** employee@safexsolutions.example
- **Affected endpoints:** SAFEX-WS-014
- **Privileged accounts involved:** No
- **Executives involved:** No
- **Business units affected:** Human Resources / Payroll simulation only

---

## 8. Risk Assessment

- **Automated risk score:** 100
- **Automated severity:** Critical
- **Analyst-adjusted severity:** High
- **Reason for adjustment:** The user clicked the simulated link but did not submit credentials, approve MFA, or execute an attachment. The automated score reflects message indicators, while analyst severity reflects confirmed impact.

### Key Risk Indicators

- From and Reply-To domain mismatch
- SPF and DMARC failures
- Credential-harvesting language
- Suspicious payroll-themed URL
- Urgent social-engineering language

---

## 9. Actions Taken

| Time UTC | Action | Owner | Result |
|---|---|---|---|
| 10:35 | Incident ticket created | Tier 1 SOC Analyst | Case opened |
| 10:37 | Original email preserved and hashed | Tier 1 SOC Analyst | Evidence stored |
| 10:40 | Email parsed with triage script | Tier 1 SOC Analyst | IOCs extracted |
| 10:45 | User interviewed | Tier 1 SOC Analyst | Link click confirmed; no credential entry |
| 10:50 | URL and sender block recommended | Tier 2 SOC Analyst | Approved in simulation |
| 10:55 | Endpoint and identity review requested | Tier 2 SOC Analyst | No compromise found |
| 11:10 | Recovery validation completed | Tier 2 SOC Analyst | Case ready for closure |

---

## 10. Escalations

| Team | Reason | Requested Action | Status |
|---|---|---|---|
| Email Administration | Malicious message delivery | Remove matching messages and block indicators | Completed in simulation |
| Identity Administration | Link clicked | Review sign-ins and sessions | No compromise found |
| EDR / Endpoint Team | Link clicked | Review downloads and endpoint telemetry | No malicious activity found |
| Finance | Payroll-themed lure | Confirm no payment activity | Not required |
| Management | Critical automated score | Awareness only | Not required |

---

## 11. Recovery Validation

- [x] Malicious emails removed
- [ ] Password reset completed — not required
- [ ] Sessions revoked — not required
- [ ] MFA reviewed — not required
- [x] Inbox and forwarding rules reviewed
- [x] OAuth grants reviewed
- [x] Endpoint cleared
- [x] Monitoring shows no ongoing activity

---

## 12. Closure

- **Final Classification:** Confirmed simulated credential-phishing email
- **Closure Date/Time UTC:** 2026-07-19 11:15 UTC
- **Closure Approved By:** Tier 2 SOC Analyst — simulated
- **Reporter Notified:** Yes
- **Lessons Learned:** Email-authentication failures, domain mismatch, and credential language provided strong indicators. User interaction must be validated before final severity is assigned.
- **Follow-Up Actions:** Improve payroll-themed phishing awareness and maintain link-click investigation procedures.
