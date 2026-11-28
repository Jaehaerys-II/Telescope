import unittest
from unittest.mock import patch

from Controller.Main_AI import app
from View.Dashboard import Dashboard


class TestGreeting(unittest.TestCase):
    def test_dashboard_greeting_returns_and_displays_message(self):
        dashboard = Dashboard()
        with patch.object(dashboard, "show_message") as show_message:
            self.assertEqual(dashboard.greeting(), "Python Connected")
        show_message.assert_called_once_with("Python Connected")

    def test_endpoint_calls_dashboard_greeting(self):
        with patch.object(Dashboard, "greeting", return_value="Dashboard greeting") as greeting:
            response = app.test_client().get("/greeting", headers={"Origin": "http://localhost:5173"})
        greeting.assert_called_once_with()
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json(), {"message": "Dashboard greeting"})
        self.assertEqual(response.headers.get("Access-Control-Allow-Origin"), "http://localhost:5173")

    def test_endpoint_returns_dashboard_message(self):
        response = app.test_client().get("/greeting")
        self.assertEqual(response.get_json(), {"message": "Python Connected"})


if __name__ == "__main__":
    unittest.main()