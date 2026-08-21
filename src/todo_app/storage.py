from dataclasses import asdict
import datetime
import json
from typing import Any

from .enums import Priority
from .models import Task
from .cli import print_error

FILE_NAME = "db.json"

def load_task(task: Task) -> Task | None:
    data = _get_data()
    key = f"{task.id}"
    try:
        return _dict_to_task(key, data[key])
    except KeyError:
        print_error(f"No task with {task.id} found. Returning")
        return None

def get_top_tasks() -> list[Task] | None:
    data = _get_data()
    try:
        tasks = [_dict_to_task(k, v) for k, v in data.items()]
    except TypeError as e:
        print_error(f"Could not load tasks: {e}")
        return None

    tasks.sort(key=lambda t: (t.deadline, -t.priority.value))
    return tasks[:3]

def get_top_task() -> Task | None:
    tasks = get_top_tasks()
    if not tasks:
        print_error("Couldnt find tasks.")
        return None
    return tasks[0]

def add_task(task: Task) -> Task | None:
    data = _get_data()
    data[f"{task.id}"] = _task_to_dict(task)
    try:
        with open(FILE_NAME, "w") as f:
            json.dump(data, f)
            return task
    except OSError as e:
        print_error(f"Could not save task: {e}")
        return None

def update_task(task: Task) -> Task | None:
    try:
        updated_task = add_task(task)
        return updated_task
    except Exception as e:
        print_error(f"Error: {e}")
        return None

def delete_task(task: Task) -> Task | None:
    data = _get_data()
    key = f"{task.id}"
    if key not in data:
        print_error(f"No task with id {task.id} found.")
        return None
    del data[key]
    try:
        with open(FILE_NAME, "w") as f:
            json.dump(data, f)
        return task
    except OSError as e:
        print_error(f"Couldnt save after delete: {e}")
        return None

def _dict_to_task(key: str, data: dict[str, Any]) -> Task:
    rest = {k: v for k, v in data.items() if k != "id"}
    rest["deadline"] = datetime.datetime.fromisoformat(data["deadline"])
    rest["priority"] = Priority(data["priority"])
    return Task(id=int(key), **rest)

def _task_to_dict(task: Task) -> dict[str, Any]:
    d = asdict(task)
    del d["id"]
    d["deadline"] = task.deadline.isoformat()
    d["priority"] = task.priority.value
    return d

def get_size() -> int:
    return len(_get_data())

def _get_data() -> dict[str, dict[str, Any]]:
    try:
        with open(FILE_NAME) as f:
            return json.load(f)
    except FileNotFoundError:
        print_error("File was not found. Returning.")
        return {}
    except json.JSONDecodeError:
        print_error("Task file is corrupted.")
        return {}
