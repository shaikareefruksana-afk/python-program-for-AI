"""Custom exceptions."""


class ValidationError(Exception):
    """Invalid input data."""


class DuplicateStudentError(Exception):
    """Roll number already exists."""


class StudentNotFoundError(Exception):
    """Roll number does not exist."""


class StorageError(Exception):
    """Data file cannot be read or written."""
