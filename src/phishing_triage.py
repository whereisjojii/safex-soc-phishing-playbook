#!/usr/bin/env python3

"""
SafeX Phishing Triage Tool

Safely parses an RFC 822 / .eml email file and extracts:
- Core headers
- Authentication results
- URLs
- Domains
- IP addresses
- Attachments and SHA-256 hashes
- Transparent phishing risk score

The tool does not:
- Open URLs
- Execute attachments
- Contact external systems
- Perform active scanning
"""

from __future__ import annotations

import argparse
import hashlib
import ipaddress
import json
import re
import sys

from dataclasses import asdict, dataclass, field
from email import policy
from email.message import EmailMessage
from email.parser import BytesParser
from email.utils import getaddresses
from pathlib import Path
from typing import Any
from urllib.parse import urlparse


URL_PATTERN = re.compile(
    r"""(?ix)
    \b(
        https?://
        [^\s<>"'\]\[()]+
    )
    """
)

IP_PATTERN = re.compile(
    r"\b(?:\d{1,3}\.){3}\d{1,3}\b"
)

DOMAIN_PATTERN = re.compile(
    r"\b(?:[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?\.)+"
    r"[a-zA-Z]{2,63}\b"
)

URGENT_TERMS = {
    "urgent",
    "immediately",
    "action required",
    "account suspended",
    "verify your account",
    "password expires",
    "payroll",
    "invoice",
    "payment",
    "confidential",
    "login now",
    "security alert",
}

CREDENTIAL_TERMS = {
    "sign in",
    "login",
    "log in",
    "verify account",
    "confirm password",
    "enter your password",
    "validate your account",
    "microsoft 365",
    "office 365",
}

HIGH_RISK_EXTENSIONS = {
    ".exe",
    ".dll",
    ".scr",
    ".js",
    ".jse",
    ".vbs",
    ".vbe",
    ".ps1",
    ".bat",
    ".cmd",
    ".com",
    ".lnk",
    ".hta",
    ".iso",
    ".img",
    ".docm",
    ".xlsm",
    ".pptm",
    ".html",
    ".htm",
}


@dataclass
class AttachmentResult:
    filename: str
    content_type: str
    size_bytes: int
    sha256: str
    extension: str
    high_risk: bool


@dataclass
class AnalysisResult:
    file: str
    file_sha256: str
    subject: str
    from_header: str
    from_addresses: list[str]
    reply_to: str
    reply_to_addresses: list[str]
    return_path: str
    message_id: str
    date: str
    recipients: list[str]
    authentication_results: list[str]
    spf: str
    dkim: str
    dmarc: str
    urls: list[str]
    domains: list[str]
    ip_addresses: list[str]
    attachments: list[AttachmentResult]
    indicators: list[str] = field(default_factory=list)
    risk_score: int = 0
    severity: str = "Informational"
    recommendation: str = ""


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def read_email(path: Path) -> tuple[EmailMessage, bytes]:
    if not path.exists():
        raise FileNotFoundError(f"Email file does not exist: {path}")

    if not path.is_file():
        raise ValueError(f"Input path is not a regular file: {path}")

    raw_data = path.read_bytes()

    if not raw_data:
        raise ValueError("Email file is empty")

    message = BytesParser(policy=policy.default).parsebytes(raw_data)

    if not isinstance(message, EmailMessage):
        raise ValueError("Unable to parse input as an email message")

    return message, raw_data


def header_value(message: EmailMessage, name: str) -> str:
    value = message.get(name)
    return str(value).strip() if value is not None else ""


def extract_addresses(values: list[str]) -> list[str]:
    addresses = []

    for _, address in getaddresses(values):
        normalized = address.strip().lower()

        if normalized and normalized not in addresses:
            addresses.append(normalized)

    return addresses


def extract_text_parts(message: EmailMessage) -> list[str]:
    content = []

    if message.is_multipart():
        for part in message.walk():
            if part.get_content_disposition() == "attachment":
                continue

            if part.get_content_type() not in {"text/plain", "text/html"}:
                continue

            try:
                payload = part.get_content()
            except Exception:
                continue

            if isinstance(payload, str):
                content.append(payload)
    else:
        try:
            payload = message.get_content()
        except Exception:
            payload = ""

        if isinstance(payload, str):
            content.append(payload)

    return content


def clean_url(url: str) -> str:
    return url.rstrip(".,;:!?)}]>\"'")


def extract_urls(texts: list[str]) -> list[str]:
    urls = set()

    for text in texts:
        for match in URL_PATTERN.findall(text):
            cleaned = clean_url(match)

            if cleaned:
                urls.add(cleaned)

    return sorted(urls)


def valid_ip(candidate: str) -> bool:
    try:
        ipaddress.ip_address(candidate)
        return True
    except ValueError:
        return False


def extract_ips(texts: list[str]) -> list[str]:
    ips = set()

    for text in texts:
        for candidate in IP_PATTERN.findall(text):
            if valid_ip(candidate):
                ips.add(candidate)

    return sorted(ips)


def extract_domains(
    texts: list[str],
    urls: list[str],
    addresses: list[str],
) -> list[str]:
    domains = set()

    for url in urls:
        parsed = urlparse(url)
        hostname = parsed.hostname

        if hostname:
            try:
                ipaddress.ip_address(hostname)
            except ValueError:
                domains.add(hostname.lower().rstrip("."))

    for address in addresses:
        if "@" in address:
            domains.add(address.rsplit("@", 1)[1].lower().rstrip("."))

    for text in texts:
        for candidate in DOMAIN_PATTERN.findall(text):
            candidate = candidate.lower().rstrip(".")

            try:
                ipaddress.ip_address(candidate)
            except ValueError:
                domains.add(candidate)

    return sorted(domains)


def extract_authentication(message: EmailMessage) -> tuple[list[str], str, str, str]:
    auth_headers = [str(value) for value in message.get_all("Authentication-Results", [])]
    combined = " ".join(auth_headers).lower()

    spf = find_auth_result(combined, "spf")
    dkim = find_auth_result(combined, "dkim")
    dmarc = find_auth_result(combined, "dmarc")

    if spf == "not-found":
        received_spf = header_value(message, "Received-SPF").lower()
        spf = find_first_status(received_spf)

    return auth_headers, spf, dkim, dmarc


def find_auth_result(text: str, mechanism: str) -> str:
    pattern = re.compile(
        rf"\b{re.escape(mechanism)}\s*=\s*"
        r"(pass|fail|softfail|neutral|none|temperror|permerror)",
        re.IGNORECASE,
    )

    match = pattern.search(text)
    return match.group(1).lower() if match else "not-found"


def find_first_status(text: str) -> str:
    pattern = re.compile(
        r"\b(pass|fail|softfail|neutral|none|temperror|permerror)\b",
        re.IGNORECASE,
    )

    match = pattern.search(text)
    return match.group(1).lower() if match else "not-found"


def extract_attachments(message: EmailMessage) -> list[AttachmentResult]:
    attachments = []

    for part in message.iter_attachments():
        filename = part.get_filename() or "unnamed-attachment"
        payload = part.get_payload(decode=True) or b""
        extension = Path(filename).suffix.lower()

        attachments.append(
            AttachmentResult(
                filename=filename,
                content_type=part.get_content_type(),
                size_bytes=len(payload),
                sha256=sha256_bytes(payload),
                extension=extension,
                high_risk=extension in HIGH_RISK_EXTENSIONS,
            )
        )

    return attachments


def domain_from_address(address: str) -> str:
    if "@" not in address:
        return ""

    return address.rsplit("@", 1)[1].lower().strip()


def calculate_risk(
    result: AnalysisResult,
    combined_body: str,
) -> tuple[int, list[str]]:
    score = 0
    indicators = []

    from_domain = (
        domain_from_address(result.from_addresses[0])
        if result.from_addresses
        else ""
    )

    reply_domain = (
        domain_from_address(result.reply_to_addresses[0])
        if result.reply_to_addresses
        else ""
    )

    if from_domain and reply_domain and from_domain != reply_domain:
        score += 15
        indicators.append(
            f"From and Reply-To domains differ: {from_domain} vs {reply_domain}"
        )

    if result.spf == "fail":
        score += 10
        indicators.append("SPF failed")
    elif result.spf == "softfail":
        score += 5
        indicators.append("SPF softfail")
    elif result.spf in {"none", "not-found"}:
        score += 3
        indicators.append("SPF result unavailable")

    if result.dkim == "fail":
        score += 10
        indicators.append("DKIM failed")
    elif result.dkim in {"none", "not-found"}:
        score += 5
        indicators.append("DKIM signature unavailable")

    if result.dmarc == "fail":
        score += 15
        indicators.append("DMARC failed")
    elif result.dmarc in {"none", "not-found"}:
        score += 5
        indicators.append("DMARC result unavailable")

    if result.urls:
        score += 10
        indicators.append(f"Message contains {len(result.urls)} URL(s)")

    url_domains = {
        urlparse(url).hostname.lower()
        for url in result.urls
        if urlparse(url).hostname
    }

    if from_domain and any(
        domain != from_domain and not domain.endswith("." + from_domain)
        for domain in url_domains
    ):
        score += 10
        indicators.append("URL domain differs from sender domain")

    high_risk_attachments = [
        attachment
        for attachment in result.attachments
        if attachment.high_risk
    ]

    if high_risk_attachments:
        score += 25
        indicators.append(
            "High-risk attachment type detected: "
            + ", ".join(item.filename for item in high_risk_attachments)
        )
    elif result.attachments:
        score += 5
        indicators.append(f"Message contains {len(result.attachments)} attachment(s)")

    lower_text = combined_body.lower()

    urgent_hits = sorted(term for term in URGENT_TERMS if term in lower_text)

    if urgent_hits:
        score += 10
        indicators.append(
            "Urgency or financial language detected: "
            + ", ".join(urgent_hits[:4])
        )

    credential_hits = sorted(
        term for term in CREDENTIAL_TERMS if term in lower_text
    )

    if credential_hits:
        score += 20
        indicators.append(
            "Credential-related language detected: "
            + ", ".join(credential_hits[:4])
        )

    return score, indicators


def severity_from_score(score: int) -> str:
    if score >= 80:
        return "Critical"
    if score >= 60:
        return "High"
    if score >= 40:
        return "Medium"
    if score >= 20:
        return "Low"

    return "Informational"


def recommendation_from_severity(severity: str) -> str:
    recommendations = {
        "Informational": "Document findings and close if business context is verified.",
        "Low": "Review manually and monitor for related messages.",
        "Medium": "Escalate for analyst validation and search for matching emails.",
        "High": "Escalate to Tier 2 and begin containment and user-interaction review.",
        "Critical": "Initiate urgent incident response, identity review, and endpoint escalation.",
    }

    return recommendations[severity]


def analyse_email(path: Path) -> AnalysisResult:
    message, raw_data = read_email(path)

    from_header = header_value(message, "From")
    reply_to = header_value(message, "Reply-To")
    return_path = header_value(message, "Return-Path")

    from_addresses = extract_addresses([from_header])
    reply_to_addresses = extract_addresses([reply_to])

    recipient_headers = (
        [str(value) for value in message.get_all("To", [])]
        + [str(value) for value in message.get_all("Cc", [])]
    )
    recipients = extract_addresses(recipient_headers)

    text_parts = extract_text_parts(message)

    header_text = "\n".join(
        f"{name}: {value}" for name, value in message.items()
    )

    analysis_texts = text_parts + [header_text]

    urls = extract_urls(text_parts)

    all_addresses = from_addresses + reply_to_addresses + recipients
    domains = extract_domains(analysis_texts, urls, all_addresses)
    ips = extract_ips(analysis_texts)

    auth_headers, spf, dkim, dmarc = extract_authentication(message)
    attachments = extract_attachments(message)

    result = AnalysisResult(
        file=str(path),
        file_sha256=sha256_bytes(raw_data),
        subject=header_value(message, "Subject"),
        from_header=from_header,
        from_addresses=from_addresses,
        reply_to=reply_to,
        reply_to_addresses=reply_to_addresses,
        return_path=return_path,
        message_id=header_value(message, "Message-ID"),
        date=header_value(message, "Date"),
        recipients=recipients,
        authentication_results=auth_headers,
        spf=spf,
        dkim=dkim,
        dmarc=dmarc,
        urls=urls,
        domains=domains,
        ip_addresses=ips,
        attachments=attachments,
    )

    combined_body = "\n".join(text_parts)
    score, indicators = calculate_risk(result, combined_body)

    result.risk_score = score
    result.indicators = indicators
    result.severity = severity_from_score(score)
    result.recommendation = recommendation_from_severity(result.severity)

    return result


def print_terminal_report(result: AnalysisResult) -> None:
    separator = "=" * 72

    print(separator)
    print("SafeX Phishing Triage Report")
    print(separator)
    print(f"File:             {result.file}")
    print(f"File SHA-256:     {result.file_sha256}")
    print(f"Subject:          {result.subject or '[missing]'}")
    print(f"From:             {result.from_header or '[missing]'}")
    print(f"Reply-To:         {result.reply_to or '[missing]'}")
    print(f"Return-Path:      {result.return_path or '[missing]'}")
    print(f"Message-ID:       {result.message_id or '[missing]'}")
    print(f"Date:             {result.date or '[missing]'}")
    print(f"Recipients:       {', '.join(result.recipients) or '[none]'}")

    print()
    print("Authentication")
    print("-" * 72)
    print(f"SPF:              {result.spf}")
    print(f"DKIM:             {result.dkim}")
    print(f"DMARC:            {result.dmarc}")

    print()
    print(f"URLs ({len(result.urls)})")
    print("-" * 72)

    for url in result.urls:
        print(f"- {url}")

    if not result.urls:
        print("- None")

    print()
    print(f"Domains ({len(result.domains)})")
    print("-" * 72)

    for domain in result.domains:
        print(f"- {domain}")

    if not result.domains:
        print("- None")

    print()
    print(f"IP Addresses ({len(result.ip_addresses)})")
    print("-" * 72)

    for address in result.ip_addresses:
        print(f"- {address}")

    if not result.ip_addresses:
        print("- None")

    print()
    print(f"Attachments ({len(result.attachments)})")
    print("-" * 72)

    for attachment in result.attachments:
        print(
            f"- {attachment.filename} | {attachment.content_type} | "
            f"{attachment.size_bytes} bytes | SHA-256: {attachment.sha256} | "
            f"High risk: {attachment.high_risk}"
        )

    if not result.attachments:
        print("- None")

    print()
    print("Risk Indicators")
    print("-" * 72)

    for indicator in result.indicators:
        print(f"- {indicator}")

    if not result.indicators:
        print("- No automated indicators detected")

    print()
    print(separator)
    print(f"Risk Score:        {result.risk_score}")
    print(f"Severity:          {result.severity}")
    print(f"Recommendation:    {result.recommendation}")
    print(separator)


def write_json_report(result: AnalysisResult, output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("w", encoding="utf-8") as handle:
        json.dump(asdict(result), handle, indent=2, ensure_ascii=False)


def parse_arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Safely analyse a phishing email stored as an .eml file."
    )

    parser.add_argument(
        "email_file",
        type=Path,
        help="Path to the .eml file",
    )

    parser.add_argument(
        "--json",
        dest="json_output",
        type=Path,
        help="Optional output path for a JSON report",
    )

    return parser.parse_args()


def main() -> int:
    args = parse_arguments()

    try:
        result = analyse_email(args.email_file)
        print_terminal_report(result)

        if args.json_output:
            write_json_report(result, args.json_output)
            print(f"\nJSON report written to: {args.json_output}")

        return 0

    except (FileNotFoundError, PermissionError, ValueError, OSError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    except Exception as error:
        print(
            f"Unexpected parsing error: {error.__class__.__name__}: {error}",
            file=sys.stderr,
        )
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
