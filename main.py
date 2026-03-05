#!/usr/bin/env python3
import signal
import sys
import time
import schedule
from reminders.bitcoin import send_bitcoin_reminder


running = True


def signal_handler(signum, frame):
    global running
    print(f"\nSignal {signum} reçu, arrêt en cours...")
    running = False


def setup_schedules():
    """Configure tous les rappels planifiés."""
    # Rappel Bitcoin tous les jours à 14h00
    schedule.every().day.at("14:00").do(send_bitcoin_reminder)
    print("Rappel Bitcoin planifié: tous les jours à 14h00")


def main():
    signal.signal(signal.SIGTERM, signal_handler)
    signal.signal(signal.SIGINT, signal_handler)

    print("=== MesRappels - Service démarré ===")
    setup_schedules()

    while running:
        schedule.run_pending()
        time.sleep(60)

    print("=== MesRappels - Service arrêté ===")


if __name__ == "__main__":
    main()
