"""JSON file handling."""
import json
from pathlib import Path

from .exceptions import StorageError, ValidationError
from .models import Student


class JsonStorage:
    def __init__(self, path):
        self.path = Path(path)

    def load(self):
        """Return {roll_no: Student}. A missing file means no students yet."""
        if not self.path.exists():
            return {}
        try:
            records = json.loads(self.path.read_text(encoding="utf-8"))
            students = [Student(**record) for record in records]
        except (OSError, ValueError, TypeError, ValidationError) as error:
            raise StorageError(f"Cannot read {self.path}: {error}") from error
        return {s.roll_no: s for s in students}

    def save(self, students):
        try:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            temp = self.path.with_suffix(".tmp")
            data = [s.to_dict() for s in students.values()]
            temp.write_text(json.dumps(data, indent=2), encoding="utf-8")
            temp.replace(self.path)  # avoids a half-written data file
        except OSError as error:
            raise StorageError(f"Cannot save {self.path}: {error}") from error
