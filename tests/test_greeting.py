# Provide unittest assertions and the direct-execution runner.
import unittest
# Observe dashboard calls without invoking their original implementations.
from unittest.mock import patch

# Send requests through the Flask test client.
from Controller.Main_AI import app
# Test the dashboard greeting both directly and through the endpoint.
from View.Dashboard import Dashboard


# Cover the dashboard greeting and its HTTP representation.
class TestGreeting(unittest.TestCase):
    # The dashboard should both return and display its greeting.
    def test_dashboard_greeting_returns_and_displays_message(self):
        # Create a dashboard whose display method can be observed.
        dashboard = Dashboard()
        # Intercept display calls instead of printing the greeting.
        with patch.object(dashboard, "show_message") as show_message:
            # Check the value returned to callers.
            self.assertEqual(dashboard.greeting(), "Python Connected")
        # Check that the same value was displayed exactly once.
        show_message.assert_called_once_with("Python Connected")

    # The endpoint should delegate to the dashboard and expose its result.
    def test_endpoint_calls_dashboard_greeting(self):
        # Substitute a distinctive greeting and track the delegation.
        with patch.object(Dashboard, "greeting", return_value="Dashboard greeting") as greeting:
            # Include the local frontend origin to exercise CORS headers.
            response = app.test_client().get("/greeting", headers={"Origin": "http://localhost:5173"})
        # Ensure the endpoint invoked the dashboard exactly once.
        greeting.assert_called_once_with()
        # Confirm successful delivery of the response.
        self.assertEqual(response.status_code, 200)
        # Confirm the dashboard's return value is serialized as the message.
        self.assertEqual(response.get_json(), {"message": "Dashboard greeting"})
        # Permit the local frontend to read the greeting.
        self.assertEqual(response.headers.get("Access-Control-Allow-Origin"), "http://localhost:5173")

    # Check the endpoint's real greeting without mocking the dashboard.
    def test_endpoint_returns_dashboard_message(self):
        # Request the greeting without an Origin header.
        response = app.test_client().get("/greeting")
        # The JSON message should match the dashboard's default greeting.
        self.assertEqual(response.get_json(), {"message": "Python Connected"})


# Allow the tests to be run directly from this file.
if __name__ == "__main__":
    # Discover and execute the test case above.
    unittest.main()