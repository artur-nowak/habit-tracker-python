from datetime import datetime
import json
from habit import Habit
from analytics import (
    get_habits_by_periodicity,
    get_most_completed_habit,
    get_longest_streak_habit,
    get_longest_streak_for_habit
)

class HabitTracker:
    """Manage habits, persistence and analytics."""
    def __init__(self):
        """Initialize the tracker with an empty habit list."""
        self.habits = []

    def add_habit(self, habit):
        """Add a new habit to the tracker."""
        existing_habit = self.find_habit(habit.name)

        if existing_habit:
            print(f"{habit.name} already exists!")
        else:
            self.habits.append(habit)
            self.save_to_file()
            print(f"Habit {habit.name} added!")

    def show_all(self):
        """Display all tracked habits."""
        if not self.habits:
            print("No habits found!")
        else:
            for habit in self.habits:
                print(habit)

    def show_habits_by_periodicity(self, periodicity):
        """Display habits with the selected periodicity."""
        habits = get_habits_by_periodicity(self.habits, periodicity)

        if not habits:
            print(f"No {periodicity} habits found!")
        else:
            for habit in habits:
                print(habit)

    def show_most_completed_habits(self):
        """Display the habit with the most completions."""
        most_completed = get_most_completed_habit(self.habits)

        if not most_completed:
            print("No habits found!")
            return

        print(
            f"Most completed habits: "
            f"{most_completed.name}  "
            f"({len(most_completed.completed_dates)} times)"
        )

    def show_longest_streak_all(self):
        """Display the longest streak among all habits."""
        best_habit = get_longest_streak_habit(self.habits)

        if not best_habit:
            print("No habits found!")
            return

        print(
            f"Longest streak: "
            f"{best_habit.name} - "
            f"{best_habit.get_streak()} periods"
        )

    def show_longest_streak_for_habit(self, name):
        """Display the longest streak for a specific habit."""
        habit = self.find_habit(name)

        if habit:
            print(
                f"{habit.name} longest streak: "
                f"{get_longest_streak_for_habit(habit)} periods"
            )
        else:
            print(f"Habit {name} not found!")

    def find_habit(self, name):
        """Find and return a habit by name."""
        for habit in self.habits:
            if habit.name == name:
                return habit
        return None

    def edit_habit(self, name, new_name, new_periodicity):
        """Edit the name and periodicity of an existing habit."""
        habit = self.find_habit(name)

        if not habit:
            print(f"Habit {name} not found!")
            return False

        habit.name = new_name
        habit.periodicity = new_periodicity

        self.save_to_file()
        print(f"Habit {name} updated!")
        return True

    def mark_habit_done(self, name):
        """Mark a habit as completed."""
        habit = self.find_habit(name)

        if habit:
            was_marked = habit.mark_done()

            if was_marked:
                self.save_to_file()
                print(f"{name} marked as done!")

        else:
            print(f"Habit {name} not found!")

    def remove_habit(self, name):
        """Remove a habit from the tracker."""
        habit = self.find_habit(name)

        if habit:
            self.habits.remove(habit)
            self.save_to_file()
            print(f"{name} removed!")
        else:
            print(f"Habit {name} not found!")

    def show_completed_habits(self):
        """Display all habits that have at least one completion."""
        found = False

        for habit in self.habits:
            if habit.completed_dates:
                print(habit)
                found = True

        if not found:
            print("No completed habits yet!")

    def save_to_file(self):
        """Save all habits to a JSON file."""
        data = []

        for habit in self.habits:
            data.append(habit.to_dict())

        with open("habits.json", "w") as file:
            json.dump(data, file, indent=4)

        print("Habits saved!")

    def load_from_file(self):
        """Load habits from a JSON file."""
        try:
            with open("habits.json", "r") as file:
                data = json.load(file)

            self.habits = [
                Habit.from_dict(habit_data)
                for habit_data in data
            ]

            print("Habits loaded!")

        except FileNotFoundError:
            print("No saved habits found")

    def create_default_habits(self):
        """Create predefined habits for first use."""
        if self.habits:
            return

        default_habits = [
            Habit("Reading", "daily"),
            Habit("Python", "daily"),
            Habit("Gym", "daily"),
            Habit("Meditation", "daily"),
            Habit("Cleaning", "weekly"),
        ]
        for habit in default_habits:
            habit.created_at = datetime(2026, 6, 1)

        self.habits.extend(default_habits)
        self.save_to_file()
        print("Default habits created!")

    def create_sample_data(self):
        """Create example completion data for testing."""
        sample_data = {
            "Reading": [
                datetime(2026, 6, 1),
                datetime(2026, 6, 2),
                datetime(2026, 6, 3),
                datetime(2026, 6, 4),
                datetime(2026, 6, 5),
                datetime(2026, 6, 8),
                datetime(2026, 6, 9),
                datetime(2026, 6, 10),
                datetime(2026, 6, 15),
                datetime(2026, 6, 16),
                datetime(2026, 6, 22),
                datetime(2026, 6, 23),
                datetime(2026, 6, 24),
            ],
            "Python": [
                datetime(2026, 6, 1),
                datetime(2026, 6, 2),
                datetime(2026, 6, 8),
                datetime(2026, 6, 9),
                datetime(2026, 6, 10),
                datetime(2026, 6, 11),
                datetime(2026, 6, 15),
                datetime(2026, 6, 16),
                datetime(2026, 6, 17),
                datetime(2026, 6, 18),
                datetime(2026, 6, 22),
                datetime(2026, 6, 23),
            ],
            "Gym": [
                datetime(2026, 6, 1),
                datetime(2026, 6, 3),
                datetime(2026, 6, 5),
                datetime(2026, 6, 8),
                datetime(2026, 6, 10),
                datetime(2026, 6, 12),
                datetime(2026, 6, 15),
                datetime(2026, 6, 17),
                datetime(2026, 6, 19),
                datetime(2026, 6, 22),
                datetime(2026, 6, 24),
                datetime(2026, 6, 26),
            ],
            "Meditation": [
                datetime(2026, 6, 1),
                datetime(2026, 6, 2),
                datetime(2026, 6, 3),
                datetime(2026, 6, 8),
                datetime(2026, 6, 9),
                datetime(2026, 6, 15),
                datetime(2026, 6, 16),
                datetime(2026, 6, 17),
                datetime(2026, 6, 22),
                datetime(2026, 6, 23),
                datetime(2026, 6, 24),
                datetime(2026, 6, 25),
            ],
            "Cleaning": [
                datetime(2026, 6, 1),
                datetime(2026, 6, 8),
                datetime(2026, 6, 15),
                datetime(2026, 6, 22),
            ],
        }

        for habit_name, completed_dates in sample_data.items():
            habit = self.find_habit(habit_name)

            if habit:
                habit.completed_dates = completed_dates

        self.save_to_file()