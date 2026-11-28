from View.Dashboard import Dashboard

class JobPosition:
    def __init__(self, company, title, pay, rate, start_date):
        self.dashboard = Dashboard()
        self.company = company
        self.title = title
        self.pay = pay
        self.rate = rate
        self.start_date = start_date
        self.end_date = None
        self.history = {
            "Titles": [title],
            "Pay Rates": [pay],
            "Promotions/raises": [start_date]
        }

    def main_menu(self):
        # options unfinished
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
                print('you selected jobs')  # jobs
                return
            case 2:
                print('you selected investments')  # investments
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

    def get_company(self):
        return self.company

    def set_company(self, company):
        self.company = company

    def get_title(self):
        return self.title

    def set_title(self, title):
        self.title = title
        if title not in self.history["Titles"]:
            self.history["Titles"].append(title)

    def get_pay(self):
        return self.pay

    def set_pay(self, pay):
        self.pay = pay
        if pay not in self.history["Pay Rates"]:
            self.history["Pay Rates"].append(pay)

    def get_rate(self):
        return self.rate

    def set_rate(self, rate):
        self.rate = rate

    def get_start_date(self):
        return self.start_date

    def set_start_date(self, start_date):
        self.start_date = start_date

    def get_end_date(self):
        return self.end_date

    def set_end_date(self, end_date):
        self.end_date = end_date

    def display_history(self):
        print("Job History:")
        for key in self.history:
            print(f"{key}: {self.history[key]}")