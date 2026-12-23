# Provide the console-based dashboard for the application.
class Dashboard:
    # Initialize the labels displayed in the dashboard header.
    def __init__(self):
        # Set the application name.
        self.app_name = "Telescope"
        # Set the application tagline.
        self.app_tag = "Long-Term Financial Goals"

    # Display and return a connection greeting.
    def greeting(self):
        # Prepare the connection message.
        message = "Python Connected"
        # Show the message to the user.
        self.show_message(message)
        # Return the same message to the caller.
        return message

    # Print the dashboard title and tagline.
    def display_header(self):
        # Separate the header from preceding console output.
        print("\n" + "=" * 40)
        # Print the configured application name.
        print(f"{self.app_name}")
        # Print the configured tagline.
        print(f"{self.app_tag}")

    # Present available commands and read the user's choice.
    def display_menu(self, options):
        # Visit each command key in the supplied options.
        for key in options:
            # Print the key alongside its description.
            print(f"  [{key}] {options[key]}")
        # Return the command entered by the user.
        return self.get_command()

    # Read a command, reporting a value error if one occurs.
    def get_command(self) -> int:
        # Attempt to read the command from standard input.
        try:
            # Return the user's input unchanged.
            return input("Enter command: ")
        # Handle a value error raised while reading input.
        except ValueError:
            # Inform the user that the input was invalid.
            print("Invalid input. Please enter a valid number.")
            # Return the error sentinel.
            return -1

    # Print a message with the dashboard's output prefix.
    def show_message(self, message: str):
        # Add spacing and the prefix before the message.
        print(f"\n>> {message}")

    # Request a text value using the supplied prompt.
    def get_input(self, prompt: str) -> str:
        # Return the user's response.
        return input(prompt)

