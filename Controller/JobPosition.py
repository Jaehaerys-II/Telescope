from View.Dashboard import Dashboard  # Provide the menu interface.

class JobPosition:  # Store a job's current details and limited history.
    def __init__(self, company, title, pay, rate, start_date):  # Initialize a position.
        self.dashboard = Dashboard()  # Create its menu interface.
        self.company = company  # Record the employer.
        self.title = title  # Record the current title.
        self.pay = pay  # Record the current pay amount.
        self.rate = rate  # Record the pay rate description.
        self.start_date = start_date  # Record when the job began.
        self.end_date = None  # Leave the end date unset initially.
        self.history = {  # Seed history with the initial details.
            "Titles": [title],  # Track distinct titles added by the setter.
            "Pay Rates": [pay],  # Track distinct pay amounts added by the setter.
            "Promotions/raises": [start_date]  # Store the initial date in this history field.
        }

    def main_menu(self):  # Handle one selection from the placeholder menu.
        # options unfinished
        options = {  # Associate numeric choices with labels.
            1 : "Jobs",  # Jobs placeholder.
            2 : "Investments",  # Investments placeholder.
            3 : "Back",  # Return to the caller.
            4 : "Exit Application"  # Display the exit message.
        }
        try:  # Read and convert the menu response.
            command = int(self.dashboard.display_menu(options))  # Parse the selected number.
        except ValueError:  # Handle a non-integer response.
            print('invalid option')  # Report invalid input.
            return  # End this menu call.
        match command:  # Dispatch the selected number.
            case 1:  # Jobs placeholder.
                print('you selected jobs')  # jobs
                return  # End this menu call.
            case 2:  # Investments placeholder.
                print('you selected investments')  # investments
                return  # End this menu call.
            case 3:  # Back selection.
                print('you selected to go back')  # go back
                return  # Return to the caller.
            case 4:  # Exit selection.
                print("you left the app")  # Acknowledge the selection.
                return  # End this menu call.
            case _:  # Unrecognized number.
                print('invalid option')  # Report the unsupported choice.
                return  # End this menu call.

    def get_company(self):  # Expose the employer.
        return self.company  # Return the current employer.

    def set_company(self, company):  # Update the employer.
        self.company = company  # Replace the stored value.

    def get_title(self):  # Expose the job title.
        return self.title  # Return the current title.

    def set_title(self, title):  # Update the title and its history.
        self.title = title  # Replace the current title.
        if title not in self.history["Titles"]:  # Avoid duplicate history entries.
            self.history["Titles"].append(title)  # Remember this title.

    def get_pay(self):  # Expose the pay amount.
        return self.pay  # Return the current pay.

    def set_pay(self, pay):  # Update pay and its history.
        self.pay = pay  # Replace the current pay amount.
        if pay not in self.history["Pay Rates"]:  # Avoid duplicate history entries.
            self.history["Pay Rates"].append(pay)  # Remember this pay amount.

    def get_rate(self):  # Expose the pay rate description.
        return self.rate  # Return the current rate.

    def set_rate(self, rate):  # Update the pay rate description.
        self.rate = rate  # Replace the stored rate.

    def get_start_date(self):  # Expose the start date.
        return self.start_date  # Return the stored start date.

    def set_start_date(self, start_date):  # Update the start date.
        self.start_date = start_date  # Replace the stored date.

    def get_end_date(self):  # Expose the end date.
        return self.end_date  # Return the date, or None if unset.

    def set_end_date(self, end_date):  # Update the end date.
        self.end_date = end_date  # Replace the stored date.

    def display_history(self):  # Print each stored history category.
        print("Job History:")  # Introduce the output.
        for key in self.history:  # Visit categories in dictionary order.
            print(f"{key}: {self.history[key]}")  # Print the category and its entries.