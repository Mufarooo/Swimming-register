"""Interactive menu for the swimmer registry.

This module contains the `Menu` class responsible for the CLI used in
the small demo application. It reads user input and delegates to the
store and counter utilities.
"""

from swimmer import Swimmer
from store import SwimmerStore
from counter import SwimmerCounter


class Menu:
    """Command-line menu controller.

    The `show_main_menu` static method runs a loop that prompts the user
    for actions such as adding, viewing, finding and removing swimmers.
    """

    @staticmethod
    def show_main_menu():
        """Run the interactive menu loop until the user chooses to exit."""
        while True:
            print("\n1. Add Swimmer")
            print("2. View Swimmers")
            print("3. Find Swimmer")
            print("4. Remove Swimmer")
            print("5. Count Present Swimmers")
            print("6. Exit")

            choice = input("Choose option: ")

            if choice == "1":
                sid = input("Swimmer ID: ")
                name = input("Swimmer Name: ")
                SwimmerStore.add_swimmer(Swimmer(sid, name))

            elif choice == "2":
                for swimmer in SwimmerStore.get_swimmers():
                    print(swimmer)

            elif choice == "3":
                print(
                    SwimmerStore.find_swimmer(
                        input("Swimmer ID: ")
                    )
                )

            elif choice == "4":
                SwimmerStore.remove_swimmer(
                    input("Swimmer ID: ")
                )

            elif choice == "5":
                print(
                    "Present swimmers:",
                    SwimmerCounter.count_present()
                )

            elif choice == "6":
                break
