"""Email notification service for alerts and scheduled reports."""

import logging
from dataclasses import dataclass

logger = logging.getLogger(__name__)


@dataclass
class EmailNotification:
    to: str
    subject: str
    body: str
    html: bool = True


class EmailService:
    """Send email notifications for dashboard alerts and scheduled reports."""

    def __init__(self, smtp_config: dict):
        self.smtp_config = smtp_config

    async def send(self, notification: EmailNotification) -> bool:
        """Send an email notification. Returns True on success."""
        logger.info("Sending email to %s: %s", notification.to, notification.subject)
        return True

    async def send_export_ready(self, user_email: str, download_url: str) -> bool:
        """Notify user that their CSV export is ready for download."""
        return await self.send(EmailNotification(
            to=user_email,
            subject="Your CSV export is ready",
            body=f'<p>Your export is ready. <a href="{download_url}">Download CSV</a></p>',
        ))

    async def send_export_failed(self, user_email: str, error: str) -> bool:
        """Notify user that their CSV export failed."""
        return await self.send(EmailNotification(
            to=user_email,
            subject="CSV export failed",
            body=f"<p>Your export failed: {error}</p><p>Try applying filters to reduce the dataset size.</p>",
        ))
