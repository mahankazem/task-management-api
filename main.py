
from fastapi import FastAPI

app = FastAPI(title="Task Management API")


@app.get("/")
def home():
    return {
        "message": "Welcome to Task Management API",
        "status": "success"
    }


@app.get("/tasks")
def get_tasks():
    return {
        "tasks": [],
        "message": "Tasks retrieved successfully"
    }
