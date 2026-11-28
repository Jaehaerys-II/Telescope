import os
import subprocess
import sys
import unittest
from unittest.mock import patch

from Controller.Finance import Finance
from Controller.Main_AI import app
from View.Dashboard import Dashboard


class TestDashboardApi(unittest.TestCase):
    def test_configured_origins_allow_only_selected_sites(self):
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
        env = {**os.environ, "CORS_ORIGINS": "https://site.example, https://second.example"}
        subprocess.run([sys.executable, "-c", code], env=env, check=True)

    def test_dashboard_returns_python_header_and_menu_without_input(self):
        with patch("builtins.input", side_effect=AssertionError("Unexpected terminal input")):
            response = app.test_client().get("/dashboard", headers={"Origin": "http://localhost:5173"})

        dashboard = Dashboard()
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json(), {
            "app_name": dashboard.app_name,
            "app_tag": dashboard.app_tag,
            "menu": [{"id": key, "label": value} for key, value in Finance.MENU_OPTIONS.items()],
        })
        self.assertEqual(response.headers.get("Access-Control-Allow-Origin"), "http://localhost:5173")


if __name__ == "__main__":
    unittest.main()