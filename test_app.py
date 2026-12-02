import unittest
from app import score_url

class PhishGuardTests(unittest.TestCase):
    def test_plain_http_adds_risk(self):
        self.assertGreaterEqual(score_url("http://example.com")["score"], 15)

    def test_https_domain_without_signals(self):
        self.assertEqual(score_url("https://example.org")["score"], 0)

    def test_ip_host_adds_risk(self):
        result = score_url("http://192.0.2.10")
        self.assertTrue(any("IP address" in reason for reason in result["reasons"]))

    def test_shortener_is_flagged(self):
        result = score_url("https://bit.ly/example")
        self.assertTrue(any("shortening service" in reason for reason in result["reasons"]))

    def test_long_url_is_flagged(self):
        result = score_url("https://example.org/" + "a" * 110)
        self.assertTrue(any("unusually long" in reason for reason in result["reasons"]))

    def test_score_is_bounded(self):
        result = score_url("http://192.0.2.10:8080/login/verify/account/" + "x" * 120)
        self.assertGreaterEqual(result["score"], 0)
        self.assertLessEqual(result["score"], 100)

if __name__ == "__main__":
    unittest.main()
