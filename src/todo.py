import json
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import List

TASKS_FILE = Path("tasks.json")


@dataclass
class Task:
    title: str
    done: bool = False

    def to_dict(self) -> dict:
        return asdict(self)

    @staticmethod
    def from_dict(data: dict) -> "Task":
        return Task(title=data["title"], done=data.get("done", False))


class TodoList:
    def __init__(self, tasks: List[Task] = None):
        self.tasks = tasks or []

    def add_task(self, title: str) -> None:
        if not title.strip():
            raise ValueError("Task title cannot be empty")
        self.tasks.append(Task(title=title.strip()))

    def complete_task(self, index: int) -> None:
        if index < 0 or index >= len(self.tasks):
            raise IndexError("Task index is out of range")
        self.tasks[index].done = True

    def get_pending(self) -> List[Task]:
        return [task for task in self.tasks if not task.done]

    def get_completed(self) -> List[Task]:
        return [task for task in self.tasks if task.done]

    def save(self, path: Path = TASKS_FILE) -> None:
        data = [task.to_dict() for task in self.tasks]
        path.write_text(json.dumps(data, indent=2), encoding="utf-8")

    @classmethod
    def load(cls, path: Path = TASKS_FILE) -> "TodoList":
        if not path.exists():
            return cls()
        data = json.loads(path.read_text(encoding="utf-8"))
        return cls(tasks=[Task.from_dict(item) for item in data])
