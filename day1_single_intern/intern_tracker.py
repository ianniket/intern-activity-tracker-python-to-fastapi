import json

# -------------------------------
# Intern Class (OOP)
# -------------------------------
class Intern:
    def __init__(self, name, role):
        self.name = name
        self.role = role
        self.daily_hours = []
        self.daily_tasks = []


# -------------------------------
# Business Logic Functions
# -------------------------------
def calculate_total_hours(intern):
    return sum(intern.daily_hours)


def calculate_average_hours(intern):
    if len(intern.daily_hours) == 0:
        return 0
    return calculate_total_hours(intern) / len(intern.daily_hours)


# -------------------------------
# JSON Persistence
# -------------------------------
def save_to_json(intern):
    data = {
        "name": intern.name,
        "role": intern.role,
        "daily_hours": intern.daily_hours,
        "daily_tasks": intern.daily_tasks
    }

    with open("intern_data.json", "w") as file:
        json.dump(data, file, indent=4)


def load_from_json():
    try:
        with open("intern_data.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return None


# -------------------------------
# Main Program
# -------------------------------
def main():
    print("=== Intern Activity Tracker : Day 1 ===\n")

    # Input intern details
    name = input("Enter intern name: ").strip().title()
    role = input("Enter intern role: ").strip().title()

    intern = Intern(name, role)

    # Number of days input
    try:
        days = int(input("\nEnter number of days to record activity: "))
    except ValueError:
        print("Invalid input. Number of days must be numeric.")
        return

    # Daily activity logging
    for day in range(1, days + 1):
        print(f"\nDay {day}")

        try:
            hours = float(input("Hours worked: "))
            if hours < 0:
                raise ValueError
        except ValueError:
            print("Invalid hours entered. Skipping this day.")
            continue

        task = input("Task description: ").strip()

        intern.daily_hours.append(hours)
        intern.daily_tasks.append(task)

    # Save data to JSON
    save_to_json(intern)

    # Display summary
    print("\n--- Intern Activity Summary ---")
    print(f"Name           : {intern.name}")
    print(f"Role           : {intern.role}")
    print(f"Total Hours    : {calculate_total_hours(intern)}")
    print(f"Average Hours  : {calculate_average_hours(intern):.2f}")

    print("\nTasks Per Day:")
    for i, task in enumerate(intern.daily_tasks, start=1):
        print(f"Day {i}: {task}")

    print("\nData saved successfully to intern_data.json")


# -------------------------------
# Program Entry Point
# -------------------------------
if __name__ == "__main__":
    main()
