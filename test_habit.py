from habit import Habit
from datetime import datetime
from tracker import HabitTracker
import pytest

from analytics import (
    get_all_habits,
    get_habits_by_periodicity,
    get_most_completed_habit,
    get_longest_streak_habit,
    get_longest_streak_for_habit,
)

@pytest.fixture(autouse=True)
def use_temporary_directory(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

def test_mark_done_adds_completion_date():
    habit = Habit("Reading", "daily")

    habit.mark_done()

    assert len(habit.completed_dates) == 1

def test_new_habit_has_zero_completions():
    habit = Habit("Gym", "daily")

    assert len(habit.completed_dates) == 0

def test_mark_done_twice_same_day():
    habit = Habit("Reading", "daily")

    habit.mark_done()
    habit.mark_done()

    assert len(habit.completed_dates) == 1

def test_daily_streak():
    habit = Habit("Reading", "daily")

    habit.completed_dates = [
        datetime(2026, 6, 18),
        datetime(2026, 6, 19),
        datetime(2026, 6, 20),
    ]

    assert habit.get_streak() == 3

def test_weekly_streak():
    habit = Habit("Cleaning", "weekly")

    habit.completed_dates = [
        datetime(2026, 6, 18),
        datetime(2026, 6, 25),
        datetime(2026, 7, 2),
        datetime(2026, 7, 9),
    ]

    assert habit.get_streak() == 4

def test_add_habit():
    tracker = HabitTracker()

    habit = Habit("Reading", "daily")

    tracker.add_habit(habit)

    assert len(tracker.habits) == 1

def test_add_duplicate_habit():
    tracker = HabitTracker()

    habit1 = Habit("Reading", "daily")
    habit2 = Habit("Reading", "daily")

    tracker.add_habit(habit1)
    tracker.add_habit(habit2)

    assert len(tracker.habits) == 1

def test_find_habit():
    tracker = HabitTracker()

    habit = Habit("Reading", "daily")
    tracker.add_habit(habit)

    found = tracker.find_habit("Reading")

    assert found == habit

def test_remove_habit():
    tracker = HabitTracker()

    habit = Habit("Reading", "daily")
    tracker.add_habit(habit)

    tracker.remove_habit("Reading")

    assert len(tracker.habits) == 0

def test_to_dict_and_from_dict():
    habit = Habit("Reading", "daily")
    habit.mark_done()

    data = habit.to_dict()
    loaded_habit = Habit.from_dict(data)

    assert loaded_habit.name == "Reading"
    assert loaded_habit.periodicity == "daily"
    assert len(loaded_habit.completed_dates) == 1

def test_get_all_habits():
    habits = [
        Habit("Reading", "daily"),
        Habit("Gym", "daily"),
    ]

    result = get_all_habits(habits)

    assert len(result) == 2

def test_get_habits_by_periodicity():
    habits = [
        Habit("Reading", "daily"),
        Habit("Cleaning", "weekly"),
    ]
    result = get_habits_by_periodicity(habits, "daily")

    assert len(result) == 1
    assert result[0].name == "Reading"

def test_get_most_completed_habit():
    habit1 = Habit("Reading", "daily")
    habit2 = Habit("Gym", "daily")

    habit1.completed_dates = [
        datetime(2026, 6, 1),
        datetime(2026, 6, 2),
    ]

    habit2.completed_dates = [
        datetime(2026, 6, 1),
    ]

    result = get_most_completed_habit([habit1, habit2])

    assert result.name == "Reading"

def test_get_longest_streak_habit():
    habit1 = Habit("Reading", "daily")
    habit2 = Habit("Python", "daily")

    habit1.completed_dates = [
        datetime(2026, 6, 1),
        datetime(2026, 6, 2),
    ]

    habit2.completed_dates = [
        datetime(2026, 6, 1),
        datetime(2026, 6, 2),
        datetime(2026, 6, 3),
    ]

    result = get_longest_streak_habit([habit1, habit2])

    assert result.name == "Python"

def test_get_longest_streak_for_habit():
    habit = Habit("Reading", "daily")

    habit.completed_dates = [
        datetime(2026, 6, 1),
        datetime(2026, 6, 2),
        datetime(2026, 6, 3),
    ]

    result = get_longest_streak_for_habit(habit)

    assert result == 3

def test_edit_habit():
    tracker = HabitTracker()

    habit = Habit("Reading", "daily")
    tracker.add_habit(habit)

    tracker.edit_habit(
        "Reading",
        "Books",
        "weekly"
    )

    edited_habit = tracker.find_habit("Books")

    assert edited_habit is not None
    assert edited_habit.name == "Books"
    assert edited_habit.periodicity == "weekly"

def test_weekly_streak_different_days_of_week():
    habit = Habit("Cleaning", "weekly")

    habit.completed_dates = [
        datetime(2026, 6, 1),
        datetime(2026, 6, 9),
        datetime(2026, 6, 17),
        datetime(2026, 6, 25),
    ]

    assert habit.get_streak() == 4

def test_predefined_habits_sample_data():
    tracker = HabitTracker()

    tracker.create_default_habits()
    tracker.create_sample_data()

    expected_streaks = {
        "Reading": 5,
        "Python": 4,
        "Gym": 1,
        "Meditation": 4,
        "Cleaning": 4,
    }

    assert len(tracker.habits) == 5

    for name, expected_streak in expected_streaks.items():
        habit = tracker.find_habit(name)

        assert habit is not None
        assert habit.get_streak() == expected_streak

        weeks = {
            completed_date.isocalendar().week
            for completed_date in habit.completed_dates
        }

        assert len(weeks) == 4