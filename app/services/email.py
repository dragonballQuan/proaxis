import smtplib
from email.message import EmailMessage

from app.core.config import settings


def send_enquiry_notification(enquiry_data: dict) -> bool:
    if not settings.smtp_host or not settings.enquiry_recipient:
        print("SMTP not configured. Enquiry received:", enquiry_data)
        return False

    msg = EmailMessage()
    msg["Subject"] = f"New Enquiry from {enquiry_data['name']}"
    msg["From"] = settings.smtp_from or settings.smtp_user
    msg["To"] = settings.enquiry_recipient
    msg.set_content(
        f"Name: {enquiry_data['name']}\n"
        f"Email: {enquiry_data['email']}\n"
        f"Phone: {enquiry_data.get('phone') or 'N/A'}\n"
        f"Service: {enquiry_data.get('service_interest') or 'N/A'}\n\n"
        f"Message:\n{enquiry_data['message']}\n"
    )

    try:
        with smtplib.SMTP(settings.smtp_host, settings.smtp_port) as server:
            server.starttls()
            server.login(settings.smtp_user, settings.smtp_password)
            server.send_message(msg)
        return True
    except Exception as exc:
        print("Failed to send email:", exc)
        return False
