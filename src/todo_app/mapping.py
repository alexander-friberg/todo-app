from .enums import Choice, Priority

PRIO_MAPPING = {
    "Low": Priority.LOW,
    "Medium": Priority.MEDIUM,
    "High": Priority.HIGH
}

FIELD_LABELS: dict[str, str] = {
    "desc": "Description:",
    "deadline": "Deadline:",
    "priority": "Priority:",
}

CHOICES: dict[str, Choice] = {
    "Show task": Choice.SHOW_TASK,
    "Show top tasks": Choice.SHOW_TOP_THREE,
    "Create task": Choice.CREATE_TASK,
    "Update task": Choice.UPDATE_TASK,
    "Delete task": Choice.DELETE_TASK,
    "Go to menu": Choice.GO_TO_MENU,
    "Exit program": Choice.EXIT,
}

def select_choices(*labels: str) -> dict[str, Choice]:
    return {l: CHOICES[l] for l in labels}

MENU_CHOICES = select_choices("Show task", "Show top tasks", "Create task", "Exit program")
TASK_CHOICES = select_choices("Update task", "Delete task", "Go to menu")
TASKS_CHOICES = select_choices("Go to menu")
