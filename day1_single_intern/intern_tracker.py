import json

# creating intern class for storing intern info
class Intern:
    def __init__(self, name, role, daily_hours, daily_tasks):
        self.name = name
        self.role = role
        self.daily_hours = daily_hours
        self.daily_tasks = daily_tasks

# getting user input for intern details
def get_intern_details():
    print("Enter Intern Details:")
    intern_name = input("Name: ")
    intern_name = intern_name.strip().title()  # clean up the name
    
    intern_role = input("Role: ")
    intern_role = intern_role.strip().title()
    
    return intern_name, intern_role

# function for logging daily activities
def log_daily_activities():
    num_days = input("\nHow many days of activity do you want to record? ")
    num_days = int(num_days)
    
    hours_list = []
    tasks_list = []
    
    # loop through each day
    for i in range(num_days):
        print(f"\n--- Day {i+1} ---")
        
        # get hours worked with validation
        while True:
            try:
                hrs = input("Enter hours worked: ")
                hrs = float(hrs)
                
                if hrs < 0:
                    print("Hours cannot be negative! Try again.")
                    continue
                    
                hours_list.append(hrs)
                break
            except (ValueError, TypeError):
                print("Please enter a valid number for hours")
                # retry input on error
                continue
        
        # get task description
        task_desc = input("Enter task description: ")
        task_desc = task_desc.strip()
        tasks_list.append(task_desc)
    
    return hours_list, tasks_list

# calculate total working hours
def calc_total_hours(hours):
    total = 0
    for h in hours:
        total += h
    return total

# calculate avg working hours
def calc_avg_hours(hours):
    if len(hours) == 0:
        return 0
    total = calc_total_hours(hours)
    average = total / len(hours)
    return average

# generate summary of intern activities
def generate_summary(intern_obj):
    print("\n" + "="*50)
    print("INTERN ACTIVITY SUMMARY")
    print("="*50)
    
    print(f"\nIntern Name: {intern_obj.name}")
    print(f"Role: {intern_obj.role}")
    
    total_hrs = calc_total_hours(intern_obj.daily_hours)
    avg_hrs = calc_avg_hours(intern_obj.daily_hours)
    
    print(f"\nTotal Hours Worked: {total_hrs} hours")
    print(f"Average Hours per Day: {round(avg_hrs, 2)} hours")
    
    print("\nDaily Tasks:")
    for day_num in range(len(intern_obj.daily_tasks)):
        print(f"  Day {day_num + 1}: {intern_obj.daily_tasks[day_num]}")

# save intern data to json file
def save_intern_data(intern_obj):
    # convert intern object to dictionary
    intern_dict = {
        "name": intern_obj.name,
        "role": intern_obj.role,
        "daily_hours": intern_obj.daily_hours,
        "daily_tasks": intern_obj.daily_tasks
    }
    
    # write to json file
    with open("intern_data.json", "w") as f:
        json.dump(intern_dict, f, indent=4)
    
    print("\n✓ Data saved to intern_data.json")

# read data from json file for verification
def read_intern_data():
    try:
        with open("intern_data.json", "r") as f:
            data = json.load(f)
        print("\n--- Data read from JSON file ---")
        print(json.dumps(data, indent=2))
        return data
    except FileNotFoundError:
        print("No data file found")
        return None

# main program
def main():
    print("="*50)
    print("    INTERN ACTIVITY TRACKER - Day 1")
    print("="*50)
    
    # Task 2: get user input
    name, role = get_intern_details()
    
    # Task 3: daily activity logging
    hours, tasks = log_daily_activities()
    
    # Task 1: create intern object
    intern = Intern(name, role, hours, tasks)
    
    # Task 7: display summary
    generate_summary(intern)
    
    # Task 6: save to JSON
    save_intern_data(intern)
    
    # verify by reading back
    read_intern_data()

# run the program
if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"An error occurred: {e}")
