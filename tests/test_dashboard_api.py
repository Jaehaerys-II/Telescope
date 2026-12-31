# Copy the parent environment when configuring the isolated subprocess.
import os
# Start a fresh interpreter so CORS configuration is read at import time.
import subprocess
# Reuse the interpreter running this test suite.
import sys
# Provide the test case and direct-execution runner.
import unittest
# Replace terminal input to detect unexpected interactive prompts.
from unittest.mock import patch

# Compare the API menu with the finance controller's source of options.
from Controller.Finance import Finance
# Exercise the Flask application without starting a server.
from Controller.Main_AI import app
# Compare API metadata with the dashboard's defaults.
from View.Dashboard import Dashboard


# Cover the dashboard endpoint and its cross-origin policy.
class TestDashboardApi(unittest.TestCase):
    def test_dashboard_includes_investing(self):
        response = app.test_client().get("/dashboard")
        self.assertIn({"id": 7, "label": "Investing"}, response.get_json()["menu"])

    # Check that a configured allowlist excludes every other origin.
    def test_configured_origins_allow_only_selected_sites(self):
        # Import the app in a fresh process and check allowed and rejected origins.
        code = '''
from Controller.Main_AI import app
client = app.test_client()
for origin in ("https://site.example", "https://second.example"):
    response = client.get("/dashboard", headers={"Origin": origin})
    assert response.headers.get("Access-Control-Allow-Origin") == origin
for origin in ("https://untrusted.example", "http://localhost:5173"):
    response = client.get("/dashboard", headers={"Origin": origin})
    assert "Access-Control-Allow-Origin" not in response.headers
'''
        # Override the allowlist while retaining the rest of the environment.
        env = {**os.environ, "CORS_ORIGINS": "https://site.example, https://second.example"}
        # Propagate any failed subprocess assertion to this test.
        subprocess.run([sys.executable, "-c", code], env=env, check=True)

    # Verify dashboard data can be served without requesting terminal input.
    def test_dashboard_returns_python_header_and_menu_without_input(self):
        # Fail immediately if handling the request prompts the user.
        with patch("builtins.input", side_effect=AssertionError("Unexpected terminal input")):
            # Request the dashboard from the default local frontend origin.
            response = app.test_client().get("/dashboard", headers={"Origin": "http://localhost:5173"})

        # Use the same dashboard defaults that should populate the response.
        dashboard = Dashboard()
        # A successful request must return HTTP 200.
        self.assertEqual(response.status_code, 200)
        # Verify the complete JSON payload, including the controller's menu order.
        self.assertEqual(response.get_json(), {
            # The application name comes from the dashboard.
            "app_name": dashboard.app_name,
            # The application tagline also comes from the dashboard.
            "app_tag": dashboard.app_tag,
            # Convert each controller menu option into its API representation.
            "menu": [{"id": key, "label": value} for key, value in Finance.MENU_OPTIONS.items()],
        })
        # The default local frontend must be allowed to read the response.
        self.assertEqual(response.headers.get("Access-Control-Allow-Origin"), "http://localhost:5173")


# Allow this file to run independently as a unittest module.
if __name__ == "__main__":
    # Discover and run the test cases defined above.
    unittest.main()