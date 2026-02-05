"""
Interactive menu for the Todo Console Application
"""

import sys
from typing import Optional
from src.services.todo_service import TodoService
from src.lib.validators import validate_title, validate_task_id, sanitize_input


def display_menu():
    """Display the interactive menu options."""
    print("\n" + "="*50)
    print("TODO CONSOLE APPLICATION - INTERACTIVE MODE")
    print("="*50)
    print("1. Add Task")
    print("2. List All Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Task Complete")
    print("6. Mark Task Incomplete")
    print("7. Exit")
    print("="*50)


def get_user_choice() -> str:
    """
    Get user choice from the menu.

    Returns:
        The user's choice as a string
    """
    try:
        choice = input("Enter your choice (1-7): ").strip()
        return choice
    except (EOFError, KeyboardInterrupt):
        print("\n\nExiting application...")
        return "7"  # Return exit choice


def handle_add_task(service: TodoService):
    """
    Handle adding a new task interactively.

    Args:
        service: TodoService instance to perform the operation
    """
    print("\n--- Add New Task ---")

    try:
        title = input("Enter task title: ").strip()

        if not validate_title(title):
            print("Error: Title cannot be empty or whitespace only")
            return

        description = input("Enter task description (optional, press Enter to skip): ").strip()
        if len(description) > 1000:
            print("Error: Description too long (max 1000 characters)")
            return

        task = service.add_task(sanitize_input(title), sanitize_input(description))
        print(f"\nTask added successfully!")
        print(f"ID: {task.id}")
        print(f"Title: {task.title}")
        print(f"Description: {task.description}")
        print(f"Status: {'Complete' if task.completed else 'Incomplete'}")
    except ValueError as e:
        print(f"Error: {str(e)}")
    except KeyboardInterrupt:
        print("\nOperation cancelled.")


def handle_list_tasks(service: TodoService):
    """
    Handle listing all tasks interactively.

    Args:
        service: TodoService instance to perform the operation
    """
    print("\n--- All Tasks ---")
    tasks = service.get_all_tasks()

    if not tasks:
        print("No tasks found.")
    else:
        for task in tasks:
            status = "COMPLETE" if task.completed else "INCOMPLETE"
            print(f"[{task.id}] [{status}] {task.title}")
            desc = task.description if task.description else "No description"
            print(f"    Description: {desc}")
            print()


def handle_update_task(service: TodoService):
    """
    Handle updating a task interactively.

    Args:
        service: TodoService instance to perform the operation
    """
    print("\n--- Update Task ---")

    try:
        task_id_input = input("Enter task ID to update: ").strip()
        if not task_id_input.isdigit():
            print("Error: Invalid task ID. Please enter a number.")
            return

        task_id = int(task_id_input)
        if not validate_task_id(task_id):
            print(f"Error: Invalid task ID {task_id}")
            return

        # Get the current task to show existing values
        try:
            current_task = service.get_task(task_id)
            print(f"Current task: {current_task.title}")
            print(f"Current description: {current_task.description}")
        except KeyError:
            print(f"Error: Task with ID {task_id} not found")
            return

        # Get new values (empty input means keep current value)
        new_title = input(f"Enter new title (current: '{current_task.title}', press Enter to keep current): ").strip()
        if new_title and not validate_title(new_title):
            print("Error: Title cannot be empty or whitespace only")
            return

        new_description = input(f"Enter new description (current: '{current_task.description}', press Enter to keep current): ").strip()
        if len(new_description) > 1000:
            print("Error: Description too long (max 1000 characters)")
            return

        # Use current values if no new input provided
        title = sanitize_input(new_title) if new_title else None
        description = sanitize_input(new_description) if new_description else None

        task = service.update_task(task_id, title, description)
        print(f"\nTask updated successfully!")
        print(f"ID: {task.id}")
        print(f"Title: {task.title}")
        print(f"Description: {task.description}")
        print(f"Status: {'Complete' if task.completed else 'Incomplete'}")
    except ValueError as e:
        print(f"Error: {str(e)}")
    except KeyboardInterrupt:
        print("\nOperation cancelled.")


def handle_delete_task(service: TodoService):
    """
    Handle deleting a task interactively.

    Args:
        service: TodoService instance to perform the operation
    """
    print("\n--- Delete Task ---")

    try:
        task_id_input = input("Enter task ID to delete: ").strip()
        if not task_id_input.isdigit():
            print("Error: Invalid task ID. Please enter a number.")
            return

        task_id = int(task_id_input)
        if not validate_task_id(task_id):
            print(f"Error: Invalid task ID {task_id}")
            return

        # Confirm deletion
        try:
            current_task = service.get_task(task_id)
            print(f"You are about to delete: {current_task.title}")
            print(f"Description: {current_task.description}")

            confirm = input("Are you sure? (y/N): ").strip().lower()
            if confirm not in ['y', 'yes']:
                print("Deletion cancelled.")
                return
        except KeyError:
            print(f"Error: Task with ID {task_id} not found")
            return

        success = service.delete_task(task_id)
        if success:
            print(f"Task {task_id} deleted successfully!")
        else:
            print(f"Error: Task with ID {task_id} not found")
    except KeyboardInterrupt:
        print("\nOperation cancelled.")


def handle_mark_complete(service: TodoService):
    """
    Handle marking a task as complete interactively.

    Args:
        service: TodoService instance to perform the operation
    """
    print("\n--- Mark Task Complete ---")

    try:
        task_id_input = input("Enter task ID to mark complete: ").strip()
        if not task_id_input.isdigit():
            print("Error: Invalid task ID. Please enter a number.")
            return

        task_id = int(task_id_input)
        if not validate_task_id(task_id):
            print(f"Error: Invalid task ID {task_id}")
            return

        success = service.mark_complete(task_id)
        if success:
            print(f"Task {task_id} marked as complete!")
        else:
            print(f"Error: Task with ID {task_id} not found")
    except KeyboardInterrupt:
        print("\nOperation cancelled.")


def handle_mark_incomplete(service: TodoService):
    """
    Handle marking a task as incomplete interactively.

    Args:
        service: TodoService instance to perform the operation
    """
    print("\n--- Mark Task Incomplete ---")

    try:
        task_id_input = input("Enter task ID to mark incomplete: ").strip()
        if not task_id_input.isdigit():
            print("Error: Invalid task ID. Please enter a number.")
            return

        task_id = int(task_id_input)
        if not validate_task_id(task_id):
            print(f"Error: Invalid task ID {task_id}")
            return

        success = service.mark_incomplete(task_id)
        if success:
            print(f"Task {task_id} marked as incomplete!")
        else:
            print(f"Error: Task with ID {task_id} not found")
    except KeyboardInterrupt:
        print("\nOperation cancelled.")


def run_interactive_mode():
    """
    Run the main interactive loop that continuously accepts user input
    until the user selects the Exit option.
    """
    service = TodoService()

    print("Welcome to the Todo Console Application!")
    print("Starting in interactive mode...")

    while True:
        display_menu()
        choice = get_user_choice()

        if choice == "1":
            handle_add_task(service)
        elif choice == "2":
            handle_list_tasks(service)
        elif choice == "3":
            handle_update_task(service)
        elif choice == "4":
            handle_delete_task(service)
        elif choice == "5":
            handle_mark_complete(service)
        elif choice == "6":
            handle_mark_incomplete(service)
        elif choice == "7":
            print("\nThank you for using the Todo Console Application!")
            print("Goodbye!")
            break
        else:
            print(f"\nInvalid choice: '{choice}'. Please enter a number between 1 and 7.")

        # Pause to let user see the result before showing menu again
        if choice != "7":
            input("\nPress Enter to continue...")