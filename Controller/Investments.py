from View.Dashboard import Dashboard  # Provide menu display and input.

class Investments:  # Hold investment-related state and menu actions.
    def __init__(self):  # Initialize a new investments controller.
        super().__init__()  # Initialize the parent class.
        self.investments_list = []  # Start with no recorded investments.
        self.dashboard = Dashboard()  # Create the menu interface.

    def main_menu(self):  # Display the placeholder investments menu once.
        # options unfinished
        options = {  # Map numeric selections to displayed labels.
            1: "Jobs",  # Placeholder jobs choice.
            2: "Investments",  # Placeholder investments choice.
            3: "Back",  # Return to the caller.
            4: "Exit Application"  # Display the exit message.
        }
        try:  # Convert the user's selection to a number.
            command = int(self.dashboard.display_menu(options))  # Show choices and read input.
        except ValueError:  # Reject input that is not an integer.
            print('invalid option')  # Inform the user of the invalid input.
            return  # Stop handling this menu.
        match command:  # Select the action for the entered number.
            case 1:  # Jobs placeholder.
                print('you selected jobs')  # jobs
                return  # Return without opening a submenu.
            case 2:  # Investments placeholder.
                print('you selected investments')  # investments
                return  # Return without opening a submenu.
            case 3:  # Back choice.
                print('you selected to go back')  # go back
                return  # Return to the caller.
            case 4:  # Exit choice.
                print("you left the app")  # Acknowledge the selection.
                return  # End this menu call.
            case _:  # Any other numeric selection.
                print('invalid option')  # Inform the user that it is unsupported.
                return  # End this menu call.