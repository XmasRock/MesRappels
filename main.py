#!/usr/bin/env python3
import signal
import sys
import time
import schedule
from reminders.bitcoin import send_bitcoin_reminder
from services.email_service import send_email


running = True

RAPPELS = [
    {"nom": "Bitcoin", "horaire": "tous les jours à 14h00"},
]


def signal_handler(signum, frame):
    global running
    print(f"\nSignal {signum} reçu, arrêt en cours...")
    running = False


def setup_schedules():
    """Configure tous les rappels planifiés."""
    # Rappel Bitcoin tous les jours à 14h00
    schedule.every().day.at("14:00").do(send_bitcoin_reminder)
    print("Rappel Bitcoin planifié: tous les jours à 14h00")


def send_startup_email():
    """Envoie un email récapitulatif des rappels au démarrage."""
    lignes = ["Le service MesRappels a démarré.", "", "Rappels configurés :"]
    for rappel in RAPPELS:
        lignes.append(f"  - {rappel['nom']} : {rappel['horaire']}")

    body = "\n".join(lignes)
    send_email("Service démarré", body)


def main():
    signal.signal(signal.SIGTERM, signal_handler)
    signal.signal(signal.SIGINT, signal_handler)

    print("=== MesRappels - Service démarré ===")
    setup_schedules()
    send_startup_email()

    while running:
        schedule.run_pending()
        time.sleep(60)

    print("=== MesRappels - Service arrêté ===")


if __name__ == "__main__":
    main()
