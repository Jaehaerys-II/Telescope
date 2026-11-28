class Dashboard:
    def __init__(self):
        self.app_name = "Telescope"
        self.app_tag = "Long-Term Financial Goals"

    def greeting(self):
        message = "Python Connected"
        self.show_message(message)
        return message

    def display_header(self):
        print("\n" + "=" * 40)
        print(f"{self.app_name}")
        print(f"{self.app_tag}")

    def display_menu(self, options):
        for key in options:
            print(f"  [{key}] {options[key]}")
        return self.get_command()

    def get_command(self) -> int:
        try:
            return input("Enter command: ")
        except ValueError:
            print("Invalid input. Please enter a valid number.")
            return -1

    def show_message(self, message: str):
        print(f"\n>> {message}")

    def get_input(self, prompt: str) -> str:
        return input(prompt)

