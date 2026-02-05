# Todo Console Application

A simple, efficient console-based todo application with CLI interface built in Python.

## Features

- Add, view, update, and delete tasks
- Mark tasks as complete/incomplete
- In-memory storage (no database required)
- Clean, intuitive command-line interface
- Interactive menu mode with guided workflow
- Input validation and sanitization
- Cross-platform support

## Installation

1. Ensure you have Python 3.13+ installed
2. Install the package using uv:
   ```bash
   uv sync
   ```

   Or install in development mode:
   ```bash
   uv develop
   ```

## Usage

### Command Line Mode

```bash
# Add a new task
todo add --title "Buy groceries" --description "Milk, bread, eggs"

# List all tasks
todo list

# Update a task
todo update 1 --title "Updated title" --description "Updated description"

# Delete a task
todo delete 1

# Mark task as complete
todo complete 1

# Mark task as incomplete
todo incomplete 1
```

### Interactive Mode

The application includes an interactive menu mode that provides a guided workflow with a menu-driven interface. The application now defaults to interactive mode when no arguments are provided:

```bash
# Start interactive mode with explicit flag
todo --interactive
# or
todo -i
# or
python -m src.cli.main --interactive

# Alternatively, run without any arguments to enter interactive mode by default
python -m src.cli.main
```

In interactive mode, you'll see a menu-driven interface that continuously accepts input until you choose to exit.

### Menu Options

When in interactive mode, you can choose from these options:
1. Add Task - Guided interface to add a new task with title and description
2. List All Tasks - Display all tasks with their current status
3. Update Task - Select a task by ID and update its title or description
4. Delete Task - Select a task by ID and delete it with confirmation
5. Mark Task Complete - Select a task by ID and mark it as complete
6. Mark Task Incomplete - Select a task by ID and mark it as incomplete
7. Exit - Quit the application

Each menu option provides prompts and validation to guide you through the operation. The interface includes proper error handling, input sanitization, and user-friendly feedback.

### Input Validation and Security

The application includes robust input validation and sanitization:
- Title validation ensures non-empty titles
- Description length limited to 1000 characters
- Task ID validation to prevent invalid inputs
- Input sanitization to prevent injection issues
- Confirmation prompts for destructive operations (deletion)
- Proper error handling for all operations

## Command Aliases

- `add` → `a`
- `list` → `ls`
- `update` → `u`
- `delete` → `del`
- `complete` → `done`
- `incomplete` → `undo`

## Development

To run tests:
```bash
uv run pytest
```

To run the application directly:
```bash
python -m src.cli.main [command] [args]
```

## License

MIT