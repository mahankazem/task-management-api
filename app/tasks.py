
tasks = []


def get_tasks():
    return tasks


def create_task(task_id: int, title: str, description: str):
    # Prevent duplicate task IDs
    for task in tasks:
        if task["id"] == task_id:
            return {"error": "Task already exists"}

    task = {
        "id": task_id,
        "title": title,
        "description": description,
        "status": "Pending"
    }

    tasks.append(task)
    return task
