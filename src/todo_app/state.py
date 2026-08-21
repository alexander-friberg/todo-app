import datetime
import sys
from .cli import print_task, print_tasks, print_error, print_choices, print_line, clear_screen
from .storage import delete_task, get_top_task, get_top_tasks, add_task, update_task, get_size
from .enums import Choice, State
from .models import Task
from .mapping import TASKS_CHOICES, TASK_CHOICES, MENU_CHOICES, PRIO_MAPPING, select_choices

class StateMachine:
    def __init__(self) -> None:
        self.curr_state: State = State.MENU
        self.active_task: Task | None = None
        self.active_tasks: list[Task] | None = []

    def _initialize(self):
        self.curr_state = State.MENU
        self.active_task = get_top_task()
        self.active_tasks = get_top_tasks()


    def run(self):
        run: bool = True
        choice: Choice | None

        self._initialize()

        while run:
            match self.curr_state:
                case State.MENU:
                    choice = self.menu_state()
                case State.TASK:
                    choice = self.task_state()
                case State.TASKS:
                    choice = self.tasks_state()
                case State.CREATE_TASK:
                    choice = self.create_task_state()
                case State.UPDATE_TASK:
                    choice = self.create_task_state(self.active_task)
                case State.DELETE_TASK:
                    choice = self.delete_task_state(self.active_task)
                case State.EXIT:
                    print("Goodbye")
                    sys.exit()

            if choice is not None:
                self._choice_to_state(choice)

    def menu_state(self) -> Choice | None:
        clear_screen()
        print("MENU")
        print_line()
        choice = self._handle_choice(MENU_CHOICES)
        return choice

    def task_state(self) -> Choice | None:
        clear_screen()
        print("TASK")
        print_task(self.active_task)
        self.active_task = get_top_task()
        self.active_tasks = get_top_tasks()
        if self.active_task:
            return self._handle_choice(TASK_CHOICES)
        else:
            return self._handle_choice(select_choices("Go to menu"))

    def create_task_state(self, task: Task | None = None) -> Choice | None:
        clear_screen()
        if task:
            new_id = task.id
        else:
            new_id = get_size() + 1

        new_task = self._create_task(new_id)
        if new_task is None:
            return self._handle_choice(TASKS_CHOICES)
        if task:
            self.active_task = update_task(new_task)
            self.active_tasks = get_top_tasks()
        else:
            self.active_task = add_task(new_task)
            self.active_tasks = get_top_tasks()
        return self._handle_choice(TASKS_CHOICES)

    def delete_task_state(self, task: Task | None = None) -> Choice | None:
        clear_screen()
        print("DELETE TASK")
        if not task:
            print_error(f"Task is null")
            return None

        self.active_task = task
        print_task(self.active_task)
        confirm = self._confirm() 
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
            return self._handle_choice(TASKS_CHOICES)

    def tasks_state(self) -> Choice | None:
        if self.active_tasks == []:
            self.active_tasks = get_top_tasks()
        clear_screen()
        print("TOP TASKS")
        print_tasks(self.active_tasks)
        return self._handle_choice(TASKS_CHOICES)

    def _create_task(self, new_id: int) -> Task | None:
        new_name = input("What is the name of your task?: ")
        new_desc = input("What is the task description?: ")
        new_deadline = self._prompt_deadline()
        new_prio = self._prompt_once(PRIO_MAPPING, print_choices)
        if new_prio is None:
            print_error(f"Priority was null")
            return None
        return Task(new_id, new_name, new_desc, new_deadline, new_prio)

    def _choice_to_state(self, choice: Choice):
        match choice:
            case Choice.DELETE_TASK:
                self._set_state(State.DELETE_TASK)
            case Choice.SHOW_TASK:
                self._set_state(State.TASK)
            case Choice.CREATE_TASK:
                self._set_state(State.CREATE_TASK)
            case Choice.UPDATE_TASK:
                self._set_state(State.UPDATE_TASK)
            case Choice.SHOW_TOP_THREE:
                self._set_state(State.TASKS)
            case Choice.GO_TO_MENU:
                self._set_state(State.MENU)
            case Choice.EXIT:
                self._set_state(State.EXIT)

    def _set_state(self, state: State | None):
        if state is None:
            return

        self.curr_state = state

    def _prompt_once(self, options, print_fn): 
        print_fn(options)
        try:
            selected = int(input("What do you want to do?: "))
            options = list(options.values())
            if 1 <= selected <= len(options):
                return options[selected - 1]
        except ValueError:
            print_error("Choice is not an int, try again")

    def _prompt_deadline(self) -> datetime.datetime:
        while True:
            raw = input("Deadline (YYYY-MM-DD): ")
            try:
                return datetime.datetime.strptime(raw, "%Y-%m-%d")
            except ValueError:
                print_error("That's not a valid date, try again")

    def _confirm(self) -> bool:
        while True:
            try:
                confirm = input("Are you sure? (Y/N): ").capitalize()
                assert confirm in ("Y" or "N")
                if confirm == "Y":
                    return True
                elif confirm == "N":
                    return False
            except AssertionError:
                print_error("Please enter Y or N, try again")

    def _handle_choice(self, choices: dict[str, Choice]) -> Choice | None:
        choice = self._prompt_once(choices, print_choices)
        if choice is None:
            return None
        self._choice_to_state(choice)
        return choice

