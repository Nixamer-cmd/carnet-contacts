# Carnet de contacts

Petit programme Python en ligne de commande pour gérer un carnet de contacts :
ajout, liste, recherche et suppression, avec sauvegarde automatique dans un fichier.

## Contexte

Projet réalisé dans le cadre du cours de Culture Numérique 3 (EPF, ingénieur 2A).
Il sert de support au TP guidé « Utiliser GitHub pour gérer et suivre un projet
informatique » : le développement est découpé en plusieurs commits pour conserver
l'historique du travail.

**Auteur :** Kiran ELISABETH

## Objectifs

- Écrire un programme Python découpé en fonctions réutilisables et testables.
- Manipuler des fichiers (lecture et écriture JSON) et valider des saisies.
- Mettre en pratique Git et GitHub : dépôt, clonage, commits réguliers, push.
- Documenter le projet avec un README et vérifier le code avec des tests.

## Fonctionnalités réalisées

- Ajouter un contact (nom, téléphone, e-mail facultatif).
- Lister tous les contacts.
- Rechercher par nom, téléphone ou e-mail (sans tenir compte des majuscules).
- Supprimer un contact par son nom.
- Sauvegarde automatique dans `contacts.json` et rechargement au lancement suivant.
- Validation des saisies : nom non vide, téléphone français à 10 chiffres,
  e-mail bien formé, refus des doublons.
- Tests unitaires avec `unittest`.

## Technologies utilisées

- Python 3.10 ou plus récent (bibliothèque standard uniquement : `json`, `re`,
  `pathlib`, `unittest`).
- Git et GitHub pour le suivi de version.

## Installation et utilisation

```bash
git clone https://github.com/<utilisateur>/<nom-du-projet>.git
cd <nom-du-projet>
python main.py
```

Le menu propose : ajouter, lister, rechercher, supprimer ou quitter.
Les contacts sont enregistrés dans `contacts.json`, créé au premier ajout.

## Lancer les tests

```bash
python -m unittest -v
```

## Structure du projet

```
.
├── main.py             # menu interactif
├── fonctions.py        # logique du carnet (ajout, recherche, sauvegarde...)
├── test_fonctions.py   # tests unitaires
├── README.md
└── .gitignore
```

## Pistes d'amélioration

- Modifier un contact existant.
- Trier les contacts par nom.
- Exporter les contacts au format CSV.
