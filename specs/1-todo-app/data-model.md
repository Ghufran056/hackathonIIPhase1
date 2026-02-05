# Data Model: Todo Console Application

**Feature**: Todo Console Application
**Date**: 2026-02-04
**Status**: Final

## Entity Models

### Task Entity

**Class Name**: `Task`

**Attributes**:
- `id` (int)
  - Type: Integer
  - Constraints: Positive integer, auto-assigned, unique
  - Purpose: Primary identifier for the task
  - Validation: Must be a positive integer, unique within the collection

- `title` (str)
  - Type: String
  - Constraints: Required, 1-255 characters, non-empty after trimming
  - Purpose: The main description of what needs to be done
  - Validation: Cannot be empty or whitespace-only

- `description` (str)
  - Type: String
  - Constraints: Optional, 0-1000 characters
  - Purpose: Additional details about the task
  - Validation: Can be empty, defaults to empty string if not provided

- `completed` (bool)
  - Type: Boolean
  - Constraints: Required, boolean value
  - Purpose: Status indicator for task completion
  - Validation: Must be either True (complete) or False (incomplete)

**Methods**:
- `__init__(self, id: int, title: str, description: str = "", completed: bool = False)`
  - Constructor to initialize a Task instance
  - Validates that title is not empty

- `to_dict(self) -> dict`
  - Returns a dictionary representation of the task
  - Used for serialization and display

- `update(self, title: str = None, description: str = None)`
  - Updates the task with new title or description
  - Preserves completion status and ID

**Example Instance**:
```python
task = Task(id=1, title="Buy groceries", description="Milk, bread, eggs", completed=False)
```

### TaskList Collection

**Class Name**: `TaskList`

**Attributes**:
- `tasks` (dict)
  - Type: Dictionary mapping ID (int) to Task objects
  - Purpose: Store all tasks in memory with fast lookup by ID
  - Access Pattern: O(1) lookup by ID

**Methods**:
- `__init__(self)`
  - Initializes an empty task collection

- `add_task(self, title: str, description: str = "") -> Task`
  - Creates and adds a new task to the collection
  - Assigns the next available ID
  - Returns the created Task object

- `get_task(self, task_id: int) -> Task`
  - Retrieves a task by its ID
  - Raises exception if task doesn't exist

- `get_all_tasks(self) -> list[Task]`
  - Returns all tasks in the collection
  - Maintains consistent ordering (by ID)

- `update_task(self, task_id: int, title: str = None, description: str = None) -> Task`
  - Updates an existing task with new values
  - Preserves task ID and completion status
  - Raises exception if task doesn't exist

- `delete_task(self, task_id: int) -> bool`
  - Removes a task from the collection
  - Returns True if deletion was successful
  - Returns False if task didn't exist

- `mark_complete(self, task_id: int) -> bool`
  - Marks a task as complete
  - Returns True if successful, False if task doesn't exist

- `mark_incomplete(self, task_id: int) -> bool`
  - Marks a task as incomplete
  - Returns True if successful, False if task doesn't exist

**Example Usage**:
```python
task_list = TaskList()
new_task = task_list.add_task("Buy groceries", "Milk, bread, eggs")
all_tasks = task_list.get_all_tasks()
```

## Data Relationships

### Task Relationships
- Each Task has a unique ID that serves as its identifier
- Tasks are stored in the TaskList collection indexed by ID
- No inter-task relationships exist (tasks are independent)

## State Transitions

### Task Completion States
- `incomplete` (False) → `complete` (True): When user marks task as done
- `complete` (True) → `incomplete` (False): When user marks task as undone

### Validation Rules
1. A Task cannot be created without a valid title (non-empty)
2. Task ID must be unique within the TaskList
3. Task ID is immutable after creation
4. Task completion status can be changed independently of other attributes

## Serialization Format

### Internal Representation
Tasks are stored internally as Python objects with the following structure:
```python
{
    "id": int,
    "title": str,
    "description": str,
    "completed": bool
}
```

### Display Format
When displaying tasks to users, the following format is used:
```
[ID] [STATUS] Title
    Description: [description or "No description"]
```

## Memory Management

### Storage Characteristics
- In-memory only (no persistence)
- Tasks exist only during application runtime
- Memory usage scales linearly with number of tasks
- Expected memory footprint: ~300 bytes per task

### Cleanup Behavior
- When application terminates, all tasks are lost
- No automatic cleanup of tasks during runtime
- Manual deletion is the only way to remove tasks from memory