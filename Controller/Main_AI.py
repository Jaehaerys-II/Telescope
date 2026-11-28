import os
import sys
from flask import Flask, jsonify
from flask_cors import CORS
from datetime import datetime
from pathlib import Path

# Ensure project root is in sys.path when running Controller/Main_AI.py directly
project_root = str(Path(__file__).resolve().parent.parent)
if project_root not in sys.path:
    sys.path.insert(0, project_root)

from Controller.Finance import Finance
from View.Dashboard import Dashboard
# from Controller.Income import Income
# from Controller.Expenses import Expenses
# from Controller.Saving import Saving
# from Controller.Investments import Investments
# from Controller.JobPosition import JobPosition
# from View.Dashboard import Dashboard


class Main_AI:
    def __init__(self):
        self.finance = Finance()
        # self.income_service = Income()
        # self.expenses_service = Expenses()
        # self.saving_service = Saving()
        # self.investments_service = Investments()
        # self.dashboard = Dashboard()
        self.running = True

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

    def run(self):
        # self.dashboard.display_header()
        while self.running:
            self.finance.main_menu()
            self.running = False
app = Flask(__name__)
CORS(app, origins=[origin.strip() for origin in os.environ.get(
    "CORS_ORIGINS", "http://localhost:5173"
).split(",") if origin.strip()])

@app.get("/greeting")
def greeting():
    return jsonify(message=Dashboard().greeting())

@app.get("/dashboard")
def dashboard():
    dashboard = Dashboard()
    return jsonify(
        app_name=dashboard.app_name,
        app_tag=dashboard.app_tag,
        menu=[{"id": key, "label": value} for key, value in Finance.MENU_OPTIONS.items()],
    )

def main_ai():
    #app = Main_AI()
    #app.run()
    app.run(port=5001)

if __name__ == "__main__":
    main_ai()
