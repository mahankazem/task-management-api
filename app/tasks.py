tasks = []


def get_tasks():
    return tasks


def create_task(task_id: int, title: str, description: str):
    task = {
        "id": task_id,
        "title": title,
        "description": description,
        "status": "Pending"
    }

    tasks.append(task)
    return task