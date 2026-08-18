from tracker import HabitTracker
from habit import Habit

tracker = HabitTracker()
tracker.load_from_file()
if not tracker.habits:
    tracker.create_default_habits()
    tracker.create_sample_data()

while True:
    print("\n--- MENU ---")
    print("1. Add habit")
    print("2. Show all habits")
    print("3. Mark habit as done")
    print("4. Remove habit")
    print("5. Show completed habits")
    print("6. Show habits by periodicity")
    print("7. Show longest streak")
    print("8. Show habit streak")
    print("9. Show most completed habits")
    print("10. Edit habit")
    print("11. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        name = input("Enter habit name: ")
        while True:
            periodicity = input("Enter periodicity (daily/weekly): ").lower()
            if periodicity in ["daily", "weekly"]:
                break
            print("Invalid periodicity! Please enter daily or weekly")

        habit = Habit(name, periodicity)
        tracker.add_habit(habit)
    elif choice == "2":
        tracker.show_all()
    elif choice == "3":
        name = input("Enter habit name: ")
        tracker.mark_habit_done(name)
    elif choice == "4":
        name = input("Enter habit name: ")
        tracker.remove_habit(name)
    elif choice == "5":
        tracker.show_completed_habits()
    elif choice == "6":
        periodicity = input("Enter periodicity (daily/weekly): ").lower()
        tracker.show_habits_by_periodicity(periodicity)
    elif choice == "7":
        tracker.show_longest_streak_all()
    elif choice == "8":
        name = input("Enter habit name: ")
        tracker.show_longest_streak_for_habit(name)
    elif choice == "9":
        tracker.show_most_completed_habits()
    elif choice == "10":
        name = input("Enter habit name to edit: ")
        new_name = input("Enter new habit name: ")

        while True:
            new_periodicity = input(
                "Enter new periodicity (daily/weekly): "
            ).lower()

            if new_periodicity in ["daily", "weekly"]:
                break

            print("Invalid periodicity! Please enter daily or weekly")

        tracker.edit_habit(
            name,
            new_name,
            new_periodicity
        )

    elif choice == "11":
        print("Goodbye!")
        break
    else:
        print("Invalid option!")

