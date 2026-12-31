"""Add, search, update and delete students."""
from .exceptions import DuplicateStudentError, StudentNotFoundError
from .models import Student


class StudentManager:
    def __init__(self, storage):
        self.storage = storage
        self.students = storage.load()  # dictionary keyed by roll number

    def add(self, roll_no, name, marks):
        student = Student(roll_no, name, marks)
        if student.roll_no in self.students:
            raise DuplicateStudentError(f"Roll number {student.roll_no} already exists.")
        self.students[student.roll_no] = student
        self.storage.save(self.students)
        return student

    def find(self, roll_no):
        key = str(roll_no).strip().upper()
        if key not in self.students:
            raise StudentNotFoundError(f"No student with roll number {key}.")
        return self.students[key]

    def update_marks(self, roll_no, marks):
        old = self.find(roll_no)
        updated = Student(old.roll_no, old.name, marks)  # validates again
        self.students[old.roll_no] = updated
        self.storage.save(self.students)
        return updated

    def delete(self, roll_no):
        student = self.find(roll_no)
        del self.students[student.roll_no]
        self.storage.save(self.students)
        return student
