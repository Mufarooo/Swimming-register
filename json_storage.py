"""Small JSON-backed storage helper.

JSONStorage provides two static helpers: `load()` returns a Python
list parsed from a JSON file (or an empty list if the file is missing
or invalid) and `save(data)` writes the given object back to disk.
This is intentionally simple for teaching/demo purposes.
"""

import json


class JSONStorage:
    FILE = "swimmers.json"

    @staticmethod
    def load():
        """Load and return the JSON data from FILE, or [] on error."""
        try:
            with open(JSONStorage.FILE, "r") as f:
                return json.load(f)
        except:
            return []

    @staticmethod
    def save(data):
        """Serialize `data` as JSON and write it to FILE."""
        with open(JSONStorage.FILE, "w") as f:
            json.dump(data, f, indent=4)
