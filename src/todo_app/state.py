import sys
from .cli import print_task, print_tasks, print_error, print_choices, print_line, clear_screen
from .storage import delete_task, get_top_task, get_top_tasks, add_task, update_task, get_size
from .prompts import *
from .enums import Choice, State
from .models import Task
from .mapping import TASKS_CHOICES, TASK_CHOICES, MENU_CHOICES, PRIO_MAPPING, select_choices, CHOICE_TO_STATE

class StateMachine:
    def __init__(self) -> None:
        self.curr_state: State = State.MENU
        self.active_task: Task | None = None
        self.active_tasks: list[Task] | None = []
        
        self._state_handlers: dict[State, Callable[[], Choice | None]] = {
            State.MENU: self.menu_state,
            State.TASK: self.task_state,
            State.TASKS: self.tasks_state,
            State.CREATE_TASK: self.create_or_update_task_state,
            State.UPDATE_TASK: lambda: self.create_or_update_task_state(self.active_task),
            State.DELETE_TASK: lambda: self.delete_task_state(self.active_task)
        }

    def _initialize(self):
        self.curr_state = State.MENU
        self.active_task = get_top_task()
        self.active_tasks = get_top_tasks()

    def run(self):
          self._initialize()
          while self.curr_state != State.EXIT:
              choice = self._state_handlers[self.curr_state]()
              if choice is not None:
                  self._set_state(CHOICE_TO_STATE[choice])
          print("Goodbye")
          sys.exit()

    def menu_state(self) -> Choice | None:
        clear_screen()
        print("MENU")
        print_line()
        choice = prompt_choices(MENU_CHOICES, print_choices)
        return choice

    def task_state(self) -> Choice | None:
        clear_screen()
        print("TASK")
        print_task(self.active_task)
        self.active_task = get_top_task()
        self.active_tasks = get_top_tasks()
        if self.active_task:
            return prompt_choices(TASK_CHOICES, print_choices)
        else:
            return prompt_choices(select_choices("Go to menu"), print_choices)

    def create_or_update_task_state(self, task: Task | None = None) -> Choice | None:
        clear_screen()
        if task:
            new_id = task.id
        else:
            new_id = get_size() + 1

        new_task = self._create_task(new_id)
        if new_task is None:
            return prompt_choices(TASKS_CHOICES, print_choices)
        add_task(new_task)
        self._reset_tasks()
        return prompt_choices(TASKS_CHOICES, print_choices)

    def delete_task_state(self, task: Task | None = None) -> Choice | None:
        clear_screen()
        print("DELETE TASK")
        if not task:
            print_error(f"Task is null")
            return None

        self.active_task = task
        print_task(self.active_task)
        confirm = ask_confirm() 
        if not confirm:
            print(f"Task was not deleted")
            return None
        deleted = delete_task(task)
        if not deleted:
            print_error(f"Delete has not been completed.")
            return None
        else:
            clear_screen()
            self.active_task = get_top_task()
            self.active_tasks = get_top_tasks()
            return prompt_choices(TASKS_CHOICES, print_choices)

    def tasks_state(self) -> Choice | None:
        if self.active_tasks == []:
            self.active_tasks = get_top_tasks()
        clear_screen()
        print("TOP TASKS")
        print_tasks(self.active_tasks)
        return prompt_choices(TASKS_CHOICES, print_choices)

    def _create_task(self, new_id: int) -> Task | None:
        new_name = input("What is the name of your task?: ")
        new_desc = input("What is the task description?: ")
        new_deadline = prompt_deadline()
        new_prio = prompt_choices(PRIO_MAPPING, print_choices)
        if new_prio is None:
            print_error(f"Priority was null")
            return None
        return Task(new_id, new_name, new_desc, new_deadline, new_prio)

    def _set_state(self, state: State | None):
        if state is None:
            return
        self.curr_state = state

    def _reset_tasks(self):
        self.active_task = get_top_task()
        self.active_tasks = get_top_tasks()

