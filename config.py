import os
from dotenv import load_dotenv

load_dotenv()

GMAIL_ADDRESS = os.getenv("GMAIL_ADDRESS", "noel.rocher@gmail.com")
GMAIL_APP_PASSWORD = os.getenv("GMAIL_APP_PASSWORD")
RECIPIENT_EMAIL = os.getenv("RECIPIENT_EMAIL", "noel.rocher@gmail.com")

SUBJECT_PREFIX = "RAPPEL NOEL : "

SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
