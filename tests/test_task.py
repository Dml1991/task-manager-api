import pytest
import app.database as database

from app.database import create_table
from app.main import (
    complete_task,
    create_task,
    delete_task,
    get_task_by_id,
    get_tasks,
    update_task,
)


@pytest.fixture
def test_database(tmp_path, monkeypatch):
    database_path = tmp_path / "test_tasks.db"

    monkeypatch.setattr(database, "DATABASE_PATH", database_path)

    create_table(database_path)

    return database_path


def test_database_has_tasks_table(test_database):
    with database.get_connection() as connection:
        result = connection.execute(
            """
            SELECT name
            FROM sqlite_master
            WHERE type = 'table' AND name = 'tasks'
            """
        ).fetchone()

    assert result is not None

def test_create_task(test_database):
    task = create_task(
        "Learn Pytest",
        "Create my first automated test",
        "High",
    )

    assert task["id"] == 1
    assert task["title"] == "Learn Pytest"
    assert task["description"] == "Create my first automated test"
    assert task["priority"] == "High"
    assert task["completed"] is False

def test_get_tasks(test_database):
    create_task("Learn Python", "Study Python basics", "High")
    create_task("Learn SQLite", "Study database management", "Medium")

    tasks = get_tasks()

    assert len(tasks) == 2
    assert tasks[0]["title"] == "Learn Python"
    assert tasks[1]["title"] == "Learn SQLite"

def test_get_task_by_id(test_database):
    created_task = create_task(
        "Learn FastAPI",
        "Build an API with Python",
        "High",
    )

    task = get_task_by_id(created_task["id"])

    assert task is not None
    assert task["id"] == created_task["id"]
    assert task["title"] == "Learn FastAPI"

def test_complete_task(test_database):
    created_task = create_task(
        "Learn Pytest",
        "Practice automated testing",
        "High",
    )

    task = complete_task(created_task["id"])

    assert task is not None
    assert task["completed"] is True

def test_update_task(test_database):
    created_task = create_task(
        "Learn Python",
        "Study Python basics",
        "High",
    )

    updated_task = update_task(
        created_task["id"],
        title="Learn Advanced Python"
    )

    assert updated_task is not None
    assert updated_task["title"] == "Learn Advanced Python"
    assert updated_task["description"] == "Study Python basics"
    assert updated_task["priority"] == "High"

def test_delete_task(test_database):
    created_task = create_task(
        "Learn Docker",
        "Practice Docker containers",
        "Medium"
    )

    deleted_task = delete_task(created_task["id"])

    assert deleted_task is not None
    assert deleted_task["id"] == created_task["id"]
    assert get_task_by_id(created_task["id"]) is None

def test_complete_nonexistent_task(test_database):
    task = complete_task(999)

    assert task is None

def test_update_nonexistent_task(test_database):
    task = update_task(999, title="New title")

    assert task is None

def test_delete_nonexistent_task(test_database):
    task = delete_task(999)

    assert task is None
