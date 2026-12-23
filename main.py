"""Point d'entrée du carnet de contacts (version de démarrage)."""

from fonctions import ajouter_contact, formater_contact


def main():
    contacts = []
    ajouter_contact(contacts, "Alice Martin", "0612345678", "alice@example.com")
    ajouter_contact(contacts, "Bob Durand", "0698765432")

    print("Contacts enregistrés :")
    for contact in contacts:
        print(" -", formater_contact(contact))


if __name__ == "__main__":
    main()
