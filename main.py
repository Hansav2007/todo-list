# To Do List

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Task(BaseModel):
    name: str


tasks = []

@app.post("/tasks")
def add_task(task:Task):
    task = task.name.lower()
    if task in tasks:
        return {
            "message": "Task already exists",
            "tasks": tasks
        }
    tasks.append(task)
    return {
        "message": "Task added successfully",
        "tasks": tasks
    }


@app.delete("/tasks")
def delete_task(task:Task):
    task_name = task.name.lower()
    print(tasks,task_name)
    if task_name in tasks:
        tasks.remove(task_name)
        return {
            "message": "Task removed successfully",
            "tasks": tasks
        }

    return {
        "message": "Task not found"
    }


@app.put("/tasks")
def update_task(old_task: str, new_task: str):

    if old_task in tasks:
        index = tasks.index(old_task)
        tasks[index] = new_task

        return {
            "message": "Task updated successfully",
            "tasks": tasks
        }

    return {
        "message": "Task not found"
    }


@app.get("/tasks/{task_id}")
def view_task(task_id: int):
    if 0 <= task_id < len(tasks):
        return {
            "task": tasks[task_id]
        }
    return {
        "tasks": tasks
    }

@app.get("/")
def view_task():
   return {
        "tasks": tasks
    }