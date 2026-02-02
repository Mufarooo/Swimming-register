"""Application entrypoint.

This module ties together the login and menu UI and exposes a single
Application.run() entrypoint used by `main.py`.
"""

from login import Login
from menu import Menu


class Application:
    """Top-level application controller.

    The class provides a single static method `run` which performs the
    admin login and, on success, shows the interactive menu.
    """

    @staticmethod
    def run():
        """Start the application: prompt admin and open the menu on success.

        Returns nothing; the function drives interactive I/O.
        """
        if Login.admin_login():
            Menu.show_main_menu()
