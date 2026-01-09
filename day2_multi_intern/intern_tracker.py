import json
import os

# ==================================================
# Intern Class (Task 1)
# ==================================================
class Intern:
    def __init__(self, intern_id, name, role, status="Active",
                 daily_hours=None, daily_tasks=None):
        self.intern_id = intern_id
        self.name = name
        self.role = role
        self.status = status
        self.daily_hours = daily_hours if daily_hours else []
        self.daily_tasks = daily_tasks if daily_tasks else []


# ==================================================
# JSON Persistence (Load / Save)
# ==================================================
FILE_NAME = "interns_data.json"


def load_interns():
    if not os.path.exists(FILE_NAME):
        return []

    with open(FILE_NAME, "r") as file:
        data = json.load(file)

    interns_list = []
    for item in data:
        interns_list.append(
            Intern(
                item["intern_id"],
                item["name"],
                item["role"],
                item["status"],
                item["daily_hours"],
                item["daily_tasks"]
            )
        )
    return interns_list


def save_interns(interns):
    data = []
    for intern in interns:
        data.append({
            "intern_id": intern.intern_id,
            "name": intern.name,
            "role": intern.role,
            "status": intern.status,
            "daily_hours": intern.daily_hours,
            "daily_tasks": intern.daily_tasks
        })

    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)


# ==================================================
# Data Store
# ==================================================
interns = load_interns()


# ==================================================
# Helper Functions
# ==================================================
def generate_intern_id():
    return f"INT{len(interns) + 1:03d}"


def find_intern_by_id(intern_id):
    for intern in interns:
        if intern.intern_id == intern_id:
            return intern
    return None


# ==================================================
# Task 2: Add Intern
# ==================================================
def add_intern():
    name = input("Enter intern name: ").strip().title()
    role = input("Enter intern role: ").strip().title()

    intern_id = generate_intern_id()
    new_intern = Intern(intern_id, name, role)

    interns.append(new_intern)
    save_interns(interns)

    print("\nIntern added successfully!")
    print(f"Intern ID : {intern_id}")
    print(f"Status    : {new_intern.status}")


# ==================================================
# Task 3: Add Daily Activity
# ==================================================
def add_daily_activity():
    intern_id = input("Enter Intern ID: ").strip().upper()
    intern = find_intern_by_id(intern_id)

    if not intern:
        print("Intern ID not found.")
        return

    if intern.status != "Active":
        print(f"Cannot add activity. Intern status is '{intern.status}'.")
        return

    try:
        hours = float(input("Hours worked: "))
        if hours < 0:
            raise ValueError
    except ValueError:
        print("Invalid hours entered.")
        return

    task = input("Task description: ").strip()

    intern.daily_hours.append(hours)
    intern.daily_tasks.append(task)
    save_interns(interns)

    print("Daily activity added successfully.")


# ==================================================
# Task 4: Update Intern Status
# ==================================================
def update_intern_status():
    intern_id = input("Enter Intern ID: ").strip().upper()
    intern = find_intern_by_id(intern_id)

    if not intern:
        print("Intern ID not found.")
        return

    print(f"Current Status: {intern.status}")
    print("1. Active")
    print("2. Inactive")
    print("3. Completed")

    choice = input("Choose new status (1/2/3): ").strip()

    if choice == "1":
        intern.status = "Active"
    elif choice == "2":
        intern.status = "Inactive"
    elif choice == "3":
        intern.status = "Completed"
    else:
        print("Invalid choice.")
        return

    save_interns(interns)
    print(f"Status updated to '{intern.status}' successfully.")


# ==================================================
# Task 5: View Intern Summary
# ==================================================
def view_intern_summary():
    intern_id = input("Enter Intern ID: ").strip().upper()
    intern = find_intern_by_id(intern_id)

    if not intern:
        print("Intern ID not found.")
        return

    total_hours = sum(intern.daily_hours)
    avg_hours = total_hours / len(intern.daily_hours) if intern.daily_hours else 0

    print("\n--- Intern Summary ---")
    print(f"Intern ID : {intern.intern_id}")
    print(f"Name      : {intern.name}")
    print(f"Role      : {intern.role}")
    print(f"Status    : {intern.status}")
    print(f"Total Hrs : {total_hours}")
    print(f"Avg Hrs   : {avg_hours:.2f}")

    if intern.daily_tasks:
        print("\nTask History:")
        for i, task in enumerate(intern.daily_tasks, start=1):
            print(f"Day {i}: {task}")
        print(f"\nMost Recent Task: {intern.daily_tasks[-1]}")
    else:
        print("\nNo activities recorded yet.")


# ==================================================
# Task 6: Overall Statistics
# ==================================================
def view_overall_statistics():
    if not interns:
        print("No interns available.")
        return

    total_interns = len(interns)
    active_interns = sum(1 for intern in interns if intern.status == "Active")

    total_hours_all = 0
    total_entries = 0
    top_performer = None
    max_hours = 0

    for intern in interns:
        intern_total = sum(intern.daily_hours)
        total_hours_all += intern_total
        total_entries += len(intern.daily_hours)

        if intern_total > max_hours:
            max_hours = intern_total
            top_performer = intern

    avg_hours_all = total_hours_all / total_entries if total_entries else 0

    print("\n--- Overall Intern Statistics ---")
    print(f"Total Interns      : {total_interns}")
    print(f"Active Interns     : {active_interns}")
    print(f"Average Work Hours : {avg_hours_all:.2f}")

    if top_performer:
        print("\nTop Performer:")
        print(f"Intern ID : {top_performer.intern_id}")
        print(f"Name      : {top_performer.name}")
        print(f"Total Hrs : {max_hours}")


# ==================================================
# Task 7: Menu-Driven Interface (Controller)
# ==================================================
def show_menu():
    print("\n=== Intern Activity Tracker : Day 2 ===")
    print("1. Add Intern")
    print("2. Add Daily Activity")
    print("3. Update Intern Status")
    print("4. View Intern Summary")
    print("5. View Overall Statistics")
    print("6. Exit")


def main_menu():
    while True:
        show_menu()
        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            add_intern()
        elif choice == "2":
            add_daily_activity()
        elif choice == "3":
            update_intern_status()
        elif choice == "4":
            view_intern_summary()
        elif choice == "5":
            view_overall_statistics()
        elif choice == "6":
            print("Exiting program. Thank you!")
            break
        else:
            print("Invalid option. Please try again.")


# ==================================================
# Program Entry Point
# ==================================================
if __name__ == "__main__":
    main_menu()
