"""
Todo service for the Todo Console Application
"""

from typing import List, Optional
from src.models.task import Task, TaskList


class TodoService:
    """
    Service layer that handles all business logic for todo operations.

    This service encapsulates all the business logic for task management,
    providing a clean interface between the CLI layer and the data models.
    """

    def __init__(self):
        """Initialize the todo service with an empty task list."""
        self.task_list = TaskList()

    def add_task(self, title: str, description: str = "") -> Task:
        """
        Add a new task to the collection.

        Args:
            title: The title of the new task
            description: The description of the new task (optional)

        Returns:
            The created Task object

        Raises:
            ValueError: If title is empty or contains only whitespace
        """
        if not title or not title.strip():
            raise ValueError("Title cannot be empty or whitespace only")

        return self.task_list.add_task(title, description)

    def get_task(self, task_id: int) -> Task:
        """
        Retrieve a task by its ID.

        Args:
            task_id: The ID of the task to retrieve

        Returns:
            The requested Task object

        Raises:
            KeyError: If the task with the given ID doesn't exist
        """
        return self.task_list.get_task(task_id)

    def get_all_tasks(self) -> List[Task]:
        """
        Retrieve all tasks in the collection.

        Returns:
            List of all Task objects, ordered by ID
        """
        return self.task_list.get_all_tasks()

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> Task:
        """
        Update an existing task with new values.

        Args:
            task_id: The ID of the task to update
            title: New title for the task (optional)
            description: New description for the task (optional)

        Returns:
            The updated Task object

        Raises:
            KeyError: If the task with the given ID doesn't exist
            ValueError: If title is provided but is empty or contains only whitespace
        """
        return self.task_list.update_task(task_id, title, description)

    def delete_task(self, task_id: int) -> bool:
        """
        Remove a task from the collection.

        Args:
            task_id: The ID of the task to remove

        Returns:
            True if deletion was successful, False if task didn't exist
        """
        return self.task_list.delete_task(task_id)

    def mark_complete(self, task_id: int) -> bool:
        """
        Mark a task as complete.

        Args:
            task_id: The ID of the task to mark as complete

        Returns:
            True if successful, False if task doesn't exist
        """
        return self.task_list.mark_complete(task_id)

    def mark_incomplete(self, task_id: int) -> bool:
        """
        Mark a task as incomplete.

        Args:
            task_id: The ID of the task to mark as incomplete

        Returns:
            True if successful, False if task doesn't exist
        """
        return self.task_list.mark_incomplete(task_id)