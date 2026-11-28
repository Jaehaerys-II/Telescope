from datetime import datetime, date
import unittest
from unittest.mock import patch
from Controller.Finance import Finance
from Controller.Income import Income
from Controller.JobPosition import JobPosition
from Controller.Expenses import Expenses
from Controller.Saving import Saving
from Controller.Investments import Investments
from Controller.Main_AI import Main_AI
from View.Dashboard import Dashboard


class TestFinanceApp(unittest.TestCase):
    def test_job_position_and_finance(self):
        job = JobPosition("Acme Corp", "Software Engineer", "$50/hr", 50.0, date(2025, 1, 1))
        self.assertEqual(job.get_company(), "Acme Corp")
        self.assertEqual(job.get_title(), "Software Engineer")
        self.assertEqual(job.get_rate(), 50.0)
        self.assertEqual(job.get_start_date(), date(2025, 1, 1))
        self.assertIsNone(job.get_end_date())

        job.set_title("Senior Software Engineer")
        self.assertEqual(job.get_title(), "Senior Software Engineer")
        self.assertIn("Senior Software Engineer", job.history["Titles"])

        job.set_pay("$60/hr")
        self.assertEqual(job.get_pay(), "$60/hr")
        self.assertIn("$60/hr", job.history["Pay Rates"])

    def test_income_calculation(self):
        job = JobPosition("Acme Corp", "Engineer", "$50/hr", 50.0, date(2025, 1, 1))
        income = Income()
        pay = income.calculate_pay(
            job_position=job,
            payperiod_start=datetime(2025, 1, 1),
            payperiod_end=datetime(2025, 1, 15),
            hours_worked=80.0
        )
        self.assertEqual(pay, 4000.0)

    def test_income_validation_errors(self):
        job = JobPosition("Acme Corp", "Engineer", "$50/hr", 50.0, date(2025, 1, 1))
        income = Income()
        with self.assertRaises(ValueError):
            income.calculate_pay(None, datetime(2025, 1, 1), datetime(2025, 1, 15), 40.0)

        with self.assertRaises(ValueError):
            income.calculate_pay(job, datetime(2025, 1, 1), datetime(2025, 1, 15), -10.0)

        with self.assertRaises(ValueError):
            income.calculate_pay(job, datetime(2025, 1, 15), datetime(2025, 1, 1), 40.0)

    def test_dashboard_methods(self):
        dashboard = Dashboard()
        dashboard.display_header()
        dashboard.display_menu()
        dashboard.show_message("Test message")

        with patch("builtins.input", return_value="1"):
            cmd = dashboard.get_command()
            self.assertEqual(cmd, 1)

        with patch("builtins.input", return_value="invalid"):
            cmd = dashboard.get_command()
            self.assertEqual(cmd, -1)

    def test_main_controller_flow(self):
        app = Main_AI()
        self.assertTrue(app.running)
        self.assertIsInstance(app.finance, Finance)
        self.assertIsInstance(app.income_service, Income)
        self.assertIsInstance(app.expenses_service, Expenses)
        self.assertIsInstance(app.saving_service, Saving)
        self.assertIsInstance(app.investments_service, Investments)

        # Test adding a job via mock input
        with patch("builtins.input", side_effect=["Tech Inc", "Dev", "$45", "45", "2025-02-01"]):
            job = app.handle_add_job()
            self.assertIsNotNone(job)
            self.assertEqual(len(app.finance.jobs), 1)

        # Test calculate income via mock input
        with patch("builtins.input", side_effect=["1", "2025-02-01", "2025-02-15", "40"]):
            app.handle_calculate_income()

        # Test list jobs
        app.handle_list_jobs()

        # Test handling exit command
        with patch("builtins.input", return_value="0"):
            app.run()
            self.assertFalse(app.running)


if __name__ == "__main__":
    unittest.main()
