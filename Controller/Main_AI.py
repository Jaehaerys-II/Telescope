import os  # Read environment-based configuration.
import sys  # Adjust the import path for direct execution.
from flask import Flask, jsonify  # Create the web app and JSON responses.
from flask_cors import CORS  # Configure cross-origin access.
from datetime import datetime  # Make datetime available to this module.
from pathlib import Path  # Resolve the project root from this file.

# Ensure project root is in sys.path when running Controller/Main_AI.py directly
project_root = str(Path(__file__).resolve().parent.parent)  # Resolve the parent of Controller.
if project_root not in sys.path:  # Avoid adding the root more than once.
    sys.path.insert(0, project_root)  # Allow project imports when launched directly.

from Controller.Finance import Finance  # Provide the finance menu and its labels.
from Controller.Investments import Investments
from Controller.JobPosition import JobPosition
from View.Dashboard import Dashboard  # Provide dashboard data and greeting.
from Model.repository import SQLiteFinanceRepository
# from Controller.Income import Income
# from Controller.Expenses import Expenses
# from Controller.Saving import Saving
# from Controller.Investments import Investments
# from Controller.JobPosition import JobPosition
# from View.Dashboard import Dashboard


class Main_AI:  # Wrap the command-line finance menu.
    def __init__(self):  # Initialize the controller and run flag.
        self.finance = Finance()  # Create the finance controller.
        self.income_service = self.finance.income
        self.expenses_service = self.finance.expenses
        self.saving_service = self.finance.savings
        self.investments_service = Investments()
        # self.income_service = Income()
        # self.expenses_service = Expenses()
        # self.saving_service = Saving()
        # self.investments_service = Investments()
        # self.dashboard = Dashboard()
        self.running = True  # Allow the menu loop to execute.

    # def handle_add_job(self):
    #     print("\n--- Add New Job Position ---")
    #     try:
    #         job = self.finance.new_job()
    #         return job
    #     except ValueError as e:
    #         print(f"Error adding job position: {e}")
    #         return None

    # def handle_calculate_income(self):
    #     print("\n--- Calculate Income / Pay ---")
    #     if not self.finance.jobs:
    #         print("No job positions found. Please add a job position first.")
    #         add_now = input("Would you like to add one now? (y/n): ").strip().lower()
    #         if add_now == 'y':
    #             job = self.handle_add_job()
    #             if not job:
    #                 return
    #         else:
    #             return

        # print("\nAvailable Job Positions:")
        # for idx, job in enumerate(self.finance.jobs, start=1):
        #     print(f"  [{idx}] {job.get_title()} at {job.get_company()} (Rate: ${job.get_rate():.2f}/hr)")
        #
        # try:
        #     choice = int(input("Select job position: ").strip())
        #     if choice < 1 or choice > len(self.finance.jobs):
        #         print("Invalid job selection.")
        #         return
        #     selected_job = self.finance.jobs[choice - 1]
        #
        #     start_str = input("Pay period start (YYYY-MM-DD): ").strip()
        #     end_str = input("Pay period end (YYYY-MM-DD): ").strip()
        #     hours = float(input("Hours worked: ").strip())
        #
        #     start_date = datetime.strptime(start_str, "%Y-%m-%d")
        #     end_date = datetime.strptime(end_str, "%Y-%m-%d")
        #
        #     self.income_service.calculate_pay(
        #         job_position=selected_job,
        #         payperiod_start=start_date,
        #         payperiod_end=end_date,
        #         hours_worked=hours
        #     )
        # except ValueError as e:
        #     print(f"Input error: {e}")
        # except TypeError as e:
        #     print(f"Type error: {e}")

    # def handle_expenses(self):
    #     print("\n--- Expenses Management ---")
    #     print("Expense tracker module ready.")
    #
    # def handle_savings(self):
    #     print("\n--- Savings Management ---")
    #     print("Savings tracker module ready.")
    #
    # def handle_investments(self):
    #     print("\n--- Investments Management ---")
    #     print("Investments tracker module ready.")
    #
    # def handle_list_jobs(self):
    #     print("\n--- Current Job Positions ---")
    #     if not self.finance.jobs:
    #         print("No job positions recorded.")
    #         return
    #
    #     for idx, job in enumerate(self.finance.jobs, start=1):
    #         print(f"  [{idx}] Company: {job.get_company()} | Title: {job.get_title()} | "
    #               f"Rate: ${job.get_rate():.2f} | Start Date: {job.get_start_date()}")

    def handle_add_job(self):
        try:
            fields = self.income_service.new_job()
            job = JobPosition(*fields)
        except ValueError as exc:
            print(f"Error adding job position: {exc}")
            return None
        self.finance.jobs.append(job)
        return job

    def handle_calculate_income(self):
        if not self.finance.jobs:
            print("No job positions recorded.")
            return None
        self.handle_list_jobs()
        try:
            choice = int(input("Select job position: ").strip())
            if not 1 <= choice <= len(self.finance.jobs):
                raise ValueError("Invalid job selection.")
            start = datetime.strptime(input("Pay period start (YYYY-MM-DD): ").strip(), "%Y-%m-%d")
            end = datetime.strptime(input("Pay period end (YYYY-MM-DD): ").strip(), "%Y-%m-%d")
            hours = float(input("Hours worked: ").strip())
            pay = self.income_service.calculate_pay(self.finance.jobs[choice - 1], start, end, hours)
        except ValueError as exc:
            print(f"Input error: {exc}")
            return None
        print(f"Gross pay: ${pay:.2f}")
        return pay

    def handle_list_jobs(self):
        if not self.finance.jobs:
            print("No job positions recorded.")
        for index, job in enumerate(self.finance.jobs, start=1):
            print(f"[{index}] {job.get_title()} at {job.get_company()} ({job.get_pay()} {job.get_rate()})")

    def run(self):  # Run the finance menu while the flag is set.
        # self.dashboard.display_header()
        while self.running:  # Check whether another menu iteration is allowed.
            self.finance.main_menu()  # Handle one finance selection.
            self.running = False  # Stop after that selection.
app = Flask(__name__)  # Create the shared Flask application.
CORS(app, origins=[origin.strip() for origin in os.environ.get(  # Configure allowed origins from the environment.
    "CORS_ORIGINS", "http://localhost:5173"  # Default to the local frontend.
).split(",") if origin.strip()])  # Split, trim, and discard empty origins.

app.config['DATABASE_PATH'] = os.environ.get('FINANCE_DATABASE_PATH', str(Path(app.instance_path) / 'finance.sqlite3'))
app.config['FINANCE_REPOSITORY_FACTORY'] = lambda: SQLiteFinanceRepository(app.config['DATABASE_PATH'])


@app.cli.command('seed-demo')
def seed_demo():
    """Add the fictional demo user once without replacing existing records."""
    from Model.demo_data import generate_demo_data
    import click
    created = app.config['FINANCE_REPOSITORY_FACTORY']().seed_demo(generate_demo_data())
    click.echo('Demo data created.' if created else 'Demo user already exists; no changes made.')


@app.get('/api/demo')
def demo_data():
    repository = app.config['FINANCE_REPOSITORY_FACTORY']()
    user = repository.get_user('demo-user')
    if user is None:
        return jsonify(error='Demo data has not been seeded.'), 404
    return jsonify(user=user, income=repository.list_income(user['id']), expenses=repository.list_expenses(user['id']))

@app.get("/greeting")  # Register the greeting endpoint.
def greeting():  # Build a greeting response.
    return jsonify(message=Dashboard().greeting())  # Return the dashboard greeting as JSON.

@app.get("/dashboard")  # Register the dashboard metadata endpoint.
def dashboard():  # Build the dashboard response.
    dashboard = Dashboard()  # Obtain the display metadata.
    return jsonify(  # Serialize the metadata and menu as JSON.
        app_name=dashboard.app_name,  # Include the displayed application name.
        app_tag=dashboard.app_tag,  # Include the displayed tagline.
        menu=[{"id": key, "label": value} for key, value in Finance.MENU_OPTIONS.items()],  # Convert menu entries to objects.
    )

def main_ai():  # Start the web server entry point.
    #app = Main_AI()
    #app.run()
    app.run(port=5001)  # Serve the Flask app on port 5001.

if __name__ == "__main__":  # Only start the server when run as a script.
    main_ai()  # Invoke the entry point.
