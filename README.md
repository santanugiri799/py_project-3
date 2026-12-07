# Student Data Organizer

A menu-driven command-line application written in Python for managing student records. The program lets a user add student details, view all saved students, update an existing record, delete a record, and view the unique subjects offered across all students.

This project is designed as a beginner-friendly Python practice project and demonstrates core programming concepts through a practical CRUD-style workflow.

## Features

- **Add students** — save a student's ID, name, age, grade, date of birth, and subjects.
- **Display all students** — print every student record currently held by the program.
- **Update student information** — find a student by ID and replace their details.
- **Delete students** — remove a student record using its ID.
- **List subjects offered** — collect and display unique subjects across all student records.
- **Interactive menu** — keep using the application until the user selects Exit.
- **Basic status messages** — show success, not-found, empty-list, and invalid-menu-choice messages.

## Application Preview

The screenshots below show the application being used in the terminal: adding a student, viewing the record, updating it, listing subjects, deleting the student, and handling the empty-subjects state.

### Student record workflow

![Student Data Organizer workflow](Output1.png)

### Update, delete, and subjects workflow

![Student Data Organizer update, delete, and subjects output](Output2.png)

## Requirements

- Python 3.8 or later recommended
- A terminal or command prompt
- No third-party Python packages are required

## Project Structure

```text
student-data-organizer/
├── README.md
└── screenshots/
    ├── student-data-organizer-workflow.webp
    └── student-data-organizer-update-delete-subjects.webp
```

Save the Python source code in a file named `student_data_organizer.py` in the project root.

## Getting Started

### 1. Clone the repository

```bash
git clone <your-repository-url>
```

### 2. Move into the project directory

```bash
cd student-data-organizer
```

### 3. Run the application

```bash
python student_data_organizer.py
```

If your system uses `python3` to run Python 3, use:

```bash
python3 student_data_organizer.py
```

## How to Use

When the program starts, it displays this menu:

```text
Welcome to the Student Data Organizer!

Select an option:
1. Add Student
2. Display All Students
3. Update Student Information
4. Delete Student
5. Display Subjects Offered
6. Exit
```

Enter the number for the action you want to perform.

| Option | Action | Description |
|---|---|---|
| 1 | Add Student | Enter a new student's details and subjects. |
| 2 | Display All Students | View all student records in the current session. |
| 3 | Update Student Information | Enter a student ID and provide replacement details. |
| 4 | Delete Student | Enter a student ID to remove that record. |
| 5 | Display Subjects Offered | View the distinct subjects found in student records. |
| 6 | Exit | End the application. |

### Example student input

```text
Student ID: 101
Name: Alice
Age: 20
Grade: A+
Date of Birth (YYYY-MM-DD): 2000-10-20
Subjects (comma-separated): C, JAVA, Python
```

For subjects, separate each value with a comma. For example:

```text
C, JAVA, Python
```

## Concepts Demonstrated

This project brings together several fundamental Python concepts:

- **Lists** — `students` stores all student dictionaries.
- **Dictionaries** — each student is represented by key-value pairs such as `id`, `name`, `age`, `grade`, `dob`, and `subjects`.
- **Functions** — each menu action is separated into a dedicated function.
- **Loops** — `while True` keeps the menu running; `for` loops search and iterate through records.
- **Conditional statements** — `if`, `elif`, and `else` select actions and handle different cases.
- **User input** — `input()` collects information from the terminal.
- **Type conversion** — `int()` converts the age input to an integer.
- **String methods** — `split()` separates comma-delimited subjects, `strip()` removes surrounding whitespace when collecting subjects, and `join()` formats them for display.
- **CRUD operations** — create, read, update, and delete student records.

## Data Model

Each student is stored as a Python dictionary with the following structure:

```python
{
    "id": "101",
    "name": "Alice",
    "age": 20,
    "grade": "A+",
    "dob": "2000-10-20",
    "subjects": ["C", "JAVA", "Python"]
}
```

The collection is held in memory:

```python
students = []
```

## Current Limitations

This version is intentionally small and uses an in-memory list. Keep these behaviours in mind:

- **No permanent storage:** records are lost when the program exits.
- **No input validation:** invalid ages or incorrectly formatted dates may cause errors or be accepted as entered.
- **No duplicate-ID check:** the current implementation can accept more than one student with the same ID.
- **Exact ID matching:** IDs are compared as strings, so the entered ID must match the stored value.
- **Subject formatting:** subjects are split on commas. Leading or trailing spaces may remain in the stored values when adding or updating a student. The subject-list feature strips whitespace while collecting unique subjects.
- **No automated tests:** the project currently has no test suite.

## Possible Improvements

Ideas for future versions:

1. Validate age and date-of-birth input.
2. Trim subject names and normalize their casing.
3. Prevent duplicate student IDs.
4. Add JSON, CSV, or SQLite storage so records persist between runs.
5. Add confirmation before deleting a student.
6. Add search by student ID or name.
7. Add automated unit tests for each operation.
8. Improve error handling for invalid input.

## Learning Outcome

By completing this project, a learner can practise organizing Python code into functions, managing collections of dictionaries, processing user input, iterating over nested data, and implementing a simple menu-based record management system.

## License

No license has been specified for this project. Add a `LICENSE` file and select a license before distributing or reusing the project publicly.
