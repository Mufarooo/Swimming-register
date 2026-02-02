"""Counting utilities for swimmers.

Contains a small helper that counts how many stored swimmer records are
marked as present.
"""

from json_storage import JSONStorage


class SwimmerCounter:
    """Utility class to compute counts over stored swimmers."""

    @staticmethod
    def count_present():
        """Return the number of swimmers where the `present` flag is true."""
        return sum(1 for s in JSONStorage.load() if s["present"])
