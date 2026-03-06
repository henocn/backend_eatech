# Backend EATECH

API REST Django du projet EATECH : gestion des studios photo, décors, sessions, paniers et paiements.

## Rôle dans le projet

Ce dépôt est le **backend** de l’écosystème EATECH. Il expose une API consommée par :
- **frontend_eatech** (site vitrine / réservation clients)
- **backoffice_eatech** (interface d’administration)

Chaque dépôt (backend, frontend, backoffice) a son propre dépôt Git et peut être déployé séparément.

## Stack

- **Python 3** — Django 6.0
- **Django REST Framework** — API REST
- **Simple JWT** — authentification par tokens (access + refresh)
- **django-cors-headers** — CORS pour les appels depuis les front
- **Base de données** : SQLite (dev) ou MySQL (prod, selon `ENVIRONMENT`)

## Structure du projet

```
backend_eatech/
├── backend_eatech/       # Projet Django
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py / asgi.py
├── main/                 # App principale (studios, décors, sessions, paniers, paiements)
│   ├── models.py        # Studio, PhotographySet, PhotographySession, Cart, Payment, Media…
│   ├── views.py
│   ├── serializers.py
│   └── urls.py
├── users/                # App utilisateurs (User, Client, InternalUser, auth)
│   ├── models.py
│   ├── views.py
│   └── urls.py
├── manage.py
├── requirements.txt
├── .env.example
└── README.md
```

## Modèles principaux

| Modèle | Rôle |
|--------|------|
| **users.User** | Utilisateur (auth Django étendu) |
| **users.Client** | Profil client (lié à User) |
| **users.InternalUser** | Utilisateur interne (admin, manager, support) |
| **main.Studio** | Studio photographique |
| **main.PhotographySet** | Décor / set photo (prix/h, médias, studio) |
| **main.PhotographySession** | Session réservée (client, décor, créneau, statut) |
| **main.Cart** | Panier client (sessions) |
| **main.Payment** | Paiement (panier, montant, moyen, statut) |
| **main.Media** | Fichiers (images/vidéos) |

## API exposée

- **Préfixe global** : `/api/`
- **Auth** : `/api/auth/` (token, refresh, register client/internal, forgot/reset/change password)
- **Ressources** : `/api/studios/`, `/api/decos/`, `/api/medias/`, `/api/sessions/`, `/api/carts/`, `/api/payments/`
- **Stats** : `/api/stats/`

L’authentification se fait par **Bearer JWT** (header `Authorization`).

## Installation et lancement

### Prérequis

- Python 3.10+
- (Optionnel) MySQL si vous n’utilisez pas SQLite en dev

### Étapes

1. Cloner le dépôt et se placer dans le dossier :
   ```bash
   cd backend_eatech
   ```

2. Créer et activer un environnement virtuel :
   ```bash
   python -m venv env
   .\env\Scripts\activate   # Windows
   # source env/bin/activate  # Linux/macOS
   ```

3. Installer les dépendances :
   ```bash
   pip install -r requirements.txt
   ```

4. Copier la configuration d’exemple et éditer `.env` :
   ```bash
   copy .env.example .env
   ```
   En dev, définir par exemple :
   - `ENVIRONMENT=development` (pour SQLite)
   - `SECRET_KEY`, `DEBUG=True`, `ALLOWED_HOSTS`, `CORS_ALLOWED_ORIGINS`

5. Migrations et superutilisateur :
   ```bash
   python manage.py migrate
   python manage.py createsuperuser
   ```

6. Lancer le serveur :
   ```bash
   python manage.py runserver
   ```
   API disponible sur **http://127.0.0.1:8000** (admin : `http://127.0.0.1:8000/admin/`).

## Variables d’environnement (.env)

Voir `.env.example`. Principales variables :

- `SECRET_KEY`, `DEBUG`, `ALLOWED_HOSTS`, `CORS_ALLOWED_ORIGINS`
- `ENVIRONMENT=development` → SQLite ; sinon MySQL avec `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT`
- Config email : `EMAIL_HOST`, `EMAIL_PORT`, `EMAIL_HOST_USER`, `EMAIL_HOST_PASSWORD`, etc.

## Ajustements recommandés

- **Sécurité** : en production, ne jamais laisser `DEBUG=True` et utiliser une `SECRET_KEY` forte.
- **CORS** : adapter `CORS_ALLOWED_ORIGINS` aux URLs réelles du frontend et du backoffice.
- **Base de données** : pour la prod, utiliser MySQL (ou PostgreSQL en modifiant `settings.py`) et des identifiants dédiés.
- **Médias** : en prod, servir les fichiers via un serveur web ou un stockage externe (ex. S3) au lieu de Django en dev.

## Licence / usage

Projet EATECH — usage interne ou selon accord.
