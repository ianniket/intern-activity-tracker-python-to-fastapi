from fastapi import FastAPI
from pydantic import BaseModel
import json
import asyncio

# creating fastapi app
app = FastAPI(title="Intern Activity Tracker API")

DATA_FILE = "interns.json"

# pydantic models for validation
class InternInput(BaseModel):
    name: str
    role: str

class ActivityInput(BaseModel):
    hours: float
    task: str

# async function to read json file
async def load_json():
    await asyncio.sleep(0)  # simulate async operation
    try:
        with open(DATA_FILE, "r") as f:
            data = json.load(f)
            return data
    except FileNotFoundError:
        return []
    except Exception:
        return []

# async function to write json file
async def save_json(data):
    await asyncio.sleep(0)  # non-blocking
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

# root endpoint
@app.get("/")
def read_root():
    return {"message": "Welcome to Intern Activity Tracker API"}

# Task 3: POST endpoint to add new intern
@app.post("/interns")
async def add_intern(intern: InternInput):
    # read existing data
    interns = await load_json()
    
    # generate unique ID
    new_id = "INT" + str(len(interns) + 1).zfill(3)
    
    # create new intern object
    new_intern = {
        "intern_id": new_id,
        "name": intern.name.strip().title(),
        "role": intern.role.strip().title(),
        "status": "Active",
        "daily_hours": [],
        "daily_tasks": []
    }
    
    interns.append(new_intern)
    
    # save to file
    await save_json(interns)
    
    return {
        "success": True,
        "message": "Intern added successfully!",
        "intern_id": new_id
    }

# Task 4: POST endpoint to add daily activity
@app.post("/interns/{intern_id}/activity")
async def add_activity(intern_id: str, activity: ActivityInput):
    # load data
    interns = await load_json()
    
    # find the intern
    found = False
    for intern in interns:
        if intern["intern_id"] == intern_id:
            found = True
            
            # check if active
            if intern["status"] != "Active":
                return {
                    "success": False,
                    "error": f"Cannot add activity. Intern is {intern['status']}"
                }
            
            # validate hours
            if activity.hours < 0:
                return {
                    "success": False,
                    "error": "Hours cannot be negative"
                }
            
            # add activity to intern
            intern["daily_hours"].append(activity.hours)
            intern["daily_tasks"].append(activity.task.strip())
            
            # save changes
            await save_json(interns)
            
            return {
                "success": True,
                "message": "Activity added successfully"
            }
    
    if not found:
        return {
            "success": False,
            "error": "Intern ID not found"
        }

# Task 5: GET endpoint to view intern summary
@app.get("/interns/{intern_id}")
async def get_intern_summary(intern_id: str):
    interns = await load_json()
    
    # search for intern
    for intern in interns:
        if intern["intern_id"] == intern_id:
            # calculate stats
            total_hrs = 0
            for h in intern["daily_hours"]:
                total_hrs += h
            
            if len(intern["daily_hours"]) > 0:
                avg_hrs = total_hrs / len(intern["daily_hours"])
            else:
                avg_hrs = 0
            
            # return summary
            return {
                "intern_id": intern["intern_id"],
                "name": intern["name"],
                "role": intern["role"],
                "status": intern["status"],
                "total_hours": total_hrs,
                "average_hours": round(avg_hrs, 2),
                "task_count": len(intern["daily_tasks"]),
                "tasks": intern["daily_tasks"]
            }
    
    return {"error": "Intern not found"}

# Task 6: GET endpoint for overall statistics
@app.get("/statistics")
async def get_statistics():
    interns = await load_json()
    
    if len(interns) == 0:
        return {
            "total_interns": 0,
            "active_interns": 0,
            "average_hours": 0,
            "top_performer": None
        }
    
    total_count = len(interns)
    active_count = 0
    
    all_hours = 0
    all_days = 0
    
    best_intern = None
    best_hours = 0
    
    # loop through all interns
    for intern in interns:
        if intern["status"] == "Active":
            active_count = active_count + 1
        
        intern_total = sum(intern["daily_hours"])
        all_hours = all_hours + intern_total
        all_days = all_days + len(intern["daily_hours"])
        
        if intern_total > best_hours:
            best_hours = intern_total
            best_intern = {
                "intern_id": intern["intern_id"],
                "name": intern["name"],
                "total_hours": intern_total
            }
    
    if all_days > 0:
        avg = all_hours / all_days
    else:
        avg = 0
    
    return {
        "total_interns": total_count,
        "active_interns": active_count,
        "average_hours": round(avg, 2),
        "top_performer": best_intern
    }
