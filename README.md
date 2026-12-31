# Student Performance Analyzer

A menu-driven Python application that stores student marks and reports performance.

## Problem
Tracking marks by hand makes it slow to find averages, ranks and students who need help.

## Features
- Add, search, update and delete students
- Input validation and clear error messages
- Data saved in JSON
- Ranking, pass/fail (35 in every subject) and subject statistics
- CSV export

## Structure
    main.py              menu
    analyzer/
      exceptions.py      custom exceptions
      models.py          Student class and validation
      storage.py         JSON read/write
      manager.py         add, search, update, delete
      analytics.py       Pandas/NumPy reports
    data/students.json   sample data

## Run
    pip install -r requirements.txt
    python main.py

## Concepts used
| Concept | Where |
|---|---|
| Collections (dict, tuple) | manager.py, models.py |
| Functions and OOP | all modules |
| Exception handling | exceptions.py, storage.py, main.py |
| File/JSON/CSV | storage.py, analytics.py |
| Modules and packages | analyzer/ |
| Validation | models.py |
| NumPy and Pandas | analytics.py |

## Sample output
![Report](screenshots/output_report.png)
![Validation](screenshots/output_validation.png)
