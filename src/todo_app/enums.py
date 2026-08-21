from enum import Enum, IntEnum

class Choice(Enum):
    SHOW_TASK = 1
    SHOW_TOP_THREE = 2
    DELETE_TASK = 3
    CREATE_TASK = 4
    UPDATE_TASK = 5
    GO_TO_MENU = 6
    EXIT = 7

class Priority(Enum):
	LOW = 1
	MEDIUM = 2
	HIGH = 3

class State(IntEnum):
    MENU = 1
    TASK = 2
    TASKS = 3
    CREATE_TASK = 4
    UPDATE_TASK = 5
    DELETE_TASK = 6
    EXIT = 7


