from __future__ import annotations

from datetime import datetime
from numbers import Real
from typing import TYPE_CHECKING
from View.Dashboard import Dashboard
from Controller.JobPosition import JobPosition


if TYPE_CHECKING:
    from Controller.JobPosition import JobPosition

class Income:
    def __init__(self):
        self.dashboard = Dashboard()
        super().__init__()

    def investments_menu(self):
        options = {
            1 : "Returns",
            2 : "Show current investments",
            3 : "View buy/sell history",
            4 : "Back",
            5 : "Exit application"
        }
        try:
            command = int(self.dashboard.display_menu(options))
        except:
            print('invalid option')
            return
        match command:
            case 1:
                print("You selected Returns")  # View Returns
                return
            case 2:
                print("You selected Current Investments")  # View Current Investments
                return
            case 3:
                print('you selected Investment History')  # View Investment History
                return
            case 4:
                print('you selected to go back')  # go back
                return
            case 5:
                print("you left the app")
                return
            case _:
                print('invalid option')
                return


    def new_job(self):
        company = self.dashboard.get_input("Enter company name: ")
        title = self.dashboard.get_input("Enter job title: ")
        pay = int(self.dashboard.get_input("Enter pay: "))
        rate = self.dashboard.get_input("Enter rate: ")
        start_date = self.dashboard.get_input("Enter start date (YYYY-MM-DD): ")
        return company, title, pay, rate, start_date


    def jobs_menu(self):
        # Sample jobs for testing
        sample_jobs = [
            JobPosition("Company A", "Software Engineer", 30, "Hourly", "2022-01-01"),
            JobPosition("Company B", "Data Scientist", 25, "Hourly", "2022-02-01"),
            JobPosition("Company C", "Product Manager", 110000, "Salary", "2022-03-01")
        ]
        options = {
            1 : "New Job",
            2 : "View Current Jobs",
            3 : "View Job History",
            4 : "Back",
            5 : "Exit Application"
        }
        try:
            command = int(self.dashboard.display_menu(options))
        except:
            print('invalid option')
            return
        match command:
            case 1:
                company, title, pay, rate, start_date = self.new_job()
                new_job = JobPosition(company, title, pay, rate, start_date)  # New Job
                return
            case 2:
                # View Current Jobs
                for job in sample_jobs:
                    print(f"{job.company}, {job.title}")
                return
            case 3:
                print('you selected View Job History')  # View Job History
                return
            case 4:
                print('you selected to go back')  # go back
                return
            case 5:
                print("you left the app")
                return
            case _:
                print('invalid option')
                return


    def main_menu(self):
        options = {
            1 : "Jobs",
            2 : "Investments",
            3 : "Back",
            4 : "Exit Application"
        }
        try:
            command = int(self.dashboard.display_menu(options))
        except ValueError:
            print('invalid option')
            return
        match command:
            case 1:
                self.jobs_menu()  # jobs
                return
            case 2:
                self.investments_menu()  # investments
                return
            case 3:
                print('you selected to go back')  # go back
                return
            case 4:
                print("you left the app")
                return
            case _:
                print('invalid option')
                return