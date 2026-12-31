from __future__ import annotations  # Defer evaluation of type annotations.

from datetime import datetime  # Make datetime available to the module.
import math
from numbers import Real  # Make the real-number abstract type available.
from typing import TYPE_CHECKING  # Identify imports intended for type checkers.
from View.Dashboard import Dashboard  # Provide input and menu display.
from Controller.JobPosition import JobPosition  # Construct job positions.


if TYPE_CHECKING:  # Keep this additional import limited to type analysis.
    from Controller.JobPosition import JobPosition  # Expose the job type to checkers.

class Income:  # Handle income-related menus and job input.
    def __init__(self):  # Initialize the income controller.
        self.dashboard = Dashboard()  # Create its input and display interface.
        super().__init__()  # Initialize the parent class.

    def calculate_pay(self, job_position, payperiod_start, payperiod_end, hours_worked):
        if not isinstance(job_position, JobPosition):
            raise ValueError("A valid job position is required.")
        if not isinstance(payperiod_start, datetime) or not isinstance(payperiod_end, datetime):
            raise ValueError("Pay period dates must be datetime values.")
        try:
            reversed_period = payperiod_end < payperiod_start
        except TypeError as exc:
            raise ValueError("Pay period dates must use compatible time zones.") from exc
        if reversed_period:
            raise ValueError("Pay period end cannot precede its start.")
        rate = job_position.get_rate()
        if isinstance(rate, str) and rate.lower() == "hourly":
            rate = job_position.get_pay()
        for value in (hours_worked, rate):
            if isinstance(value, bool) or not isinstance(value, Real) or not math.isfinite(value) or value < 0:
                raise ValueError("Hours and hourly rate must be finite nonnegative numbers.")
        return hours_worked * rate

    def investments_menu(self):  # Handle one investment-menu selection.
        options = {  # Map selection numbers to labels.
            1 : "Returns",  # Returns placeholder.
            2 : "Show current investments",  # Current investments placeholder.
            3 : "View buy/sell history",  # Transaction history placeholder.
            4 : "Back",  # Return to the caller.
            5 : "Exit application"  # Display the exit message.
        }
        try:  # Read and convert the response.
            command = int(self.dashboard.display_menu(options))  # Parse the selected number.
        except:  # Treat any exception from display or conversion as invalid input.
            print('invalid option')  # Report the invalid selection.
            return  # End this menu call.
        match command:  # Dispatch the selected number.
            case 1:  # Returns placeholder.
                print("You selected Returns")  # View Returns
                return  # End this menu call.
            case 2:  # Current investments placeholder.
                print("You selected Current Investments")  # View Current Investments
                return  # End this menu call.
            case 3:  # Investment history placeholder.
                print('you selected Investment History')  # View Investment History
                return  # End this menu call.
            case 4:  # Back selection.
                print('you selected to go back')  # go back
                return  # Return to the caller.
            case 5:  # Exit selection.
                print("you left the app")  # Acknowledge the selection.
                return  # End this menu call.
            case _:  # Unrecognized number.
                print('invalid option')  # Report the unsupported choice.
                return  # End this menu call.


    def new_job(self):  # Collect fields needed to construct a job.
        company = self.dashboard.get_input("Enter company name: ")  # Read the employer.
        title = self.dashboard.get_input("Enter job title: ")  # Read the title.
        pay = float(self.dashboard.get_input("Enter pay: "))  # Read the numeric pay amount.
        rate = self.dashboard.get_input("Enter rate: ")  # Read the rate description.
        start_date = self.dashboard.get_input("Enter start date (YYYY-MM-DD): ")  # Read the date as text.
        return company, title, pay, rate, start_date  # Return the collected fields in constructor order.


    def jobs_menu(self):  # Handle one jobs-menu selection.
        # Sample jobs for testing
        sample_jobs = [  # Recreate example positions for the current-jobs view.
            JobPosition("Company A", "Software Engineer", 30, "Hourly", "2022-01-01"),  # First example.
            JobPosition("Company B", "Data Scientist", 25, "Hourly", "2022-02-01"),  # Second example.
            JobPosition("Company C", "Product Manager", 110000, "Salary", "2022-03-01")  # Third example.
        ]
        options = {  # Map selection numbers to labels.
            1 : "New Job",  # Collect a new job.
            2 : "View Current Jobs",  # Display example jobs.
            3 : "View Job History",  # History placeholder.
            4 : "Back",  # Return to the caller.
            5 : "Exit Application"  # Display the exit message.
        }
        try:  # Read and convert the response.
            command = int(self.dashboard.display_menu(options))  # Parse the selected number.
        except:  # Treat any exception from display or conversion as invalid input.
            print('invalid option')  # Report the invalid selection.
            return  # End this menu call.
        match command:  # Dispatch the selected number.
            case 1:  # New job selection.
                company, title, pay, rate, start_date = self.new_job()  # Collect job fields.
                new_job = JobPosition(company, title, pay, rate, start_date)  # New Job
                return  # End the call without persisting the local job.
            case 2:  # Current jobs selection.
                # View Current Jobs
                for job in sample_jobs:  # Iterate over the example positions.
                    print(f"{job.company}, {job.title}")  # Display each employer and title.
                return  # End this menu call.
            case 3:  # History placeholder.
                print('you selected View Job History')  # View Job History
                return  # End this menu call.
            case 4:  # Back selection.
                print('you selected to go back')  # go back
                return  # Return to the caller.
            case 5:  # Exit selection.
                print("you left the app")  # Acknowledge the selection.
                return  # End this menu call.
            case _:  # Unrecognized number.
                print('invalid option')  # Report the unsupported choice.
                return  # End this menu call.


    def main_menu(self):  # Handle one income-menu selection.
        options = {  # Map selection numbers to labels.
            1 : "Jobs",  # Open the jobs menu.
            2 : "Investments",  # Open the investments menu.
            3 : "Back",  # Return to the caller.
            4 : "Exit Application"  # Display the exit message.
        }
        try:  # Read and convert the response.
            command = int(self.dashboard.display_menu(options))  # Parse the selected number.
        except ValueError:  # Reject a non-integer response.
            print('invalid option')  # Report the invalid selection.
            return  # End this menu call.
        match command:  # Dispatch the selected number.
            case 1:  # Jobs selection.
                self.jobs_menu()  # jobs
                return  # End this menu call after the submenu.
            case 2:  # Investments selection.
                self.investments_menu()  # investments
                return  # End this menu call after the submenu.
            case 3:  # Back selection.
                print('you selected to go back')  # go back
                return  # Return to the caller.
            case 4:  # Exit selection.
                print("you left the app")  # Acknowledge the selection.
                return  # End this menu call.
            case _:  # Unrecognized number.
                print('invalid option')  # Report the unsupported choice.
                return  # End this menu call.