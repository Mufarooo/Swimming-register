"""Persistence helpers for swimmer records.

This module exposes `SwimmerStore`, a thin layer around `JSONStorage`
that serializes `Swimmer` instances to simple dictionaries and performs
basic CRUD-like operations on the stored list.
"""

from swimmer import Swimmer
from json_storage import JSONStorage


class SwimmerStore:
    """High-level API for storing and retrieving swimmer data.

    The store reads/writes a list of dictionaries via `JSONStorage`.
    Methods accept/return plain Python dicts (not Swimmer objects) when
    interacting with storage, but `add_swimmer` accepts a `Swimmer`.
    """

    @staticmethod
    def get_swimmers():
        """Return all swimmers (list of dicts) from persistent storage."""
        return JSONStorage.load()

    @staticmethod
    def add_swimmer(swimmer):
        """Append a swimmer (Swimmer instance) to storage."""
        swimmers = JSONStorage.load()
        swimmers.append(swimmer.to_dict())
        JSONStorage.save(swimmers)

    @staticmethod
    def remove_swimmer(swimmer_id):
        """Remove swimmers whose id matches `swimmer_id` and save."""
        swimmers = [
            s for s in JSONStorage.load()
            if s["id"] != swimmer_id
        ]
        JSONStorage.save(swimmers)

    @staticmethod
    def find_swimmer(swimmer_id):
        """Return the swimmer dict with matching id or None if not found."""
        for swimmer in JSONStorage.load():
            if swimmer["id"] == swimmer_id:
                return swimmer
        return None
