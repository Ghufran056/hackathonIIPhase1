"""
Task model for the Todo Console Application
"""

from typing import Optional
from dataclasses import dataclass


@dataclass
class Task:
    """
    Represents a single todo item in the application.

    Attributes:
        id: Unique identifier for the task
        title: The main text describing what needs to be done
        description: Additional details about the task
        completed: Status indicator showing if the task is completed
    """
    id: int
    title: str
    description: str = ""
    completed: bool = False

    def __post_init__(self):
        """Validate the task after initialization."""
        if not self.title.strip():
            raise ValueError("Title cannot be empty or whitespace only")

        # Ensure title is stripped of leading/trailing whitespace
        self.title = self.title.strip()

    def update(self, title: Optional[str] = None, description: Optional[str] = None) -> None:
        """
        Update the task with new values.

        Args:
            title: New title for the task (optional)
            description: New description for the task (optional)
        """
        if title is not None:
            if not title.strip():
                raise ValueError("Title cannot be empty or whitespace only")
            self.title = title.strip()

        if description is not None:
            self.description = description

    def to_dict(self) -> dict:
        """
        Convert the task to a dictionary representation.

        Returns:
            Dictionary representation of the task
        """
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "completed": self.completed
        }


class TaskList:
    """
    In-memory collection that stores all tasks.

    This class manages the in-memory storage of tasks using a dictionary
    keyed by task ID for efficient lookup.
    """

    def __init__(self):
        """Initialize an empty task collection."""
        self._tasks = {}
        self._next_id = 1

    def add_task(self, title: str, description: str = "") -> Task:
        """
        Create and add a new task to the collection.

        Args:
            title: The title of the new task
            description: The description of the new task (optional)

        Returns:
            The created Task object
        """
        task_id = self._next_id
        self._next_id += 1

        task = Task(
            id=task_id,
            title=title,
            description=description,
            completed=False
        )

        self._tasks[task_id] = task
        return task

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
        if task_id not in self._tasks:
            raise KeyError(f"Task with ID {task_id} not found")
        return self._tasks[task_id]

    def get_all_tasks(self) -> list[Task]:
        """
        Retrieve all tasks in the collection.

        Returns:
            List of all Task objects, ordered by ID
        """
        return sorted(self._tasks.values(), key=lambda x: x.id)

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
        """
        task = self.get_task(task_id)
        task.update(title, description)
        return task

    def delete_task(self, task_id: int) -> bool:
        """
        Remove a task from the collection.

        Args:
            task_id: The ID of the task to remove

        Returns:
            True if deletion was successful, False if task didn't exist
        """
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False

    def mark_complete(self, task_id: int) -> bool:
        """
        Mark a task as complete.

        Args:
            task_id: The ID of the task to mark as complete

        Returns:
            True if successful, False if task doesn't exist
        """
        try:
            task = self.get_task(task_id)
            task.completed = True
            return True
        except KeyError:
            return False

    def mark_incomplete(self, task_id: int) -> bool:
        """
        Mark a task as incomplete.

        Args:
            task_id: The ID of the task to mark as incomplete

        Returns:
            True if successful, False if task doesn't exist
        """
        try:
            task = self.get_task(task_id)
            task.completed = False
            return True
        except KeyError:
            return False