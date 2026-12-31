import sqlite3
import unittest

import app as application


class PianoFindrTests(unittest.TestCase):
    def setUp(self):
        application.app.config.update(TESTING=True)
        application.init_db()
        self.client = application.app.test_client()
        self.db = sqlite3.connect(application.DATABASE)
        self.db.row_factory = sqlite3.Row

    def tearDown(self):
        self.db.close()

    def test_home_page(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Trouve ton piano", response.data)

    def test_free_location_scores_three_points(self):
        lieu = self.db.execute("SELECT * FROM lieux WHERE id = 1").fetchone()
        result = application.score_lieu(lieu, "concours", 20, "9", "semaine")
        self.assertEqual(result["price_score"], 3)

    def test_unknown_price_is_filtered(self):
        lieu = self.db.execute("SELECT * FROM lieux WHERE id = 14").fetchone()
        result = application.score_lieu(lieu, "romantique", 20, "14", "semaine")
        self.assertIsNone(result)

    def test_over_budget_is_filtered(self):
        lieu = self.db.execute("SELECT * FROM lieux WHERE id = 17").fetchone()
        result = application.score_lieu(lieu, "romantique", 10, "18", "semaine")
        self.assertIsNone(result)

    def test_restricted_location_is_filtered(self):
        lieu = self.db.execute("SELECT * FROM lieux WHERE id = 3").fetchone()
        result = application.score_lieu(lieu, "romantique", 20, "2", "semaine")
        self.assertIsNone(result)

    def test_invalid_budget_shows_error(self):
        response = self.client.post("/", data={
            "budget": "abc",
            "district": "9",
            "piece": "1",
            "tariff": "semaine",
        })
        self.assertIn("Entrez un budget valide positif", response.data.decode("utf-8"))


if __name__ == "__main__":
    unittest.main()
