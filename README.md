# MesRappels

Service de rappels automatiques par email.

## Description

MesRappels est un service Python qui envoie des rappels par email selon un planning configuré. Il fonctionne en arrière-plan et peut être déployé comme service systemd.

### Rappels disponibles

- **Bitcoin** : Envoie quotidiennement le prix actuel du Bitcoin en EUR (via l'API CoinGecko)

## Installation

### Prérequis

- Python 3.10+
- Un compte Gmail avec un [mot de passe d'application](https://support.google.com/accounts/answer/185833)

### Configuration

1. Cloner le dépôt :
   ```bash
   git clone <url-du-repo>
   cd MesRappels
   ```

2. Installer les dépendances :
   ```bash
   pip install -r requirements.txt
   ```

3. Configurer les variables d'environnement :
   ```bash
   cp .env.example .env
   ```

4. Éditer `.env` avec vos identifiants :
   ```
   GMAIL_ADDRESS=votre.email@gmail.com
   GMAIL_APP_PASSWORD=xxxx xxxx xxxx xxxx
   RECIPIENT_EMAIL=destinataire@email.com
   ```

## Utilisation

### Lancement manuel

```bash
python main.py
```

### Installation comme service systemd

1. Copier le fichier de service :
   ```bash
   sudo cp mesrappels.service /etc/systemd/system/
   ```

2. Adapter le fichier si nécessaire (utilisateur, chemins)

3. Activer et démarrer le service :
   ```bash
   sudo systemctl daemon-reload
   sudo systemctl enable mesrappels
   sudo systemctl start mesrappels
   ```

4. Vérifier le statut :
   ```bash
   sudo systemctl status mesrappels
   ```

5. Consulter les logs :
   ```bash
   journalctl -u mesrappels -f
   ```

## Structure du projet

```
MesRappels/
├── main.py              # Point d'entrée et planificateur
├── config.py            # Configuration (variables d'environnement)
├── requirements.txt     # Dépendances Python
├── mesrappels.service   # Fichier de service systemd
├── services/
│   └── email_service.py # Service d'envoi d'emails
└── reminders/
    └── bitcoin.py       # Rappel prix Bitcoin
```

## Ajouter un nouveau rappel

1. Créer un fichier dans `reminders/` (ex: `reminders/mon_rappel.py`)
2. Implémenter une fonction qui utilise `send_email()` de `services/email_service`
3. Importer et planifier le rappel dans `main.py` avec la bibliothèque `schedule`

Exemple :
```python
# reminders/mon_rappel.py
from services.email_service import send_email

def send_mon_rappel():
    send_email("Mon sujet", "Mon message")
```

```python
# main.py
from reminders.mon_rappel import send_mon_rappel

schedule.every().monday.at("09:00").do(send_mon_rappel)
```

## Licence

Usage personnel.
