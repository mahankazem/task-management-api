
from fastapi import FastAPI
from app import users, tasks

app = FastAPI(
    title="Task Management API",
    description="API for managing users and tasks",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to Task Management API",
        "status": "success"
    }


# Users Endpoints

@app.get("/users")
def get_users():
    return users.get_users()


@app.post("/users")
def create_user(user_id: int, name: str, email: str):
    return users.create_user(user_id, name, email)


# Tasks Endpoints

@app.get("/tasks")
def get_tasks():
    return tasks.get_tasks()


@app.post("/tasks")
def create_task(
    task_id: int,
    title: str,
    description: str
):
    return tasks.create_task(
        task_id,
        title,
        description
    )
