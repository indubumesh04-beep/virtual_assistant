import json
import os
import atexit
from datetime import datetime

REMINDER_FILE = "reminders.json"
reminders = []

def load_reminders():
    global reminders
    if os.path.exists(REMINDER_FILE):
        with open(REMINDER_FILE, "r") as f:
            try:
                reminders = json.load(f)
            except:
                reminders = []

def save_reminders():
    with open(REMINDER_FILE, "w") as f:
        json.dump(reminders, f)

atexit.register(save_reminders)
load_reminders()

def add_reminder(task: str, time_str = None):
    reminders.append({"task": task, "time": time_str, "created_at": datetime.now().isoformat()})
    save_reminders()
    return f"Reminder set for {task}."

def get_reminders():
    if not reminders:
        return "You have no reminders."
    
    response = "Here are your reminders: "
    for r in reminders:
        response += f"{r['task']}. "
    return response
