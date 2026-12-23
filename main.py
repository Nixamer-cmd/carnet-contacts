"""Point d'entrée du carnet de contacts : menu interactif."""

from fonctions import (
    ajouter_contact,
    charger_contacts,
    formater_contact,
    rechercher_contacts,
    sauvegarder_contacts,
    supprimer_contact,
)

FICHIER = "contacts.json"

MENU = """
=== Carnet de contacts ===
1. Ajouter un contact
2. Lister les contacts
3. Rechercher un contact
4. Supprimer un contact
0. Quitter
"""


def afficher(contacts):
    """Affiche une liste de contacts, ou un message si elle est vide."""
    if not contacts:
        print("Aucun contact.")
        return
    for contact in contacts:
        print(" -", formater_contact(contact))


def main():
    contacts = charger_contacts(FICHIER)
    while True:
        print(MENU)
        choix = input("Votre choix : ").strip()

        if choix == "1":
            nom = input("Nom : ")
            telephone = input("Téléphone : ")
            email = input("E-mail (facultatif) : ")
            try:
                ajouter_contact(contacts, nom, telephone, email)
                sauvegarder_contacts(contacts, FICHIER)
                print("Contact ajouté.")
            except ValueError as erreur:
                print("Erreur :", erreur)
        elif choix == "2":
            afficher(contacts)
        elif choix == "3":
            texte = input("Texte à rechercher : ")
            afficher(rechercher_contacts(contacts, texte))
        elif choix == "4":
            nom = input("Nom du contact à supprimer : ")
            if supprimer_contact(contacts, nom):
                sauvegarder_contacts(contacts, FICHIER)
                print("Contact supprimé.")
            else:
                print("Contact introuvable.")
        elif choix == "0":
            print("Au revoir !")
            break
        else:
            print("Choix invalide.")


if __name__ == "__main__":
    main()
