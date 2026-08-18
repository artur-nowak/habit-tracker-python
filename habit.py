from datetime import datetime, timedelta

class Habit:
    """Represents a habit that can be tracked daily or weekly."""

    def __init__(self, name: str, periodicity: str ):
        """Create a new habit."""
        self.name = name
        self.periodicity = periodicity
        self.created_at = datetime.now()
        self.completed_dates = []

    def mark_done(self):
        """Mark the habit as completed for today."""
        today = datetime.now().date()

        for completed_date in self.completed_dates:
            if completed_date.date() == today:
                print(f"{self.name} is already completed today.")
                return False

        self.completed_dates.append(datetime.now())
        return True

    def get_streak(self):
        """Return the longest streak of completed periods."""
        if not self.completed_dates:
            return 0

        if self.periodicity == "daily":
            completed_periods = sorted({
                completed_date.date()
                for completed_date in self.completed_dates
            })

            expected_difference = 1

        elif self.periodicity == "weekly":
            completed_periods = sorted({
                completed_date.date()
                - timedelta(days=completed_date.date().weekday())
                for completed_date in self.completed_dates
            })

            expected_difference = 7

        else:
            return 0

        longest_streak = 1
        current_streak = 1

        for i in range(1, len(completed_periods)):
            difference = completed_periods[i] - completed_periods[i - 1]

            if difference.days == expected_difference:
                current_streak += 1
            else:
                current_streak = 1

            if current_streak > longest_streak:
                longest_streak = current_streak

        return longest_streak

    def to_dict(self):
        """Convert the habit into a dictionary for JSON storage."""
        return {
            "name": self.name,
            "periodicity": self.periodicity,
            "created_at": self.created_at.isoformat(),
            "completed_dates": [
                date.isoformat() for date in self.completed_dates
            ]
        }

    @classmethod
    def from_dict(cls, data):
        """Create a Habit object from dictionary data."""
        habit = cls(
            data["name"],
            data["periodicity"]
        )

        habit.created_at = datetime.fromisoformat(data["created_at"])

        habit.completed_dates = [
            datetime.fromisoformat(date)
            for date in data["completed_dates"]
        ]

        return habit

    def __str__(self):
        """Return a readable string representation of the habit."""
        return (
            f"{self.name} - {self.periodicity} - "
            f"completed {len(self.completed_dates)} times - "
            f"longest streak: {self.get_streak()}"
        )