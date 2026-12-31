from __future__ import annotations  # Defer evaluation of type annotations.
from datetime import datetime  # Make datetime available to this module.
from Controller.Income import Income  # Provide the income controller.
from Controller.Saving import Saving  # Provide the savings controller.
from Controller.Expenses import Expenses  # Provide the expenses controller.
from typing import List, Optional  # Make these typing helpers available.
from Controller.JobPosition import JobPosition  # Make the job model available.
from View.Dashboard import Dashboard  # Provide the menu interface.


class Finance:  # Coordinate the top-level finance menu and controllers.
    MENU_OPTIONS = {  # Share menu labels with the dashboard API.
        0: "Dashboard",  # Dashboard selection.
        1: "Income",  # Income selection.
        2: "Savings",  # Savings selection.
        3: "Expenses",  # Expenses selection.
        4: "Debt Management",  # Debt selection.
        5: "Planning",  # Planning selection.
        6: "Projecting",  # Projecting selection.
        7: "Investing"  # Investing selection.
    }

    def __init__(self):  # Create the controllers used by this instance.
        self.income = Income()  # Initialize income state.
        self.savings = Saving()  # Initialize savings state.
        self.expenses = Expenses()  # Initialize expense state.
        self.dashboard = Dashboard()  # Initialize the menu interface.
        self.jobs = []  # Store jobs added through the controller.

    def main_menu(self):  # Handle one top-level selection.
        command = self.dashboard.display_menu(self.MENU_OPTIONS)  # Read the displayed menu's response.
        match command:  # Compare the response against string choices.

            case '0':  # Dashboard placeholder.
                print('you selected dashboard')  # Acknowledge the selection.
                #self.dashboard.main_menu()
                return  # Finish this menu call.
            case '1':  # Income placeholder.
                print('you selected income')  # Acknowledge the selection.
                #self.income.main_menu() # income
                return  # Finish this menu call.
            case '2':  # Savings placeholder.
                print('you selected savings')  # Acknowledge the selection.
                #self.savings.main_menu() # savings
                return  # Finish this menu call.
            case '3':  # Expenses placeholder.
                print('you selected expenses')  # Acknowledge the selection.
                #self.expenses.main_menu() # expenses
                return  # Finish this menu call.
            case '4':  # Debt management placeholder.
                print('you selected debt management') # debt management
                return  # Finish this menu call.
            case '5':  # Planning placeholder.
                print('you selected planning') # planning
                return  # Finish this menu call.
            case '6':  # Projecting placeholder.
                print('you selected projecting')  # projecting
                return  # Finish this menu call.
            case '7':  # Investing placeholder.
                print('you selected investing')  # Acknowledge the selection.
                return  # Finish this menu call.
            case _:  # Anything not matching a listed string.
                print("Invalid command. Please try again.")  # Report an unsupported response.
