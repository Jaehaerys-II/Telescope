from __future__ import annotations
from datetime import datetime
from Controller.Income import Income
from Controller.Saving import Saving
from Controller.Expenses import Expenses
from typing import List, Optional
from Controller.JobPosition import JobPosition
from View.Dashboard import Dashboard


class Finance:
    MENU_OPTIONS = {
        0: "Dashboard",
        1: "Income",
        2: "Savings",
        3: "Expenses",
        4: "Debt Management",
        5: "Planning",
        6: "Projecting"
    }

    def __init__(self):
        self.income = Income()
        self.savings = Saving()
        self.expenses = Expenses()
        self.dashboard = Dashboard()

    def main_menu(self):
        command = self.dashboard.display_menu(self.MENU_OPTIONS)
        match command:

            case '0':
                print('you selected dashboard')
                #self.dashboard.main_menu()
                return
            case '1':
                print('you selected income')
                #self.income.main_menu() # income
                return
            case '2':
                print('you selected savings')
                #self.savings.main_menu() # savings
                return
            case '3':
                print('you selected expenses')
                #self.expenses.main_menu() # expenses
                return
            case '4':
                print('you selected debt management') # debt management
                return
            case '5':
                print('you selected planning') # planning
                return
            case '6':
                print('you selected projecting')  # projecting
                return
            case _:
                print("Invalid command. Please try again.")
