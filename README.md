# 🤖 Game Bot

Projet Python permettant d'automatiser des actions au sein d'un jeu vidéo

## Structure du projet

```text
game-bot/
├── .venv/                   # Environnement virtuel Python local
├── logs/                    # Fichiers de journalisation
├── src/
│   ├── actions.py           # Actions simples effectuées dans le jeu
│   ├── data/
│   │   ├───screenshots/     # Image enregistrés au format PNG ou JPG
│   │   └── moves/           # Enchainements de mouvements enregistrés au format JSON
│   ├── execution.py         # Lecture et exécution des mouvements enregistrés
│   ├── helpers.py           # Chargement et sauvegarde des données
│   ├── listener.py          # Enregistrement des entrées clavier
│   ├── main.py              # Point d'entrée de l'application
│   ├── pos_and_click.py     # Positionnement et clics de la souris
│   ├── system.py            # Boucle principale et gestion des interruptions
│   ├── vision.py            # Détection et analyse de l'écran
│   ├── game_bot.egg-info/   # Métadonnées générées par l'installation du paquet
│   └── services/
│       ├── logger.py        # Configuration de la journalisation
│       └── ocr.py           # Reconnaissance optique de caractères
├── .gitignore               # Fichiers et dossiers excluits de Git
├── pyproject.toml           # Configuration du paquet et dépendances
└── README.md                # Présentation et documentation du projet
```


## Initialisation du projet

Cloner le dépôt du projet :

```bash
git clone https://github.com/PaulLemonnier/game-bot.git
cd game-bot
```

Créer et activer un environnement virtuel Python :

```bash
python -m venv .venv
source .venv/bin/activate #for Linux
source .venv/Scripts/activate #for Windows
```

Installer les dépendances Python :

```bash
python -m pip install -e .
```
