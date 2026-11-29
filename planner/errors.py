"""
The app's own errors, in one place.

Owner: Hugo (Check and save)

data_loader.py raises DataError and storage.py raises StorageError;
main.py catches both. They live here so neither layer owns them.
"""


class DataError(Exception):
    """A curriculum file is missing, unreadable or in the wrong shape."""


class StorageError(Exception):
    """The plan file could not be written or read."""
