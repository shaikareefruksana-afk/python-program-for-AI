"""Student model with validation."""
from .exceptions import ValidationError

SUBJECTS = ("python", "maths", "statistics")  # tuple: fixed collection


class Student:
    def __init__(self, roll_no, name, marks):
        self.roll_no = self._validate_roll(roll_no)
        self.name = self._validate_name(name)
        self.marks = self._validate_marks(marks)

    @staticmethod
    def _validate_roll(roll_no):
        roll_no = str(roll_no).strip().upper()
        if not roll_no.isalnum():
            raise ValidationError("Roll number must contain only letters and digits.")
        return roll_no

    @staticmethod
    def _validate_name(name):
        name = " ".join(str(name).split())
        if not name or not all(c.isalpha() or c in " ." for c in name):
            raise ValidationError("Name must contain only letters, spaces and dots.")
        return name

    @staticmethod
    def _validate_marks(marks):
        if not isinstance(marks, dict) or set(marks) != set(SUBJECTS):
            raise ValidationError(f"Marks are required for: {', '.join(SUBJECTS)}")
        clean = {}
        for subject in SUBJECTS:
            try:
                score = float(marks[subject])
            except (TypeError, ValueError):
                raise ValidationError(f"{subject} marks must be a number.") from None
            if not 0 <= score <= 100:
                raise ValidationError(f"{subject} marks must be between 0 and 100.")
            clean[subject] = score
        return clean

    def to_dict(self):
        return {"roll_no": self.roll_no, "name": self.name, "marks": self.marks}

    def __str__(self):
        marks = ", ".join(f"{s}: {m:g}" for s, m in self.marks.items())
        return f"{self.roll_no} | {self.name} | {marks}"
