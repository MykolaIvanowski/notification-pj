import smtplib
from email.mime.text import MIMEText
from config import SMTP_HOST, SMTP_PORT, SMTP_USER, SMTP_PASSWORD


def send_email(to: str, subject: str, body: str):
    message = MIMEText(body)
    message["subject"] = subject
    message["from"] = SMTP_USER
    message["to"] = to

    with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
        server.starttls()
        server.login(SMTP_USER, SMTP_PASSWORD)
        server,send_email(SMTP_USER, [to], message.as_string())

    print(f"[NOTIFICATION] email send to {to}")

    