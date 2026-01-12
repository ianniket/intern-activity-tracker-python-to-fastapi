import json
import os

# intern class definition
class Intern:
    def __init__(self, intern_id, name, role, status="Active", daily_hours=None, daily_tasks=None):
        self.intern_id = intern_id
        self.name = name
        self.role = role
        self.status = status
        # using lists to store daily data
        if daily_hours is None:
            self.daily_hours = []
        else:
            self.daily_hours = daily_hours
            
        if daily_tasks is None:
            self.daily_tasks = []
        else:
            self.daily_tasks = daily_tasks

# file name for storing data
DATA_FILE = "interns_data.json"

# load all interns from json file
def load_all_interns():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            data = json.load(f)
        
        intern_list = []
        for d in data:
            intern = Intern(d["intern_id"], d["name"], d["role"], 
                          d["status"], d["daily_hours"], d["daily_tasks"])
            intern_list.append(intern)
        return intern_list
    else:
        return []

# save all interns to json file
def save_all_interns(intern_list):
    data_to_save = []
    for intern in intern_list:
        intern_dict = {
            "intern_id": intern.intern_id,
            "name": intern.name,
            "role": intern.role,
            "status": intern.status,
            "daily_hours": intern.daily_hours,
            "daily_tasks": intern.daily_tasks
        }
        data_to_save.append(intern_dict)
    
    with open(DATA_FILE, "w") as f:
        json.dump(data_to_save, f, indent=4)

# generate ID for new intern
def get_new_id(interns):
    num = len(interns) + 1
    id = "INT" + str(num).zfill(3)
    return id

# find intern by their ID
def search_intern(interns, id):
    for intern in interns:
        if intern.intern_id == id:
            return intern
    return None

# option 1: add new intern
def add_new_intern(interns):
    print("\n--- Add New Intern ---")
    name = input("Enter name: ")
    name = name.strip().title()
    
    role = input("Enter role: ")
    role = role.strip().title()
    
    # generate id automatically
    new_id = get_new_id(interns)
    
    new_intern = Intern(new_id, name, role)
    interns.append(new_intern)
    
    save_all_interns(interns)
    
    print("\n✓ Intern added successfully!")
    print("ID:", new_id)
    print("Status:", new_intern.status)
    
    return interns

# option 2: add daily activity for an intern
def add_activity(interns):
    print("\n--- Add Daily Activity ---")
    id = input("Enter Intern ID: ")
    id = id.strip().upper()
    
    intern = search_intern(interns, id)
    
    if intern is None:
        print("Error: Intern not found!")
        return interns
    
    # check if intern is active
    if intern.status != "Active":
        print(f"Cannot add activity. Intern is {intern.status}")
        return interns
    
    # get hours with validation
    try:
        hrs = input("Hours worked: ")
        hrs = float(hrs)
        if hrs < 0:
            print("Hours cannot be negative")
            return interns
    except ValueError:
        print("Invalid input for hours")
        return interns
    
    task = input("Task description: ")
    task = task.strip()
    
    # add to intern's data
    intern.daily_hours.append(hrs)
    intern.daily_tasks.append(task)
    
    save_all_interns(interns)
    print("\n✓ Activity added!")
    
    return interns

# task 3: change intern status
def change_status(interns):
    print("\n--- Update Intern Status ---")
    id = input("Enter Intern ID: ")
    id = id.strip().upper()
    
    intern = search_intern(interns, id)
    
    if intern is None:
        print("Error: Intern not found!")
        return interns
    
    print(f"\nCurrent status: {intern.status}")
    print("\nSelect new status:")
    print("1. Active")
    print("2. Inactive")
    print("3. Completed")
    
    choice = input("\nEnter choice (1/2/3): ")
    
    if choice == "1":
        intern.status = "Active"
    elif choice == "2":
        intern.status = "Inactive"
    elif choice == "3":
        intern.status = "Completed"
    else:
        print("Invalid choice")
        return interns
    
    save_all_interns(interns)
    print(f"\n✓ Status updated to {intern.status}")
    
    return interns

# option 4: show individual intern summary
def show_summary(interns):
    print("\n--- Intern Summary ---")
    id = input("Enter Intern ID: ")
    id = id.strip().upper()
    
    intern = search_intern(interns, id)
    
    if intern is None:
        print("Error: Intern not found!")
        return
    
    # calculate stats
    total_hrs = 0
    for h in intern.daily_hours:
        total_hrs += h
    
    if len(intern.daily_hours) > 0:
        avg_hrs = total_hrs / len(intern.daily_hours)
    else:
        avg_hrs = 0
    
    # display info
    print("\n" + "="*40)
    print(f"ID: {intern.intern_id}")
    print(f"Name: {intern.name}")
    print(f"Role: {intern.role}")
    print(f"Status: {intern.status}")
    print(f"Total Hours: {total_hrs}")
    print(f"Average Hours: {round(avg_hrs, 2)}")
    print("="*40)
    
    # show tasks
    if len(intern.daily_tasks) > 0:
        print("\nTask History:")
        day_count = 1
        for task in intern.daily_tasks:
            print(f"  Day {day_count}: {task}")
            day_count = day_count + 1
        
        print(f"\nLast Task: {intern.daily_tasks[-1]}")
    else:
        print("\nNo tasks recorded yet")

# task 5: showing overall statistics
def show_statistics(interns):
    if len(interns) == 0:
        print("\nNo interns in system")
        return
    
    print("\n--- Overall Statistics ---")
    
    total_interns = len(interns)
    active_count = 0
    
    all_hours = 0
    total_days = 0
    
    best_intern = None
    max_total = 0
    
    # loop through all interns
    for intern in interns:
        if intern.status == "Active":
            active_count += 1
        
        intern_total = sum(intern.daily_hours)
        all_hours += intern_total
        total_days += len(intern.daily_hours)
        
        if intern_total > max_total:
            max_total = intern_total
            best_intern = intern
    
    if total_days > 0:
        overall_avg = all_hours / total_days
    else:
        overall_avg = 0
    
    print("\n" + "="*40)
    print(f"Total Interns: {total_interns}")
    print(f"Active Interns: {active_count}")
    print(f"Overall Average Hours: {round(overall_avg, 2)}")
    
    if best_intern != None:
        print("\n--- Top Performer ---")
        print(f"ID: {best_intern.intern_id}")
        print(f"Name: {best_intern.name}")
        print(f"Total Hours: {max_total}")
    print("="*40)

# main menu function
def display_menu():
    print("\n")
    print("="*50)
    print("    INTERN ACTIVITY TRACKER : Day 2")
    print("="*50)
    print("\n1. Add Intern")
    print("2. Add Daily Activity")
    print("3. Update Intern Status")
    print("4. View Intern Summary")
    print("5. View Overall Statistics")
    print("6. Exit")
    print()

# main program
def main():
    # loading existing interns
    interns = load_all_interns()
    
    # main loop
    while True:
        display_menu()
        
        option = input("Choose an option (1-6): ")
        
        if option == "1":
            interns = add_new_intern(interns)
        elif option == "2":
            interns = add_activity(interns)
        elif option == "3":
            interns = change_status(interns)
        elif option == "4":
            show_summary(interns)
        elif option == "5":
            show_statistics(interns)
        elif option == "6":
            print("\nThank you! Goodbye :)")
            break
        else:
            print("\nInvalid option! Please choose 1-6")

# run program
if __name__ == "__main__":
    main()
