# Flash Cards français → anglais

Application de bureau en Python (`tkinter`) pour apprendre du vocabulaire.

## Fonctionnalités

- Affiche un mot français tiré au hasard
- Retourne la carte après 3 secondes pour montrer la traduction anglaise
- ✅ : mot connu, il est retiré de la liste
- ❌ : mot à revoir, il reste dans la liste
- Sauvegarde la progression dans `data/words_to_learn.csv`

## Prérequis

- Python 3
- pandas

```bash
pip install pandas
```

## Lancement

Depuis le dossier du projet :

```bash
python main.py
```

## Structure

```
flash-card-project/
├── main.py
├── data/
│   ├── french_words.csv      # liste complète
│   └── words_to_learn.csv    # créé après le premier clic sur ✅
└── images/
    ├── card_front.png
    ├── card_back.png
    ├── right.png
    └── wrong.png
```

## Format des données

```csv
French,English
chaque,each
parlé,speak
```

## Réinitialiser la progression

Supprime `data/words_to_learn.csv`.
