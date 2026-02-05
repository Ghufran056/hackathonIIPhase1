# CLI Commands Specification

**Feature**: Todo Console Application
**Section**: CLI Interface
**Created**: 2026-02-04

## Command Structure Overview

The todo application provides a command-line interface with the following structure:
```
todo [command] [arguments] [options]
```

## Command Definitions

### Add Task Command
**Command**: `add`
**Alias**: `a`

**Description**: Creates a new task with a specified title and optional description.

**Syntax**:
```
todo add --title "Task Title" [--description "Task Description"]
```

**Arguments**:
- `--title` (required): The title of the new task (string)
- `--description` (optional): The description of the new task (string)

**Options**:
- `-t, --title`: Specify the task title
- `-d, --desc, --description`: Specify the task description

**Examples**:
```
todo add --title "Buy groceries"
todo add -t "Buy groceries" -d "Milk, bread, eggs"
todo add --title "Complete project" --description "Finish the todo app specification"
```

**Success Response**:
```
Task added successfully!
ID: [task-id]
Title: [title]
Description: [description]
Status: Incomplete
```

**Error Responses**:
- "Error: Title cannot be empty" (if title is missing or empty)
- "Error: Invalid command format" (if required arguments are missing)

---

### List Tasks Command
**Command**: `list`
**Alias**: `ls`

**Description**: Displays all tasks in the todo list with their details.

**Syntax**:
```
todo list
```

**Arguments**: None

**Options**: None

**Examples**:
```
todo list
todo ls
```

**Success Response**:
```
Todo List:
[1] [INCOMPLETE] Buy groceries
    Description: Milk, bread, eggs

[2] [COMPLETE] Finish presentation
    Description: Prepare slides for meeting

[3] [INCOMPLETE] Call plumber
    Description: Schedule repair for kitchen sink
```

If no tasks exist:
```
Todo List:
No tasks found.
```

**Error Responses**: None (always succeeds)

---

### Update Task Command
**Command**: `update`
**Alias**: `u`

**Description**: Updates an existing task's title or description.

**Syntax**:
```
todo update [id] --title "New Title" [--description "New Description"]
```

**Arguments**:
- `id` (required): The ID of the task to update (integer)
- `--title` (optional): The new title for the task (string)
- `--description` (optional): The new description for the task (string)

**Options**:
- `-t, --title`: Specify the new task title
- `-d, --desc, --description`: Specify the new task description

**Examples**:
```
todo update 1 --title "Buy weekly groceries"
todo update 2 -t "Complete project proposal" -d "Submit by Friday deadline"
todo update 3 --description "Schedule for tomorrow morning"
```

**Success Response**:
```
Task updated successfully!
ID: [task-id]
Title: [updated-title]
Description: [updated-description]
Status: [status]
```

**Error Responses**:
- "Error: Task with ID [id] not found" (if task doesn't exist)
- "Error: Title cannot be empty" (if title is provided but empty)
- "Error: Invalid command format" (if required arguments are missing)

---

### Delete Task Command
**Command**: `delete`
**Alias**: `del`

**Description**: Removes a task from the todo list.

**Syntax**:
```
todo delete [id]
```

**Arguments**:
- `id` (required): The ID of the task to delete (integer)

**Options**: None

**Examples**:
```
todo delete 1
todo del 2
```

**Success Response**:
```
Task [id] deleted successfully!
```

**Error Responses**:
- "Error: Task with ID [id] not found" (if task doesn't exist)
- "Error: Invalid task ID" (if ID is not a valid integer)

---

### Complete Task Command
**Command**: `complete`
**Alias**: `done`

**Description**: Marks a task as complete.

**Syntax**:
```
todo complete [id]
```

**Arguments**:
- `id` (required): The ID of the task to mark as complete (integer)

**Options**: None

**Examples**:
```
todo complete 1
todo done 2
```

**Success Response**:
```
Task [id] marked as complete!
```

**Error Responses**:
- "Error: Task with ID [id] not found" (if task doesn't exist)
- "Error: Invalid task ID" (if ID is not a valid integer)

---

### Incomplete Task Command
**Command**: `incomplete`
**Alias**: `undo`

**Description**: Marks a task as incomplete.

**Syntax**:
```
todo incomplete [id]
```

**Arguments**:
- `id` (required): The ID of the task to mark as incomplete (integer)

**Options**: None

**Examples**:
```
todo incomplete 1
todo undo 2
```

**Success Response**:
```
Task [id] marked as incomplete!
```

**Error Responses**:
- "Error: Task with ID [id] not found" (if task doesn't exist)
- "Error: Invalid task ID" (if ID is not a valid integer)

---

## Global Options

### Help Command
**Command**: `--help`
**Alias**: `-h`

**Description**: Displays help information for the application or specific commands.

**Syntax**:
```
todo --help
todo [command] --help
```

**Examples**:
```
todo --help
todo add --help
```

### Version Command
**Command**: `--version`
**Alias**: `-v`

**Description**: Displays the version of the todo application.

**Syntax**:
```
todo --version
```

**Examples**:
```
todo --version
```

## Error Handling

### General Error Format
All errors follow the format:
```
Error: [descriptive message]
```

### Common Error Types
- **Invalid Arguments**: When incorrect or insufficient arguments are provided
- **Resource Not Found**: When attempting to access a non-existent task
- **Validation Failed**: When input doesn't meet validation requirements
- **Command Not Found**: When an unrecognized command is entered

## Output Formats

### Success Messages
Positive actions return confirmation messages with relevant details about the operation.

### List Output
Tasks are displayed in a numbered list with ID, status, title, and description clearly formatted.

### Machine-Readable Output
For potential future extension, the application should support JSON output with the `--json` flag:
```
todo list --json
```