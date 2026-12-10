from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from app.main import get_tasks, create_task, complete_task, delete_task, update_task
from app.database import create_table


app = FastAPI()

create_table()


class TaskCreate(BaseModel):
    title: str
    description: str
    priority: str


class TaskUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    priority: str | None = None


@app.get("/api")
def home():
    return {"message": "Welcome to the Task Manager API!"}


@app.get("/tasks")
def read_tasks():
    return get_tasks()


@app.post("/tasks")
def create_new_task(task: TaskCreate):
    return create_task(
        title=task.title,
        description=task.description,
        priority=task.priority,
    )


@app.put("/tasks/{task_id}/complete")
def complete_existing_task(task_id: int):
    return complete_task(task_id)


@app.delete("/tasks/{task_id}")
def delete_existing_task(task_id: int):
    return delete_task(task_id)


@app.patch("/tasks/{task_id}")
def update_existing_task(task_id: int, task: TaskUpdate):
    return update_task(
        task_id=task_id,
        title=task.title,
        description=task.description,
        priority=task.priority,
    )


frontend_path = Path(__file__).resolve().parent.parent / "frontend"

app.mount("/", StaticFiles(directory=frontend_path, html=True), name="frontend")
