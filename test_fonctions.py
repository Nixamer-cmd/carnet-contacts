"""Tests unitaires du carnet de contacts.

Lancer avec :  python -m unittest -v
"""

import tempfile
import unittest
from pathlib import Path

from fonctions import (
    ajouter_contact,
    charger_contacts,
    rechercher_contacts,
    sauvegarder_contacts,
    supprimer_contact,
    valider_email,
    valider_telephone,
)


class TestAjout(unittest.TestCase):
    def test_ajout_simple(self):
        contacts = []
        contact = ajouter_contact(contacts, "Alice", "06 12 34 56 78", "alice@example.com")
        self.assertEqual(contacts, [contact])
        self.assertEqual(contact["telephone"], "0612345678")

    def test_doublon_refuse(self):
        contacts = []
        ajouter_contact(contacts, "Alice", "0612345678")
        with self.assertRaises(ValueError):
            ajouter_contact(contacts, "alice", "0698765432")

    def test_nom_vide_refuse(self):
        with self.assertRaises(ValueError):
            ajouter_contact([], "   ", "0612345678")

    def test_telephone_invalide_refuse(self):
        with self.assertRaises(ValueError):
            ajouter_contact([], "Alice", "12345")

    def test_email_invalide_refuse(self):
        with self.assertRaises(ValueError):
            ajouter_contact([], "Alice", "0612345678", "pas-un-email")


class TestValidation(unittest.TestCase):
    def test_telephone(self):
        self.assertTrue(valider_telephone("06.12.34.56.78"))
        self.assertFalse(valider_telephone("612345678"))

    def test_email(self):
        self.assertTrue(valider_email(""))
        self.assertTrue(valider_email("a@b.fr"))
        self.assertFalse(valider_email("a@b"))


class TestRechercheSuppression(unittest.TestCase):
    def setUp(self):
        self.contacts = []
        ajouter_contact(self.contacts, "Alice Martin", "0612345678", "alice@example.com")
        ajouter_contact(self.contacts, "Bob Durand", "0698765432")

    def test_recherche_insensible_a_la_casse(self):
        resultat = rechercher_contacts(self.contacts, "MARTIN")
        self.assertEqual([c["nom"] for c in resultat], ["Alice Martin"])

    def test_recherche_sans_resultat(self):
        self.assertEqual(rechercher_contacts(self.contacts, "zzz"), [])

    def test_suppression(self):
        self.assertTrue(supprimer_contact(self.contacts, "bob durand"))
        self.assertEqual(len(self.contacts), 1)

    def test_suppression_introuvable(self):
        self.assertFalse(supprimer_contact(self.contacts, "Inconnu"))


class TestSauvegarde(unittest.TestCase):
    def test_aller_retour(self):
        contacts = []
        ajouter_contact(contacts, "Éléonore", "0612345678", "ele@example.com")
        with tempfile.TemporaryDirectory() as dossier:
            chemin = Path(dossier) / "contacts.json"
            sauvegarder_contacts(contacts, chemin)
            self.assertEqual(charger_contacts(chemin), contacts)

    def test_fichier_absent(self):
        with tempfile.TemporaryDirectory() as dossier:
            self.assertEqual(charger_contacts(Path(dossier) / "absent.json"), [])


if __name__ == "__main__":
    unittest.main()
