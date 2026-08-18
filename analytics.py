def get_all_habits(habits):
    """Return a list of all currently tracked habits."""
    return habits


def get_habits_by_periodicity(habits, periodicity):
    """Return all habits that match the given periodicity."""
    return list(
        filter(
            lambda habit: habit.periodicity == periodicity,
            habits
        )
    )


def get_most_completed_habit(habits):
    """Return the habit with the highest number of completions."""
    if not habits:
        return None

    return max(
        habits,
        key=lambda habit: len(habit.completed_dates)
    )


def get_longest_streak_habit(habits):
    """Return the habit with the longest streak."""
    if not habits:
        return None
    return max(
        habits,
        key=lambda habit: habit.get_streak()
    )


def get_longest_streak_for_habit(habit):
    """Return the longest streak for a given habit."""
    return habit.get_streak()