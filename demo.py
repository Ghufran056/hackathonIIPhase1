#!/usr/bin/env python3
"""
Demo script for the Todo Console Application
This script demonstrates all the functionality in a single run.
"""

from src.services.todo_service import TodoService


def demo():
    print("=== Todo Console Application Demo ===\n")

    # Create the service
    service = TodoService()

    # Add some tasks
    print("1. Adding tasks...")
    task1 = service.add_task("Buy groceries", "Milk, bread, eggs")
    print(f"   Added: {task1.title} (ID: {task1.id})")

    task2 = service.add_task("Complete project", "Finish the todo app implementation")
    print(f"   Added: {task2.title} (ID: {task2.id})")

    task3 = service.add_task("Call plumber", "Fix kitchen sink")
    print(f"   Added: {task3.title} (ID: {task3.id})")

    print()

    # List all tasks
    print("2. Listing all tasks...")
    all_tasks = service.get_all_tasks()
    for task in all_tasks:
        status = "[COMPLETE]" if task.completed else "[INCOMPLETE]"
        print(f"   [{task.id}] {status} - {task.title}")
        print(f"       Description: {task.description}")
    print()

    # Update a task
    print("3. Updating a task...")
    updated_task = service.update_task(2, title="Complete todo app project", description="Finalize implementation and testing")
    print(f"   Updated task {updated_task.id}: {updated_task.title}")
    print()

    # Mark a task as complete
    print("4. Marking a task as complete...")
    success = service.mark_complete(1)
    if success:
        print(f"   Task 1 marked as complete")
    print()

    # List all tasks again to see changes
    print("5. Listing all tasks after updates...")
    all_tasks = service.get_all_tasks()
    for task in all_tasks:
        status = "[COMPLETE]" if task.completed else "[INCOMPLETE]"
        print(f"   [{task.id}] {status} - {task.title}")
        print(f"       Description: {task.description}")
    print()

    # Delete a task
    print("6. Deleting a task...")
    success = service.delete_task(3)
    if success:
        print(f"   Task 3 deleted successfully")
    print()

    # Final list
    print("7. Final list of tasks...")
    all_tasks = service.get_all_tasks()
    if all_tasks:
        for task in all_tasks:
            status = "[COMPLETE]" if task.completed else "[INCOMPLETE]"
            print(f"   [{task.id}] {status} - {task.title}")
    else:
        print("   No tasks remaining")
    print()

    print("=== Demo completed ===")


if __name__ == "__main__":
    demo()