"""Abstract base for person-like domain objects.

`Person` defines a minimal interface (an encapsulated _name attribute
and an abstract `to_dict` method) that concrete subclasses must
implement.
"""

from abc import ABC, abstractmethod


class Person(ABC):
    """Abstract person providing a protected name field."""

    def __init__(self, name):
        self._name = name

    @abstractmethod
    def to_dict(self):
        """Serialize object to a dict. Must be implemented by subclasses."""
        pass
