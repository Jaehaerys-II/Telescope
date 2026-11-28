from View.Dashboard import Dashboard

class Investments:
    def __init__(self):
        super().__init__()
        self.investments_list = []
        self.dashboard = Dashboard()

    def main_menu(self):
        # options unfinished
        options = {
            1: "Jobs",
            2: "Investments",
            3: "Back",
            4: "Exit Application"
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