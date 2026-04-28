import tempfile
from pathlib import Path

from src.todo import Task, TodoList


def test_add_task():
    todo = TodoList()
    todo.add_task("Write sample app")

    assert len(todo.tasks) == 1
    assert todo.tasks[0].title == "Write sample app"
    assert not todo.tasks[0].done


def test_complete_task():
    todo = TodoList()
    todo.add_task("Run pipeline")
    todo.complete_task(0)

    assert todo.tasks[0].done


def test_save_and_load():
    todo = TodoList()
    todo.add_task("Test persistence")
    todo.complete_task(0)

    with tempfile.TemporaryDirectory() as temp_dir:
        path = Path(temp_dir) / "tasks.json"
        todo.save(path)

        loaded = TodoList.load(path)
        assert len(loaded.tasks) == 1
        assert loaded.tasks[0].title == "Test persistence"
        assert loaded.tasks[0].done
