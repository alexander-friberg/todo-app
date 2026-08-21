from dataclasses import asdict
import os
import subprocess
from typing import TypeVar
from .models import Task
from .mapping import FIELD_LABELS
from colorama import init, Fore, Style

LINE = "========"
T = TypeVar("T")

init()

def print_error(err: str):
    print(f"{Fore.RED}{err}{Style.RESET_ALL}")

def print_line():
    print(LINE)

def print_choices(choices: dict[str, T]):
    for idx, choice in enumerate(choices, start=1):
        print(f"{idx}. {choice}")

def print_task(task: Task | None):
    if task is None:
        print_error("Task was empty")
        return
        
    print(LINE)
    print(f"{task.name}")
    print(LINE)
    for k, v in asdict(task).items():
        if k in ("name", "id"):
            continue
        label = FIELD_LABELS.get(k, k)
        print(label, v)
    print(LINE)

def print_tasks(tasks: list[Task] | None):
    if tasks is None:
        print(LINE)
        print("Tasks was null")
        print(LINE)
        return

    for t in tasks:
        print_task(t)

def clear_screen():
    _ = subprocess.run("cls" if os.name == "nt" else "clear")


