# Supply dates for employment records and pay periods.
from datetime import datetime, date
# Provide test cases, assertions, and the direct-execution runner.
import unittest
# Replace interactive input with predetermined answers.
from unittest.mock import patch
# Check the controller's finance model and job collection.
from Controller.Finance import Finance
# Exercise pay calculations and verify the income service.
from Controller.Income import Income
# Construct employment records for finance and income tests.
from Controller.JobPosition import JobPosition
# Verify the controller initializes its expenses service.
from Controller.Expenses import Expenses
# Verify the controller initializes its savings service.
from Controller.Saving import Saving
# Verify the controller initializes its investments service.
from Controller.Investments import Investments
# Exercise the main controller's interactive workflow.
from Controller.Main_AI import Main_AI
# Exercise dashboard output and command parsing.
from View.Dashboard import Dashboard


# Cover model behavior, dashboard commands, and controller workflows.
class TestFinanceApp(unittest.TestCase):
    # Check job fields and history after title and pay updates.
    def test_job_position_and_finance(self):
        # Create an active job with a known hourly rate and start date.
        job = JobPosition("Acme Corp", "Software Engineer", "$50/hr", 50.0, date(2025, 1, 1))
        # Verify the stored employer.
        self.assertEqual(job.get_company(), "Acme Corp")
        # Verify the initial title.
        self.assertEqual(job.get_title(), "Software Engineer")
        # Verify the numeric rate used for calculations.
        self.assertEqual(job.get_rate(), 50.0)
        # Verify the employment start date.
        self.assertEqual(job.get_start_date(), date(2025, 1, 1))
        # An ongoing job has no end date.
        self.assertIsNone(job.get_end_date())

        # Change the job title.
        job.set_title("Senior Software Engineer")
        # The current title should reflect the update.
        self.assertEqual(job.get_title(), "Senior Software Engineer")
        # The new title should also appear in the history.
        self.assertIn("Senior Software Engineer", job.history["Titles"])

        # Change the display pay rate.
        job.set_pay("$60/hr")
        # The current pay should reflect the update.
        self.assertEqual(job.get_pay(), "$60/hr")
        # The new pay should also appear in the history.
        self.assertIn("$60/hr", job.history["Pay Rates"])

    # Check gross pay for a valid job and pay period.
    def test_income_calculation(self):
        # Use a job paying 50 currency units per hour.
        job = JobPosition("Acme Corp", "Engineer", "$50/hr", 50.0, date(2025, 1, 1))
        # Create the calculation service.
        income = Income()
        # Calculate pay for 80 hours in the selected period.
        pay = income.calculate_pay(
            # Associate the calculation with the hourly job.
            job_position=job,
            # Begin the pay period on January 1.
            payperiod_start=datetime(2025, 1, 1),
            # End the pay period on January 15.
            payperiod_end=datetime(2025, 1, 15),
            # Supply the number of hours worked.
            hours_worked=80.0
        )
        # Eighty hours at 50 per hour should produce 4000.
        self.assertEqual(pay, 4000.0)

    # Reject missing jobs, negative hours, and reversed pay periods.
    def test_income_validation_errors(self):
        # Provide a valid job for the cases that need one.
        job = JobPosition("Acme Corp", "Engineer", "$50/hr", 50.0, date(2025, 1, 1))
        # Exercise validation through the income service.
        income = Income()
        # A calculation without a job must fail.
        with self.assertRaises(ValueError):
            # Pass no job while keeping the remaining inputs valid.
            income.calculate_pay(None, datetime(2025, 1, 1), datetime(2025, 1, 15), 40.0)

        # Negative hours must fail validation.
        with self.assertRaises(ValueError):
            # Supply a negative number of hours for a valid period.
            income.calculate_pay(job, datetime(2025, 1, 1), datetime(2025, 1, 15), -10.0)

        # A pay period ending before it starts must fail validation.
        with self.assertRaises(ValueError):
            # Reverse the start and end dates.
            income.calculate_pay(job, datetime(2025, 1, 15), datetime(2025, 1, 1), 40.0)

    # Exercise dashboard display methods and command parsing.
    def test_dashboard_methods(self):
        # Create the dashboard used throughout this test.
        dashboard = Dashboard()
        # Ensure the header can be displayed.
        dashboard.display_header()
        # Ensure the menu displays its choices and returns the entered command.
        with patch("builtins.input", return_value="1"), patch("builtins.print") as output:
            self.assertEqual(dashboard.display_menu({1: "Income"}), "1")
            output.assert_any_call("  [1] Income")
        # Ensure an arbitrary message can be displayed.
        dashboard.show_message("Test message")

        # Simulate entering a numeric menu command.
        with patch("builtins.input", return_value="1"):
            # Read and parse the mocked input.
            cmd = dashboard.get_command()
            # Commands remain strings for the finance menu.
            self.assertEqual(cmd, "1")

        # Simulate entering a nonnumeric command.
        with patch("builtins.input", return_value="invalid"):
            # Read the invalid input through the same parser.
            cmd = dashboard.get_command()
            # The menu receives invalid input unchanged for dispatch.
            self.assertEqual(cmd, "invalid")

    # Exercise controller initialization and an interactive job workflow.
    def test_main_controller_flow(self):
        # Construct the controller and its services.
        app = Main_AI()
        # A new controller starts in the running state.
        self.assertTrue(app.running)
        # Verify the finance model was initialized.
        self.assertIsInstance(app.finance, Finance)
        # Verify the income service was initialized.
        self.assertIsInstance(app.income_service, Income)
        # Verify the expenses service was initialized.
        self.assertIsInstance(app.expenses_service, Expenses)
        # Verify the savings service was initialized.
        self.assertIsInstance(app.saving_service, Saving)
        # Verify the investments service was initialized.
        self.assertIsInstance(app.investments_service, Investments)

        # Test adding a job via mock input
        with patch("builtins.input", side_effect=["Tech Inc", "Dev", "45", "Hourly", "2025-02-01"]):
            # Consume the supplied job details through the controller.
            job = app.handle_add_job()
            # A job should have been created.
            self.assertIsNotNone(job)
            # The finance model should contain that one job.
            self.assertEqual(len(app.finance.jobs), 1)

        # Test calculate income via mock input
        with patch("builtins.input", side_effect=["1", "2025-02-01", "2025-02-15", "40"]):
            # Select the job and calculate pay for the supplied period and hours.
            self.assertEqual(app.handle_calculate_income(), 1800.0)

        # Test list jobs
        app.handle_list_jobs()

        # The controller handles one menu selection and then stops.
        with patch("builtins.input", return_value="0"):
            # Run the controller loop with the Dashboard selection.
            app.run()
            # Completing the selection clears the running flag.
            self.assertFalse(app.running)

    def test_income_edge_cases(self):
        income = Income()
        start = datetime(2025, 1, 1)
        job = JobPosition("Acme", "Engineer", 25.5, "Hourly", "2025-01-01")
        self.assertEqual(income.calculate_pay(job, start, start, 2), 51.0)
        self.assertEqual(income.calculate_pay(job, start, start, 0), 0)
        for hours in (-1, float("nan"), float("inf"), True, "40"):
            with self.subTest(hours=hours), self.assertRaises(ValueError):
                income.calculate_pay(job, start, start, hours)
        job.set_rate("Salary")
        with self.assertRaises(ValueError):
            income.calculate_pay(job, start, start, 40)

    def test_job_workflow_rejects_invalid_input(self):
        app = Main_AI()
        with patch("builtins.input", side_effect=["Acme", "Engineer", "invalid"]):
            self.assertIsNone(app.handle_add_job())
        self.assertEqual(app.finance.jobs, [])
        self.assertIsNone(app.handle_calculate_income())
        app.finance.jobs.append(JobPosition("Acme", "Engineer", 25, "Hourly", "2025-01-01"))
        with patch("builtins.input", return_value="0"):
            self.assertIsNone(app.handle_calculate_income())


# Allow this file to run independently as a unittest module.
if __name__ == "__main__":
    # Discover and run the test cases defined above.
    unittest.main()
