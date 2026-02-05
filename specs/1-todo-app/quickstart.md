# Quickstart Guide: Todo Console Application

**Feature**: Todo Console Application
**Date**: 2026-02-04
**Status**: Final

## Getting Started

This guide will help you set up and start using the Todo Console Application quickly.

### Prerequisites

- Python 3.13+ installed
- UV package manager installed

### Installation

1. Clone or download the project repository
2. Navigate to the project directory
3. Install dependencies using UV:
   ```bash
   uv sync
   ```

   Or if you're setting up a new project:
   ```bash
   uv init
   uv add <dependencies>
   ```

### Basic Usage

#### Running the Application

To start the todo application:

```bash
python -m src.cli.main [command] [arguments]
```

Or if the package is installed in development mode:

```bash
todo [command] [arguments]
```

### Available Commands

#### Add a Task
Add a new task to your todo list:

```bash
todo add --title "Task Title" --description "Task Description"
# or using short flags
todo add -t "Task Title" -d "Task Description"
```

Example:
```bash
todo add -t "Buy groceries" -d "Milk, bread, eggs"
```

#### List All Tasks
View all tasks in your todo list:

```bash
todo list
# or
todo ls
```

#### Update a Task
Modify an existing task:

```bash
todo update [task-id] --title "New Title" --description "New Description"
# or using short flags
todo update [task-id] -t "New Title" -d "New Description"
```

Example:
```bash
todo update 1 -t "Updated task title" -d "Updated description"
```

#### Delete a Task
Remove a task from your list:

```bash
todo delete [task-id]
# or
todo del [task-id]
```

Example:
```bash
todo delete 1
```

#### Mark Task Complete
Mark a task as completed:

```bash
todo complete [task-id]
# or
todo done [task-id]
```

Example:
```bash
todo complete 1
```

#### Mark Task Incomplete
Mark a completed task as incomplete again:

```bash
todo incomplete [task-id]
# or
todo undo [task-id]
```

Example:
```bash
todo incomplete 1
```

### Command Aliases

For convenience, each command has aliases:

- `add` → `a`
- `list` → `ls`
- `update` → `u`
- `delete` → `del`
- `complete` → `done`
- `incomplete` → `undo`

### Help Information

Get help for the application or specific commands:

```bash
todo --help
todo [command] --help
```

Example:
```bash
todo add --help  # Shows help for the add command
```

### Example Workflow

Here's a complete example of using the todo application:

```bash
# Add some tasks
todo add -t "Buy groceries" -d "Milk, bread, eggs, fruits"
todo add -t "Finish project" -d "Complete the todo app specification"
todo add -t "Call mom" -d "Wish her happy birthday"

# View all tasks
todo list

# Update a task
todo update 2 -t "Complete todo app project" -d "Finalize implementation and testing"

# Mark a task as complete
todo complete 1

# View the updated list
todo list

# Delete a completed task
todo delete 1

# View final list
todo list
```

### Error Handling

The application provides clear error messages for invalid operations:

- `Error: Title cannot be empty` - When trying to add a task without a title
- `Error: Task with ID [id] not found` - When trying to operate on a non-existent task
- `Error: Invalid command format` - When command arguments are incorrect

### Development Setup

For developers who want to contribute or modify the application:

1. Set up the development environment:
   ```bash
   uv venv  # Create virtual environment
   source .venv/bin/activate  # Activate it (Linux/macOS)
   # or
   .venv\Scripts\Activate.ps1  # On Windows
   ```

2. Install in development mode:
   ```bash
   uv sync --dev
   ```

3. Run tests:
   ```bash
   uv run pytest
   ```

### Running Tests

To run the test suite:

```bash
# Run all tests
python -m pytest

# Run with verbose output
python -m pytest -v

# Run specific test file
python -m pytest tests/unit/models/test_task.py
```

### Project Structure

```
src/
├── models/
│   └── task.py          # Task and TaskList classes
├── services/
│   └── todo_service.py  # Business logic
├── cli/
│   ├── main.py          # CLI entry point
│   └── commands.py      # Command handlers
└── lib/
    └── validators.py    # Validation utilities

tests/
├── unit/                # Unit tests
├── integration/         # Integration tests
└── contract/            # Contract tests
```

This structure keeps the code organized with clear separation of concerns.