"""
Sends a test-run summary email (total / passed / failed / percentages).

This module is used identically whether pytest is run directly on a
local machine, or via the Jenkins pipeline defined in the project's
Jenkinsfile - Jenkins simply runs the same `pytest --send-email`
command a person would type locally, so this exact code executes in
both cases. No separate "Jenkins version" of this logic exists.

SMTP credentials are read from environment variables, never hardcoded:
    EMAIL_SENDER    - the Zoho Mail address to send FROM
    EMAIL_PASSWORD  - that account's SMTP password (or app-specific password)

Locally, set them in the shell before running pytest. In Jenkins, the
Jenkinsfile injects them from a stored credential (see Jenkinsfile and
the "Email Notifications" section of the project documentation).

The recipient is fixed, as requested, to fullstack_tester@zohomail.in.
"""

import os
import smtplib
from email.mime.text import MIMEText

from utils.logger import get_logger

logger = get_logger(__name__)

RECIPIENT = "fullstack_tester@zohomail.in"

# Zoho Mail SMTP - overridable via environment variables in case a
# different Zoho data centre or a different provider is ever needed.
SMTP_HOST = os.environ.get("SMTP_HOST", "smtp.zoho.in")
SMTP_PORT = int(os.environ.get("SMTP_PORT", "587"))


def build_summary(passed: int, failed: int, skipped: int = 0) -> dict:
    """Turn raw counts into the full summary dict the email body uses,
    including the passed/failed percentages."""
    total = passed + failed + skipped
    percent_passed = round((passed / total) * 100, 2) if total else 0.0
    percent_failed = round((failed / total) * 100, 2) if total else 0.0
    return {
        "total": total,
        "passed": passed,
        "failed": failed,
        "skipped": skipped,
        "percent_passed": percent_passed,
        "percent_failed": percent_failed,
    }


def format_email_body(stats: dict) -> str:
    """Plain-text email body listing every figure the test-run summary needs."""
    return (
        "Pytest Run Summary\n"
        "===================\n"
        f"Total tests    : {stats['total']}\n"
        f"Passed         : {stats['passed']}\n"
        f"Failed         : {stats['failed']}\n"
        f"Skipped        : {stats['skipped']}\n"
        f"Passed (%)     : {stats['percent_passed']}%\n"
        f"Failed (%)     : {stats['percent_failed']}%\n"
    )


def send_summary_email(stats: dict, recipient: str = RECIPIENT) -> bool:
    """Send the summary email. Returns True on success, False if skipped
    or if sending failed - callers should treat a False return as
    non-fatal, since a notification failure should never fail the test
    run itself."""
    sender = os.environ.get("EMAIL_SENDER")
    password = os.environ.get("EMAIL_PASSWORD")

    if not sender or not password:
        logger.warning(
            "EMAIL_SENDER / EMAIL_PASSWORD are not set - skipping the summary "
            "email. Set both environment variables to enable it."
        )
        return False

    subject = f"Pytest Run Summary - {stats['passed']}/{stats['total']} passed"
    body = format_email_body(stats)

    message = MIMEText(body, "plain")
    message["Subject"] = subject
    message["From"] = sender
    message["To"] = recipient

    try:
        with smtplib.SMTP(SMTP_HOST, SMTP_PORT, timeout=30) as server:
            server.starttls()
            server.login(sender, password)
            server.sendmail(sender, [recipient], message.as_string())
        logger.info(f"Summary email sent to {recipient}")
        return True
    except Exception as exc:
        logger.error(f"Failed to send summary email: {exc}")
        return False
