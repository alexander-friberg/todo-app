import unittest
from unittest.mock import patch
import datetime
from todo_app.storage import add_task, delete_task
from todo_app.models import Task
from todo_app.enums import Priority

@patch("todo_app.storage.FILE_NAME", "test_db.json")
class TestStorage(unittest.TestCase):

    def test_add_task(self):
        task = Task(id=1, name="Test", desc="desc",
                    deadline=datetime.datetime(2026, 1, 1),
                    priority=Priority.HIGH)
        result = add_task(task)
        self.assertIsNotNone(result)
        self.assertEqual(result, task)

    def test_delete_task(self):
        task = Task(id=2, name="Test", desc="",
                    deadline=datetime.datetime(2026, 1, 1),
                    priority=Priority.LOW)
        add_task(task)
        deleted = delete_task(task)
        self.assertIsNotNone(deleted)
        self.assertEqual(deleted, task)


if __name__ == "__main__":
    unittest.main()
