# SafeX Phishing Triage Checklist

## Case Information

- **Case ID:**  
- **Analyst:**  
- **Date/Time UTC:**  
- **Reporter:**  
- **Affected User:**  
- **Affected Device:**  
- **Preliminary Severity:**  

---

## Alert Intake

- [ ] Incident ticket created
- [ ] Case ID assigned
- [ ] Alert source recorded
- [ ] Reporter identified
- [ ] Affected user identified
- [ ] User instructed not to interact further
- [ ] User interaction status recorded
- [ ] Immediate escalation conditions checked

---

## Evidence Preservation

- [ ] Original `.eml` preserved
- [ ] Original file SHA-256 calculated
- [ ] Evidence storage location recorded
- [ ] Working copy created
- [ ] Original evidence left unchanged
- [ ] Evidence log updated

---

## Email Analysis

- [ ] Subject reviewed
- [ ] Display name reviewed
- [ ] From address reviewed
- [ ] Reply-To reviewed
- [ ] Return-Path reviewed
- [ ] Message-ID reviewed
- [ ] Received chain reviewed
- [ ] SPF result recorded
- [ ] DKIM result recorded
- [ ] DMARC result recorded
- [ ] URLs extracted
- [ ] Domains extracted
- [ ] IP addresses extracted
- [ ] Attachments documented
- [ ] Attachment hashes calculated where applicable

---

## Passive OSINT

- [ ] WHOIS reviewed
- [ ] Domain creation date recorded
- [ ] Registrar recorded
- [ ] Nameservers recorded
- [ ] DNSSEC status recorded
- [ ] `crt.sh` reviewed
- [ ] Related subdomains recorded
- [ ] Certificate history recorded
- [ ] Shodan reviewed where applicable
- [ ] OSINT limitations documented
- [ ] No active scanning performed

---

## User Interaction

- [ ] Email opened status confirmed
- [ ] Link-click status confirmed
- [ ] QR scan status confirmed
- [ ] Attachment download status confirmed
- [ ] Attachment-open status confirmed
- [ ] Credential-entry status confirmed
- [ ] MFA approval status confirmed
- [ ] Payment or sensitive-data submission confirmed
- [ ] Interaction timeline documented

---

## Scope and Severity

- [ ] All recipients identified where possible
- [ ] Interacting users identified
- [ ] Affected mailboxes identified
- [ ] Affected endpoints identified
- [ ] Privileged or executive users checked
- [ ] Business impact assessed
- [ ] Risk score calculated
- [ ] Analyst judgment applied
- [ ] Final severity assigned

---

## Containment and Recovery

- [ ] Malicious emails removed
- [ ] Confirmed IOCs blocked where approved
- [ ] Password reset requested where required
- [ ] Sessions revoked where required
- [ ] MFA reviewed where required
- [ ] Inbox and forwarding rules reviewed
- [ ] OAuth grants reviewed
- [ ] Endpoint escalated to EDR where required
- [ ] Financial escalation completed where required
- [ ] Recovery validated

---

## Closure

- [ ] Final classification recorded
- [ ] Final severity recorded
- [ ] Evidence complete
- [ ] Reporter or affected user notified
- [ ] Follow-up actions assigned
- [ ] Lessons learned recorded
- [ ] Case closure approved
