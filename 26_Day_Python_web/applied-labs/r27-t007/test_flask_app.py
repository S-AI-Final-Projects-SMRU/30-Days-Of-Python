"""Adapter tests for R27-T007: the Flask route must return what the pure handler returns.

Skipped when Flask is not installed, so the pure tests still run anywhere.
"""

import importlib.util
import unittest

from example import handle_add

HAS_FLASK = importlib.util.find_spec("flask") is not None


@unittest.skipUnless(HAS_FLASK, "Flask is not installed (pip install flask)")
class TestFlaskAdapter(unittest.TestCase):
    def setUp(self):
        from flask_app import create_app

        self.client = create_app().test_client()

    def test_route_matches_pure_handler(self):
        for body in ['{"a": 2, "b": 3}', '{"a": 2}', '{"a": "2", "b": 3}']:
            with self.subTest(body=body):
                response = self.client.post("/add", data=body, content_type="application/json")
                self.assertEqual((response.status_code, response.get_json()), handle_add(body))

    def test_contract_over_http(self):
        response = self.client.post("/add", data='{"a": 2, "b": 3}', content_type="application/json")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json(), {"sum": 5})


if __name__ == "__main__":
    unittest.main()
