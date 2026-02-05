"""
CLI command handlers for the Todo Console Application
"""

import sys
from typing import Optional
from src.services.todo_service import TodoService
from src.lib.validators import validate_title, validate_task_id, sanitize_input


def add_command(args: dict, service: TodoService) -> None:
    """
    Handle the add command to create a new task.

    Args:
        args: Arguments parsed from the command line
        service: TodoService instance to perform the operation
    """
    title = args.get('title')
    description = args.get('description', '')

    if not validate_title(title):
        print("Error: Title cannot be empty or whitespace only")
        sys.exit(1)

    if description and len(description) > 1000:
        print("Error: Description too long (max 1000 characters)")
        sys.exit(1)

    try:
        task = service.add_task(sanitize_input(title), sanitize_input(description))
        print("Task added successfully!")
        print(f"ID: {task.id}")
        print(f"Title: {task.title}")
        print(f"Description: {task.description}")
        print(f"Status: {'Complete' if task.completed else 'Incomplete'}")
    except ValueError as e:
        print(f"Error: {str(e)}")
        sys.exit(1)


def list_command(args: dict, service: TodoService) -> None:
    """
    Handle the list command to display all tasks.

    Args:
        args: Arguments parsed from the command line
        service: TodoService instance to perform the operation
    """
    tasks = service.get_all_tasks()

    print("Todo List:")
    if not tasks:
        print("No tasks found.")
    else:
        for task in tasks:
            status = "COMPLETE" if task.completed else "INCOMPLETE"
            print(f"[{task.id}] [{status}] {task.title}")
            desc = task.description if task.description else "No description"
            print(f"    Description: {desc}")


def update_command(args: dict, service: TodoService) -> None:
    """
    Handle the update command to modify an existing task.

    Args:
        args: Arguments parsed from the command line
        service: TodoService instance to perform the operation
    """
    task_id = args.get('task_id')
    title = args.get('title')
    description = args.get('description')

    if not validate_task_id(task_id):
        print(f"Error: Invalid task ID {task_id}")
        sys.exit(1)

    # Validate title if provided
    if title is not None and not validate_title(title):
        print("Error: Title cannot be empty or whitespace only")
        sys.exit(1)

    # Validate description if provided and too long
    if description and len(description) > 1000:
        print("Error: Description too long (max 1000 characters)")
        sys.exit(1)

    try:
        task = service.update_task(task_id, sanitize_input(title) if title else None,
                                  sanitize_input(description) if description else None)
        print("Task updated successfully!")
        print(f"ID: {task.id}")
        print(f"Title: {task.title}")
        print(f"Description: {task.description}")
        print(f"Status: {'Complete' if task.completed else 'Incomplete'}")
    except KeyError:
        print(f"Error: Task with ID {task_id} not found")
        sys.exit(1)
    except ValueError as e:
        print(f"Error: {str(e)}")
        sys.exit(1)


def delete_command(args: dict, service: TodoService) -> None:
    """
    Handle the delete command to remove a task.

    Args:
        args: Arguments parsed from the command line
        service: TodoService instance to perform the operation
    """
    task_id = args.get('task_id')

    if not validate_task_id(task_id):
        print(f"Error: Invalid task ID {task_id}")
        sys.exit(1)

    success = service.delete_task(task_id)
    if success:
        print(f"Task {task_id} deleted successfully!")
    else:
        print(f"Error: Task with ID {task_id} not found")
        sys.exit(1)


def complete_command(args: dict, service: TodoService) -> None:
    """
    Handle the complete command to mark a task as complete.

    Args:
        args: Arguments parsed from the command line
        service: TodoService instance to perform the operation
    """
    task_id = args.get('task_id')

    if not validate_task_id(task_id):
        print(f"Error: Invalid task ID {task_id}")
        sys.exit(1)

    success = service.mark_complete(task_id)
    if success:
        print(f"Task {task_id} marked as complete!")
    else:
        print(f"Error: Task with ID {task_id} not found")
        sys.exit(1)


def incomplete_command(args: dict, service: TodoService) -> None:
    """
    Handle the incomplete command to mark a task as incomplete.

    Args:
        args: Arguments parsed from the command line
        service: TodoService instance to perform the operation
    """
    task_id = args.get('task_id')

    if not validate_task_id(task_id):
        print(f"Error: Invalid task ID {task_id}")
        sys.exit(1)

    success = service.mark_incomplete(task_id)
    if success:
        print(f"Task {task_id} marked as incomplete!")
    else:
        print(f"Error: Task with ID {task_id} not found")
        sys.exit(1)