"""
Unit tests for the TodoService
"""

import pytest
from src.services.todo_service import TodoService


def test_add_task():
    """Test adding a new task."""
    service = TodoService()

    task = service.add_task("Test task", "Test description")

    assert task.id == 1
    assert task.title == "Test task"
    assert task.description == "Test description"
    assert task.completed is False


def test_add_task_without_description():
    """Test adding a task without description."""
    service = TodoService()

    task = service.add_task("Test task")

    assert task.id == 1
    assert task.title == "Test task"
    assert task.description == ""
    assert task.completed is False


def test_add_task_empty_title():
    """Test adding a task with empty title raises ValueError."""
    service = TodoService()

    with pytest.raises(ValueError):
        service.add_task("", "Test description")


def test_add_task_whitespace_only_title():
    """Test adding a task with whitespace-only title raises ValueError."""
    service = TodoService()

    with pytest.raises(ValueError):
        service.add_task("   ", "Test description")


def test_get_task():
    """Test retrieving a task by ID."""
    service = TodoService()
    added_task = service.add_task("Test task", "Test description")

    retrieved_task = service.get_task(added_task.id)

    assert retrieved_task.id == added_task.id
    assert retrieved_task.title == added_task.title
    assert retrieved_task.description == added_task.description
    assert retrieved_task.completed == added_task.completed


def test_get_nonexistent_task():
    """Test retrieving a non-existent task raises KeyError."""
    service = TodoService()

    with pytest.raises(KeyError):
        service.get_task(999)


def test_get_all_tasks():
    """Test retrieving all tasks."""
    service = TodoService()

    task1 = service.add_task("Task 1")
    task2 = service.add_task("Task 2")
    task3 = service.add_task("Task 3")

    all_tasks = service.get_all_tasks()

    assert len(all_tasks) == 3
    assert all_tasks[0].id == task1.id
    assert all_tasks[1].id == task2.id
    assert all_tasks[2].id == task3.id
    # Verify they are ordered by ID
    assert all_tasks[0].id < all_tasks[1].id < all_tasks[2].id


def test_get_all_tasks_empty():
    """Test retrieving all tasks from an empty service."""
    service = TodoService()

    all_tasks = service.get_all_tasks()

    assert len(all_tasks) == 0


def test_update_task():
    """Test updating a task."""
    service = TodoService()
    original_task = service.add_task("Original title", "Original description")

    updated_task = service.update_task(original_task.id, "New title", "New description")

    assert updated_task.id == original_task.id
    assert updated_task.title == "New title"
    assert updated_task.description == "New description"
    assert updated_task.completed == original_task.completed  # Should not change completion status


def test_update_task_partial():
    """Test updating only title or description of a task."""
    service = TodoService()
    original_task = service.add_task("Original title", "Original description")

    # Update only title
    updated_task = service.update_task(original_task.id, title="New title")

    assert updated_task.title == "New title"
    assert updated_task.description == "Original description"  # Should remain unchanged
    assert updated_task.completed == original_task.completed

    # Update only description
    updated_task2 = service.update_task(original_task.id, description="New description")

    assert updated_task2.title == "New title"  # Should remain unchanged from previous update
    assert updated_task2.description == "New description"
    assert updated_task2.completed == original_task.completed


def test_update_nonexistent_task():
    """Test updating a non-existent task raises KeyError."""
    service = TodoService()

    with pytest.raises(KeyError):
        service.update_task(999, "New title")


def test_update_task_empty_title():
    """Test updating a task with empty title raises ValueError."""
    service = TodoService()
    original_task = service.add_task("Original title")

    with pytest.raises(ValueError):
        service.update_task(original_task.id, "")


def test_update_task_whitespace_only_title():
    """Test updating a task with whitespace-only title raises ValueError."""
    service = TodoService()
    original_task = service.add_task("Original title")

    with pytest.raises(ValueError):
        service.update_task(original_task.id, "   ")


def test_delete_task():
    """Test deleting a task."""
    service = TodoService()
    task = service.add_task("Test task")

    result = service.delete_task(task.id)

    assert result is True

    # Verify the task is gone
    with pytest.raises(KeyError):
        service.get_task(task.id)


def test_delete_nonexistent_task():
    """Test deleting a non-existent task."""
    service = TodoService()

    result = service.delete_task(999)

    assert result is False


def test_mark_complete():
    """Test marking a task as complete."""
    service = TodoService()
    task = service.add_task("Test task")

    # Initially incomplete
    assert task.completed is False

    # Mark as complete
    result = service.mark_complete(task.id)

    assert result is True
    assert task.completed is True


def test_mark_incomplete():
    """Test marking a task as incomplete."""
    service = TodoService()
    task = service.add_task("Test task")

    # Mark as complete first
    service.mark_complete(task.id)
    assert task.completed is True

    # Mark as incomplete
    result = service.mark_incomplete(task.id)

    assert result is True
    assert task.completed is False


def test_mark_completion_of_nonexistent_task():
    """Test marking completion status of a non-existent task."""
    service = TodoService()

    result = service.mark_complete(999)
    assert result is False

    result = service.mark_incomplete(999)
    assert result is False