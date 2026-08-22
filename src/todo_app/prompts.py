import datetime
from .cli import print_error
from typing import Any

def prompt_choices(options: dict[Any, Any], print_fn): 
    while True:
        print_fn(options)
        try:
            selected = int(input("What do you want to do?: "))
            new_options = list(options.values())
            if 1 <= selected <= len(new_options):
                return new_options[selected - 1]
        except ValueError:
            print_error("Choice is not an int, try again")

def prompt_deadline() -> datetime.datetime:
    while True:
        raw = input("Deadline (YYYY-MM-DD): ")
        try:
            return datetime.datetime.strptime(raw, "%Y-%m-%d")
        except ValueError:
            print_error("That's not a valid date, try again")

def ask_confirm() -> bool:
    while True:
        try:
            confirm = input("Are you sure? (Y/N): ").capitalize()
            assert confirm in ["Y", "N"]
            if confirm == "Y":
                return True
            elif confirm == "N":
                return False
        except AssertionError:
            print_error("Please enter Y or N, try again")
