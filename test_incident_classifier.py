import unittest

from incident_classifier import classify_incident, severity, ticket_summary


class IncidentClassifierTests(unittest.TestCase):
    def test_dns(self):
        self.assertEqual(classify_incident("NXDOMAIN for app.example.com")["category"], "dns")

    def test_database(self):
        result = classify_incident("Neon: remaining connection slots are reserved", "many users")
        self.assertEqual(result["category"], "database")
        self.assertEqual(result["severity"], "P2")

    def test_rate_limit(self):
        self.assertEqual(classify_incident("429 Too Many Requests from upstream")["category"], "rate-limit")

    def test_severity(self):
        self.assertEqual(severity("production down"), "P1")
        self.assertEqual(severity("single user"), "P3")

    def test_summary(self):
        self.assertIn("category=deployment", ticket_summary("Build failed: module not found"))


if __name__ == "__main__":
    unittest.main()
