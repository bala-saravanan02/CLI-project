# tasks/models.py
import uuid
from datetime import datetime

class Task:
    def __init__(self, description, completed=False):
        self.id = str(uuid.uuid4())[:8]  # short unique ID
        self.description = description
        self.completed = completed
        self.created_at = datetime.now().isoformat()

    def to_dict(self):
        return {
            "id": self.id,
            "description": self.description,
            "completed": self.completed,   # <- add this line
            "created_at": self.created_at
        }


    @staticmethod
    def from_dict(data):
        task = Task(data["description"], data.get("completed", False))
        task.id = data["id"]
        task.created_at = data["created_at"]
        return task

