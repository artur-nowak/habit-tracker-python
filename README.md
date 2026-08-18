# Habit Tracker App

## Description

Habit Tracker is a Python command-line application that allows users to create, edit, manage, track, and analyse habits.

The application supports daily and weekly habits, tracks completion dates, calculates streaks according to the habit's periodicity, stores data in a JSON file, and provides habit analytics through a command-line interface (CLI).

This project was developed as part of the IU International University course **Object Oriented and Functional Programming with Python**.

---

## Features

- Create daily and weekly habits
- Edit existing habits
- Remove habits
- Mark habits as completed
- Display all habits
- Show completed habits
- Filter habits by periodicity
- Calculate streaks for daily and weekly habits
- Show the longest streak among all habits
- Show the longest streak for a specific habit
- Find the most completed habit
- Store habit data in JSON format
- Load saved habit data automatically
- Analyse habits using functional programming techniques
- Provide five predefined habits
- Provide four weeks of sample tracking data
- Unit tests implemented with pytest

---

## Predefined Habits

The application includes five predefined habits:

- Reading - daily
- Python - daily
- Gym - daily
- Meditation - daily
- Cleaning - weekly

Each predefined habit contains four weeks of example tracking data that can be used to test and validate the streak calculations.

---

## Project Structure

```text
habit.py                - Habit class and streak calculation
tracker.py              - HabitTracker class and application management
analytics.py            - Functional analytics functions
main.py                 - Command-line interface
test_habit.py           - Unit tests
habits.json             - Stored and predefined habit data
README.md               - Project documentation
.gitignore              - Files excluded from Git
HabitTracker_UML.png    - UML diagram
HabitTracker_UML.drawio - Editable UML source file
```

---

## Requirements

* Python 3.7 or newer
* pytest for running the unit tests

Install pytest:

```bash
pip install pytest
```

---

## Running the Application

Open a terminal in the project directory and run:

```bash
python main.py
```
The application automatically loads existing habit data from habits.json.
If no habits are available, the application creates the predefined habits and example tracking data.

---

## Menu Options

1. Add habit
2. Show all habits
3. Mark habit as done
4. Remove habit
5. Show completed habits
6. Show habits by periodicity
7. Show longest streak
8. Show habit streak
9. Show most completed habits
10. Edit habit
11. Exit

---

## Running Tests

Run all tests:

```bash
pytest
```

The project currently contains 18 unit tests.

The test suite covers:

- Habit creation
- Habit editing
- Habit deletion
- Habit completion
- Duplicate completion prevention
- Daily streak calculation
- Weekly streak calculation
- Weekly streaks completed on different days of consecutive weeks
- JSON serialization and loading
- Habit searching
- Analytics functions
- Five predefined habits
- Four weeks of sample tracking data

Tests that create or modify habit data use a temporary test directory so that the real habits.json file is not modified.

---

## Data Storage

Habit data is stored in the file:

```text
habits.json
```

The application automatically loads saved habits when started and saves changes after modifications.
The project uses JSON persistence and Python's built-in json module.
---
## Analytics
The analytics module provides functions to:
- Return all currently tracked habits
- Return habits with the same periodicity
- Find the habit with the longest streak
- Return the longest streak for a specific habit

An additional function identifies the habit with the highest number of completed tasks.

---

## Screenshots

### Main Menu

![Main Menu](screenshots/main_menu.png)

### Predefined Habits and Streak Results

![Habit Results](screenshots/show_all_habits.png)

### Unit Tests

![Pytest Results](screenshots/pytest_18_passed.png)

## Author

Artur Nowak

IU International University of Applied Sciences

Applied Artificial Intelligence
