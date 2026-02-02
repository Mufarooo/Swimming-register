"""Swimmer model.

Defines a concrete `Swimmer` which extends the abstract `Person`.
The model exposes a `to_dict()` method used by the store for
serialization.
"""

from person import Person


class Swimmer(Person):
    """Represents an individual swimmer.

    Attributes
    ----------
    swimmer_id: str
        Identifier for the swimmer (stored under the key "id").
    present: bool
        Flag indicating whether the swimmer is present.
    """

    def __init__(self, swimmer_id, name, present=True):
        super().__init__(name)
        self.swimmer_id = swimmer_id
        self.present = present

    def to_dict(self):
        """Return a JSON-serializable dict for this swimmer."""
        return {
            "id": self.swimmer_id,
            "name": self._name,
            "present": self.present
        }
