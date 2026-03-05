import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import config


def send_email(subject: str, body: str = "") -> bool:
    """Envoie un email avec le préfixe RAPPEL NOEL."""
    if not config.GMAIL_APP_PASSWORD:
        print("Erreur: GMAIL_APP_PASSWORD non configuré")
        return False

    full_subject = f"{config.SUBJECT_PREFIX}{subject}"

    msg = MIMEMultipart()
    msg["From"] = config.GMAIL_ADDRESS
    msg["To"] = config.RECIPIENT_EMAIL
    msg["Subject"] = full_subject

    msg.attach(MIMEText(body, "plain"))

    try:
        with smtplib.SMTP(config.SMTP_SERVER, config.SMTP_PORT) as server:
            server.starttls()
            server.login(config.GMAIL_ADDRESS, config.GMAIL_APP_PASSWORD)
            server.send_message(msg)
        print(f"Email envoyé: {full_subject}")
        return True
    except Exception as e:
        print(f"Erreur envoi email: {e}")
        return False
