import unittest

from app.tickets import creer_ticket, fermer_ticket


class TestTickets(unittest.TestCase):
    def test_creation(self):
        self.assertEqual(creer_ticket(" Bug ")["titre"], "Bug")

    def test_titre_vide(self):
        with self.assertRaises(ValueError):
            creer_ticket("  ")

    def test_fermeture(self):
        self.assertEqual(fermer_ticket(creer_ticket("A"))["statut"], "ferme")


if __name__ == "__main__":
    unittest.main()
