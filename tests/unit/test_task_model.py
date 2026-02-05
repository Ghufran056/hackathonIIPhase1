"""
Unit tests for the Task model and TaskList collection
"""

import pytest
from src.models.task import Task, TaskList


def test_task_creation():
    """Test creating a new task with valid data."""
    task = Task(id=1, title="Test task", description="Test description", completed=False)

    assert task.id == 1
    assert task.title == "Test task"
    assert task.description == "Test description"
    assert task.completed is False


def test_task_creation_without_description():
    """Test creating a task without description."""
    task = Task(id=1, title="Test task")

    assert task.id == 1
    assert task.title == "Test task"
    assert task.description == ""
    assert task.completed is False


def test_task_creation_empty_title():
    """Test creating a task with empty title raises ValueError."""
    with pytest.raises(ValueError):
        Task(id=1, title="", description="Test description")


def test_task_creation_whitespace_only_title():
    """Test creating a task with whitespace-only title raises ValueError."""
    with pytest.raises(ValueError):
        Task(id=1, title="   ", description="Test description")


def test_task_update():
    """Test updating task title and description."""
    task = Task(id=1, title="Original title", description="Original description")

    task.update(title="New title", description="New description")

    assert task.title == "New title"
    assert task.description == "New description"


def test_task_update_partial():
    """Test updating only title or description."""
    task = Task(id=1, title="Original title", description="Original description")

    # Update only title
    task.update(title="New title")
    assert task.title == "New title"
    assert task.description == "Original description"

    # Update only description
    task.update(description="New description")
    assert task.title == "New title"
    assert task.description == "New description"


def test_task_to_dict():
    """Test converting task to dictionary."""
    task = Task(id=1, title="Test task", description="Test description", completed=True)

    task_dict = task.to_dict()

    assert task_dict == {
        "id": 1,
        "title": "Test task",
        "description": "Test description",
        "completed": True
    }


def test_task_list_add_task():
    """Test adding tasks to the TaskList."""
    task_list = TaskList()

    task = task_list.add_task("Test task", "Test description")

    assert task.id == 1
    assert task.title == "Test task"
    assert task.description == "Test description"
    assert task.completed is False

    # Add another task
    task2 = task_list.add_task("Test task 2")

    assert task2.id == 2
    assert task2.title == "Test task 2"
    assert task2.description == ""


def test_task_list_get_task():
    """Test retrieving a task by ID."""
    task_list = TaskList()
    added_task = task_list.add_task("Test task", "Test description")

    retrieved_task = task_list.get_task(added_task.id)

    assert retrieved_task.id == added_task.id
    assert retrieved_task.title == added_task.title
    assert retrieved_task.description == added_task.description
    assert retrieved_task.completed == added_task.completed


def test_task_list_get_nonexistent_task():
    """Test retrieving a non-existent task raises KeyError."""
    task_list = TaskList()

    with pytest.raises(KeyError):
        task_list.get_task(999)


def test_task_list_get_all_tasks():
    """Test retrieving all tasks."""
    task_list = TaskList()

    task1 = task_list.add_task("Task 1")
    task2 = task_list.add_task("Task 2")
    task3 = task_list.add_task("Task 3")

    all_tasks = task_list.get_all_tasks()

    assert len(all_tasks) == 3
    assert all_tasks[0].id == task1.id
    assert all_tasks[1].id == task2.id
    assert all_tasks[2].id == task3.id
    # Verify they are ordered by ID
    assert all_tasks[0].id < all_tasks[1].id < all_tasks[2].id


def test_task_list_get_all_tasks_empty():
    """Test retrieving all tasks from an empty list."""
    task_list = TaskList()

    all_tasks = task_list.get_all_tasks()

    assert len(all_tasks) == 0


def test_task_list_update_task():
    """Test updating a task in the TaskList."""
    task_list = TaskList()
    original_task = task_list.add_task("Original title", "Original description")

    updated_task = task_list.update_task(original_task.id, "New title", "New description")

    assert updated_task.id == original_task.id
    assert updated_task.title == "New title"
    assert updated_task.description == "New description"
    assert updated_task.completed == original_task.completed  # Should not change completion status


def test_task_list_update_nonexistent_task():
    """Test updating a non-existent task raises KeyError."""
    task_list = TaskList()

    with pytest.raises(KeyError):
        task_list.update_task(999, "New title")


def test_task_list_delete_task():
    """Test deleting a task from the TaskList."""
    task_list = TaskList()
    task = task_list.add_task("Test task")

    result = task_list.delete_task(task.id)

    assert result is True

    # Verify the task is gone
    with pytest.raises(KeyError):
        task_list.get_task(task.id)


def test_task_list_delete_nonexistent_task():
    """Test deleting a non-existent task."""
    task_list = TaskList()

    result = task_list.delete_task(999)

    assert result is False


def test_task_list_mark_complete():
    """Test marking a task as complete."""
    task_list = TaskList()
    task = task_list.add_task("Test task")

    # Initially incomplete
    assert task.completed is False

    # Mark as complete
    result = task_list.mark_complete(task.id)

    assert result is True
    assert task.completed is True


def test_task_list_mark_incomplete():
    """Test marking a task as incomplete."""
    task_list = TaskList()
    task = task_list.add_task("Test task")

    # Mark as complete first
    task_list.mark_complete(task.id)
    assert task.completed is True

    # Mark as incomplete
    result = task_list.mark_incomplete(task.id)

    assert result is True
    assert task.completed is False


def test_task_list_mark_nonexistent_task():
    """Test marking completion status of a non-existent task."""
    task_list = TaskList()

    result = task_list.mark_complete(999)
    assert result is False

    result = task_list.mark_incomplete(999)
    assert result is False