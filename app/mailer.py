"""Email notification for new contact-form messages.

Uses the Resend HTTPS API if RESEND_API_KEY is set (works on hosts that block SMTP),
otherwise SMTP (Gmail by default).
"""

import json
import logging
import os
import smtplib
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
from email.message import EmailMessage
from email.utils import formataddr

from . import data

logger = logging.getLogger("uvicorn.error")


def send_contact_notification(name: str, email: str, message: str) -> None:
    """Never raises: the message is already saved to disk before this runs."""
    # Collapse whitespace: newlines are not allowed in email headers.
    sender = " ".join(name.split())
    to = os.getenv("CONTACT_TO") or data.PROFILE["email"]
    received = datetime.now(timezone(timedelta(hours=5, minutes=30))).strftime("%d %B %Y, %I:%M %p IST")
    subject = f"New portfolio enquiry from {sender}"
    body = (
        "Hello,\n\n"
        "A visitor to your portfolio website has sent you a message through the contact form.\n\n"
        "Visitor details\n"
        "---------------\n"
        f"Name:     {sender}\n"
        f"Email:    {email}\n"
        f"Received: {received}\n\n"
        "Message\n"
        "-------\n"
        f"{message}\n\n"
        f"To respond, simply reply to this email. Your reply will go directly to {sender}.\n\n"
        "Regards,\n"
        "Portfolio Notifications\n"
    )

    try:
        if os.getenv("RESEND_API_KEY"):
            _send_resend(to, email, sender, subject, body)
        elif os.getenv("SMTP_USER") and os.getenv("SMTP_PASSWORD"):
            _send_smtp(to, email, sender, subject, body)
        else:
            logger.warning("Email notification skipped: set RESEND_API_KEY or SMTP_USER / SMTP_PASSWORD")
    except urllib.error.HTTPError as err:
        logger.error("Resend rejected the email (%s): %s", err.code, err.read().decode(errors="replace"))
    except Exception:
        logger.exception("Email notification failed (message is still saved)")


def _send_resend(to: str, reply_to: str, sender: str, subject: str, body: str) -> None:
    # Without a verified domain, Resend only delivers to the address of the Resend account itself.
    payload = {
        "from": os.getenv("RESEND_FROM", "Portfolio <onboarding@resend.dev>"),
        "to": [to],
        "reply_to": reply_to,
        "subject": subject,
        "text": body,
    }
    request = urllib.request.Request(
        "https://api.resend.com/emails",
        data=json.dumps(payload).encode(),
        headers={
            "Authorization": f"Bearer {os.environ['RESEND_API_KEY']}",
            "Content-Type": "application/json",
            "User-Agent": "portfolio-api",
        },
        method="POST",
    )
    with urllib.request.urlopen(request, timeout=15):
        pass


def _send_smtp(to: str, reply_to: str, sender: str, subject: str, body: str) -> None:
    user = os.environ["SMTP_USER"]
    mail = EmailMessage()
    mail["Subject"] = subject
    # Gmail only sends as the logged-in account, so the visitor goes in the name and Reply-To.
    mail["From"] = formataddr((f"{sender} (via Portfolio)", user))
    mail["To"] = to
    mail["Reply-To"] = reply_to
    mail.set_content(body)

    host = os.getenv("SMTP_HOST", "smtp.gmail.com")
    port = int(os.getenv("SMTP_PORT", "587"))
    with smtplib.SMTP(host, port, timeout=15) as smtp:
        smtp.starttls()
        smtp.login(user, os.environ["SMTP_PASSWORD"])
        smtp.send_message(mail)
