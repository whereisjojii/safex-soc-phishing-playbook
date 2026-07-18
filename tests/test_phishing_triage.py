from pathlib import Path

import pytest

from src.phishing_triage import analyse_email, severity_from_score


SAMPLE = Path("samples/suspicious-email.eml")


def test_sample_email_exists() -> None:
    assert SAMPLE.exists()


def test_extracts_core_headers() -> None:
    result = analyse_email(SAMPLE)

    assert result.subject == "URGENT: Payroll account verification required"
    assert result.from_addresses == ["hr@safex-payroll.example"]
    assert result.reply_to_addresses == [
        "payroll-support@account-verification.invalid"
    ]


def test_extracts_authentication_results() -> None:
    result = analyse_email(SAMPLE)

    assert result.spf == "fail"
    assert result.dkim == "none"
    assert result.dmarc == "fail"


def test_extracts_url_and_ip() -> None:
    result = analyse_email(SAMPLE)

    assert (
        "https://safex-payroll-login.example.invalid/"
        "office365/verify-account"
    ) in result.urls

    assert "198.51.100.45" in result.ip_addresses


def test_domain_extraction_is_clean() -> None:
    result = analyse_email(SAMPLE)

    assert "header.from" not in result.domains
    assert "smtp.mailfrom" not in result.domains
    assert "account-verification.invalid" in result.domains
    assert "safex-payroll.example" in result.domains


def test_extracts_attachment_and_hash() -> None:
    result = analyse_email(SAMPLE)

    assert len(result.attachments) == 1

    attachment = result.attachments[0]

    assert attachment.filename == "Payroll-Instructions.txt"
    assert attachment.content_type == "text/plain"
    assert len(attachment.sha256) == 64
    assert attachment.high_risk is False


def test_assigns_critical_risk() -> None:
    result = analyse_email(SAMPLE)

    assert result.risk_score >= 80
    assert result.severity == "Critical"


@pytest.mark.parametrize(
    ("score", "expected"),
    [
        (0, "Informational"),
        (19, "Informational"),
        (20, "Low"),
        (39, "Low"),
        (40, "Medium"),
        (59, "Medium"),
        (60, "High"),
        (79, "High"),
        (80, "Critical"),
        (100, "Critical"),
    ],
)
def test_severity_thresholds(score: int, expected: str) -> None:
    assert severity_from_score(score) == expected


def test_missing_file_raises_error() -> None:
    with pytest.raises(FileNotFoundError):
        analyse_email(Path("samples/does-not-exist.eml"))
