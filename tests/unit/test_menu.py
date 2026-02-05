"""
Unit tests for the interactive menu functionality
"""

import pytest
from unittest.mock import patch, MagicMock
from io import StringIO
from src.cli.menu import (
    display_menu,
    get_user_choice,
    handle_add_task,
    handle_list_tasks,
    handle_update_task,
    handle_delete_task,
    handle_mark_complete,
    handle_mark_incomplete
)
from src.services.todo_service import TodoService


def test_display_menu(capsys):
    """Test that the menu displays correctly."""
    display_menu()

    captured = capsys.readouterr()
    output = captured.out

    assert "TODO CONSOLE APPLICATION - INTERACTIVE MODE" in output
    assert "1. Add Task" in output
    assert "2. List All Tasks" in output
    assert "7. Exit" in output


@patch('builtins.input', side_effect=['1'])
def test_get_user_choice_valid(mock_input):
    """Test getting a valid user choice."""
    choice = get_user_choice()
    assert choice == '1'


@patch('builtins.input', side_effect=['invalid'])
def test_get_user_choice_invalid(mock_input):
    """Test getting an invalid user choice."""
    choice = get_user_choice()
    assert choice == 'invalid'


@patch('builtins.input', side_effect=['Test Task', 'Test Description'])
def test_handle_add_task(mock_input, capsys):
    """Test adding a task through the interactive handler."""
    service = TodoService()

    handle_add_task(service)

    # Check that the task was added
    tasks = service.get_all_tasks()
    assert len(tasks) == 1
    assert tasks[0].title == "Test Task"
    assert tasks[0].description == "Test Description"


@patch('builtins.input', side_effect=['Test Task', ''])  # Empty description
def test_handle_add_task_no_description(mock_input, capsys):
    """Test adding a task without description."""
    service = TodoService()

    handle_add_task(service)

    # Check that the task was added with empty description
    tasks = service.get_all_tasks()
    assert len(tasks) == 1
    assert tasks[0].title == "Test Task"
    assert tasks[0].description == ""


def test_handle_list_tasks_empty(capsys):
    """Test listing tasks when there are no tasks."""
    service = TodoService()

    handle_list_tasks(service)

    captured = capsys.readouterr()
    output = captured.out

    assert "No tasks found." in output


def test_handle_list_tasks_with_tasks(capsys):
    """Test listing tasks when there are tasks."""
    service = TodoService()
    service.add_task("Test Task", "Test Description")

    handle_list_tasks(service)

    captured = capsys.readouterr()
    output = captured.out

    assert "Test Task" in output
    assert "Test Description" in output


@patch('builtins.input', side_effect=['1', 'Updated Title', 'Updated Description'])
def test_handle_update_task(mock_input, capsys):
    """Test updating a task through the interactive handler."""
    service = TodoService()
    task = service.add_task("Original Title", "Original Description")

    handle_update_task(service)

    # Check that the task was updated
    updated_task = service.get_task(task.id)
    assert updated_task.title == "Updated Title"
    assert updated_task.description == "Updated Description"


@patch('builtins.input', side_effect=['999'])  # Non-existent task ID
def test_handle_update_nonexistent_task(mock_input, capsys):
    """Test updating a non-existent task."""
    service = TodoService()
    service.add_task("Test Task", "Test Description")

    handle_update_task(service)

    captured = capsys.readouterr()
    output = captured.out

    assert "not found" in output.lower()


@patch('builtins.input', side_effect=['1', 'y'])  # Confirm deletion
def test_handle_delete_task(mock_input, capsys):
    """Test deleting a task through the interactive handler."""
    service = TodoService()
    task = service.add_task("Test Task", "Test Description")

    handle_delete_task(service)

    # Check that the task was deleted
    tasks = service.get_all_tasks()
    assert len(tasks) == 0


@patch('builtins.input', side_effect=['999'])  # Non-existent task ID
def test_handle_delete_nonexistent_task(mock_input, capsys):
    """Test deleting a non-existent task."""
    service = TodoService()
    service.add_task("Test Task", "Test Description")

    handle_delete_task(service)

    captured = capsys.readouterr()
    output = captured.out

    assert "not found" in output.lower()


@patch('builtins.input', side_effect=['1'])
def test_handle_mark_complete(mock_input, capsys):
    """Test marking a task as complete."""
    service = TodoService()
    task = service.add_task("Test Task", "Test Description")

    # Initially incomplete
    assert not task.completed

    handle_mark_complete(service)

    # Check that the task is now complete
    updated_task = service.get_task(task.id)
    assert updated_task.completed


@patch('builtins.input', side_effect=['999'])  # Non-existent task ID
def test_handle_mark_complete_nonexistent_task(mock_input, capsys):
    """Test marking completion of a non-existent task."""
    service = TodoService()
    service.add_task("Test Task", "Test Description")

    handle_mark_complete(service)

    captured = capsys.readouterr()
    output = captured.out

    assert "not found" in output.lower()


@patch('builtins.input', side_effect=['1'])
def test_handle_mark_incomplete(mock_input, capsys):
    """Test marking a task as incomplete."""
    service = TodoService()
    task = service.add_task("Test Task", "Test Description")

    # Mark as complete first
    service.mark_complete(task.id)
    assert task.completed

    handle_mark_incomplete(service)

    # Check that the task is now incomplete
    updated_task = service.get_task(task.id)
    assert not updated_task.completed


@patch('builtins.input', side_effect=['999'])  # Non-existent task ID
def test_handle_mark_incomplete_nonexistent_task(mock_input, capsys):
    """Test marking incompleteness of a non-existent task."""
    service = TodoService()
    service.add_task("Test Task", "Test Description")

    handle_mark_incomplete(service)

    captured = capsys.readouterr()
    output = captured.out

    assert "not found" in output.lower()