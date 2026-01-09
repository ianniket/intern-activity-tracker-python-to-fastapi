from fastapi import FastAPI
from pydantic import BaseModel
import json
import asyncio

app = FastAPI(title="Intern Activity Tracker")

FILE_NAME = "interns.json"

# JSON HELPERS 

async def read_data():
    await asyncio.sleep(0)
    try:
        with open(FILE_NAME, "r") as f:
            data = json.load(f)
            if not isinstance(data, list):
                return []
            return data
    except (FileNotFoundError, json.JSONDecodeError):
        return []


async def write_data(data):
    await asyncio.sleep(0)
    with open(FILE_NAME, "w") as f:
        json.dump(data, f, indent=4)

# MODELS 

class InternCreate(BaseModel):
    name: str
    role: str

class ActivityCreate(BaseModel):
    hours: float
    task: str

#  ROUTES 

@app.get("/")
def home():
    return {"message": "Intern Activity Tracker API running"}

@app.post("/interns")
async def add_intern(intern: InternCreate):
    data = await read_data()

    intern_id = f"INT{len(data) + 1:03d}"

    new_intern = {
        "intern_id": intern_id,
        "name": intern.name.strip().title(),
        "role": intern.role.strip().title(),
        "status": "Active",
        "daily_hours": [],
        "daily_tasks": []
    }

    data.append(new_intern)
    await write_data(data)

    return {"message": "Intern added successfully", "intern_id": intern_id}

@app.post("/interns/{intern_id}/activity")
async def add_daily_activity(intern_id: str, activity: ActivityCreate):
    data = await read_data()

    # Find intern
    for intern in data:
        if intern["intern_id"] == intern_id:
            
            # Check status
            if intern["status"] != "Active":
                return {"error": f"Cannot add activity. Intern status is {intern['status']}"}

            # Validate hours
            if activity.hours < 0:
                return {"error": "Hours must be non-negative"}

            # Add activity
            intern["daily_hours"].append(activity.hours)
            intern["daily_tasks"].append(activity.task.strip())

            await write_data(data)

            return {"message": "Daily activity added successfully"}

    return {"error": "Intern ID not found"}
@app.get("/interns/{intern_id}")
async def view_intern_summary(intern_id: str):
    data = await read_data()

    for intern in data:
        if intern["intern_id"] == intern_id:
            total_hours = sum(intern["daily_hours"])
            avg_hours = (
                total_hours / len(intern["daily_hours"])
                if intern["daily_hours"]
                else 0
            )

            return {
                "intern_id": intern["intern_id"],
                "name": intern["name"],
                "role": intern["role"],
                "status": intern["status"],
                "total_hours": total_hours,
                "average_hours": round(avg_hours, 2),
                "tasks": intern["daily_tasks"],
            }

    return {"error": "Intern ID not found"}
@app.get("/statistics")
async def overall_statistics():
    data = await read_data()

    if not data:
        return {
            "total_interns": 0,
            "active_interns": 0,
            "average_hours": 0,
            "top_performer": None
        }

    total_interns = len(data)
    active_interns = sum(
        1 for intern in data if intern["status"] == "Active"
    )

    total_hours_all = 0
    total_entries = 0
    top_performer = None
    max_hours = 0

    for intern in data:
        intern_total = sum(intern["daily_hours"])
        total_hours_all += intern_total
        total_entries += len(intern["daily_hours"])

        if intern_total > max_hours:
            max_hours = intern_total
            top_performer = {
                "intern_id": intern["intern_id"],
                "name": intern["name"],
                "total_hours": intern_total
            }

    average_hours = (
        total_hours_all / total_entries if total_entries else 0
    )

    return {
        "total_interns": total_interns,
        "active_interns": active_interns,
        "average_hours": round(average_hours, 2),
        "top_performer": top_performer
    }

