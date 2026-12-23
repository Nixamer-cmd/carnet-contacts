"""Fonctions de gestion d'un carnet de contacts.

Un contact est un dictionnaire : {"nom": ..., "telephone": ..., "email": ...}.
Le carnet est une simple liste de contacts.
"""

import json
from pathlib import Path


def ajouter_contact(contacts, nom, telephone, email=""):
    """Ajoute un contact à la liste et le renvoie.

    Lève ValueError si le nom est vide ou si le contact existe déjà.
    """
    nom = nom.strip()
    if not nom:
        raise ValueError("Le nom ne peut pas être vide.")
    if any(c["nom"].lower() == nom.lower() for c in contacts):
        raise ValueError(f"Le contact « {nom} » existe déjà.")

    contact = {"nom": nom, "telephone": telephone.strip(), "email": email.strip()}
    contacts.append(contact)
    return contact


def formater_contact(contact):
    """Renvoie une ligne de texte lisible pour un contact."""
    ligne = f"{contact['nom']} - {contact['telephone']}"
    if contact["email"]:
        ligne += f" - {contact['email']}"
    return ligne


def rechercher_contacts(contacts, texte):
    """Renvoie les contacts dont le nom, le téléphone ou l'e-mail contient `texte`.

    La recherche ne tient pas compte des majuscules.
    """
    texte = texte.strip().lower()
    return [
        c
        for c in contacts
        if texte in c["nom"].lower()
        or texte in c["telephone"].lower()
        or texte in c["email"].lower()
    ]


def supprimer_contact(contacts, nom):
    """Supprime le contact portant ce nom. Renvoie True s'il a été trouvé."""
    nom = nom.strip().lower()
    for contact in contacts:
        if contact["nom"].lower() == nom:
            contacts.remove(contact)
            return True
    return False


def sauvegarder_contacts(contacts, chemin):
    """Enregistre la liste de contacts dans un fichier JSON."""
    with open(chemin, "w", encoding="utf-8") as fichier:
        json.dump(contacts, fichier, ensure_ascii=False, indent=2)


def charger_contacts(chemin):
    """Charge les contacts depuis un fichier JSON.

    Renvoie une liste vide si le fichier n'existe pas encore.
    """
    if not Path(chemin).exists():
        return []
    with open(chemin, encoding="utf-8") as fichier:
        return json.load(fichier)
