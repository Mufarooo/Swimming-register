"""Login helpers.

This module contains a very small Login helper used for the demo. It
uses a hard-coded admin/admin credential pair — suitable for exercises
but not for production.
"""


class Login:
    """Simple authentication helper.

    The class only exposes a static method `admin_login()` that prompts
    for credentials and returns True/False.
    """

    @staticmethod
    def admin_login():
        """Prompt the user for username/password and validate.

        Returns True when the pair is exactly "admin"/"admin".
        """
        print("=== Admin Login ===")
        username = input("Username: ")
        password = input("Password: ")

        return username == "admin" and password == "admin"
