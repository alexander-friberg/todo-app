from dataclasses import dataclass
import datetime

from .enums import Priority

@dataclass
class Task():
    id: int
    name: str
    desc: str
    deadline: datetime.datetime
    priority: Priority

