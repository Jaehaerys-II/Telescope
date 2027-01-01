import json
import unittest
from collections import defaultdict
from datetime import date, timedelta

from Model.demo_data import generate_demo_data


class TestDemoData(unittest.TestCase):
    def test_deterministic_fresh_json_serializable_records(self):
        data = generate_demo_data()
        self.assertEqual(data, generate_demo_data())
        self.assertEqual(json.loads(json.dumps(data)), data)
        self.assertEqual(data["user"], {"id": "demo-user", "name": "Alex Example"})
        data["income"][0]["daily_hours"][0] = 999
        self.assertNotEqual(data, generate_demo_data())

    def test_income_dates_hours_and_arithmetic(self):
        income = generate_demo_data()["income"]
        self.assertEqual(len(income), 105)
        self.assertEqual(len({record["id"] for record in income}), len(income))
        for index, record in enumerate(income):
            day = date.fromisoformat(record["date"])
            self.assertEqual(day, date(2024, 1, 1) + timedelta(weeks=index))
            self.assertEqual(record["user_id"], "demo-user")
            self.assertEqual(len(record["daily_hours"]), 7)
            self.assertTrue(all(isinstance(h, (int, float)) and h >= 0 for h in record["daily_hours"]))
            self.assertEqual(record["hours"], sum(record["daily_hours"]))
            self.assertNotEqual(record["hours"], 40)
            self.assertTrue(all(hours != 8 for hours in record["daily_hours"]))
            if record["date"] not in ("2024-07-08", "2025-08-11", "2025-12-29"):
                self.assertGreaterEqual(record["hours"], 39)
                self.assertLessEqual(record["hours"], 42)
            self.assertEqual(record["hourly_rate_cents"], 2000)
            self.assertEqual(record["tax_rate_basis_points"], 1500)
            self.assertEqual(record["gross_cents"], record["hours"] * 2000)
            self.assertEqual(record["tax_cents"], record["gross_cents"] * 15 // 100)
            self.assertEqual(record["net_cents"], record["gross_cents"] - record["tax_cents"])
            self.assertTrue(record["description"])
            for offset, hours in enumerate(record["daily_hours"]):
                if day + timedelta(days=offset) > date(2025, 12, 31):
                    self.assertEqual(hours, 0)

    def test_monthly_expenses_and_trip_correlations(self):
        data = generate_demo_data()
        expenses = data["expenses"]
        self.assertEqual(len({e["id"] for e in expenses}), len(expenses))
        by_month = defaultdict(dict)
        for expense in expenses:
            day = date.fromisoformat(expense["date"])
            self.assertIn(day.year, (2024, 2025))
            self.assertEqual(expense["user_id"], "demo-user")
            self.assertGreater(expense["amount_cents"], 0)
            self.assertTrue(expense["description"])
            self.assertNotIn(expense["category"], by_month[day.year, day.month])
            by_month[day.year, day.month][expense["category"]] = expense["amount_cents"]
        self.assertEqual(len(by_month), 24)
        for year in (2024, 2025):
            for month in range(1, 13):
                values = by_month[year, month]
                self.assertEqual(values["rent"], 120000 + 5000 * (year - 2024))
                self.assertEqual(values["subscriptions"], 2500 + 200 * (year - 2024))
                self.assertTrue({"food", "gas", "utilities"} <= values.keys())
            for category in ("food", "gas", "utilities"):
                self.assertGreater(len({by_month[year, month][category] for month in range(1, 13)}), 1)
        for week in ("2024-07-08", "2025-08-11"):
            trip = next(record for record in data["income"] if record["date"] == week)
            month = date.fromisoformat(week)
            values = by_month[month.year, month.month]
            normal = by_month[month.year, month.month - 1]
            self.assertLess(trip["hours"], 30)
            self.assertEqual(trip["daily_hours"].count(0), 5)
            self.assertTrue({"travel", "hotel"} <= values.keys())
            self.assertLess(values["utilities"], normal["utilities"])
            self.assertGreater(values["food"], normal["food"])
            self.assertGreater(values["gas"], normal["gas"])


if __name__ == "__main__":
    unittest.main()