# CLI API Contracts: Todo Console Application

**Feature**: Todo Console Application
**Date**: 2026-02-04
**Status**: Final

## Overview

This document defines the contract for the command-line interface of the Todo Console Application. It specifies the commands, arguments, options, expected inputs, and outputs for all supported operations.

## Command Contracts

### 1. Add Task Command

**Command**: `add`
**Aliases**: `a`

**Request Format**:
```
todo add --title <title> [--description <description>]
```

**Parameters**:
- `--title` (`-t`): Required string parameter for task title
- `--description` (`-d`, `--desc`): Optional string parameter for task description

**Validations**:
- Title must not be empty or whitespace-only
- Title length must be between 1-255 characters
- Description length must be between 0-1000 characters

**Success Response**:
```
Task added successfully!
ID: [task-id]
Title: [title]
Description: [description]
Status: Incomplete
```

**Error Responses**:
- `Error: Title cannot be empty` - When title is missing or empty
- `Error: Invalid command format` - When required arguments are missing

### 2. List Tasks Command

**Command**: `list`
**Aliases**: `ls`

**Request Format**:
```
todo list
```

**Parameters**: None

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

**Error Responses**: None (command always succeeds)

### 3. Update Task Command

**Command**: `update`
**Aliases**: `u`

**Request Format**:
```
todo update <task-id> [--title <title>] [--description <description>]
```

**Parameters**:
- `<task-id>`: Required integer parameter for task identification
- `--title` (`-t`): Optional string parameter for new task title
- `--description` (`-d`, `--desc`): Optional string parameter for new task description

**Validations**:
- Task ID must correspond to an existing task
- If title is provided, it must not be empty or whitespace-only
- Title length must be between 1-255 characters
- Description length must be between 0-1000 characters

**Success Response**:
```
Task updated successfully!
ID: [task-id]
Title: [updated-title]
Description: [updated-description]
Status: [status]
```

**Error Responses**:
- `Error: Task with ID [id] not found` - When task doesn't exist
- `Error: Title cannot be empty` - When title is provided but empty
- `Error: Invalid command format` - When required arguments are missing

### 4. Delete Task Command

**Command**: `delete`
**Aliases**: `del`

**Request Format**:
```
todo delete <task-id>
```

**Parameters**:
- `<task-id>`: Required integer parameter for task identification

**Validations**:
- Task ID must correspond to an existing task

**Success Response**:
```
Task [id] deleted successfully!
```

**Error Responses**:
- `Error: Task with ID [id] not found` - When task doesn't exist
- `Error: Invalid task ID` - When ID is not a valid integer

### 5. Complete Task Command

**Command**: `complete`
**Aliases**: `done`

**Request Format**:
```
todo complete <task-id>
```

**Parameters**:
- `<task-id>`: Required integer parameter for task identification

**Validations**:
- Task ID must correspond to an existing task

**Success Response**:
```
Task [id] marked as complete!
```

**Error Responses**:
- `Error: Task with ID [id] not found` - When task doesn't exist
- `Error: Invalid task ID` - When ID is not a valid integer

### 6. Incomplete Task Command

**Command**: `incomplete`
**Aliases**: `undo`

**Request Format**:
```
todo incomplete <task-id>
```

**Parameters**:
- `<task-id>`: Required integer parameter for task identification

**Validations**:
- Task ID must correspond to an existing task

**Success Response**:
```
Task [id] marked as incomplete!
```

**Error Responses**:
- `Error: Task with ID [id] not found` - When task doesn't exist
- `Error: Invalid task ID` - When ID is not a valid integer

## Global Command Contracts

### Help Command

**Command**: `--help`
**Aliases**: `-h`

**Request Format**:
```
todo --help
todo [command] --help
```

**Success Response**:
```
usage: todo [-h] {add,list,update,delete,complete,incomplete} ...

Todo Console Application

positional arguments:
  {add,list,update,delete,complete,incomplete}
                        Available commands
    add                 Add a new task
    list                List all tasks
    update              Update an existing task
    delete              Delete a task
    complete            Mark task as complete
    incomplete          Mark task as incomplete

optional arguments:
  -h, --help            show this help message and exit
```

### Version Command

**Command**: `--version`
**Aliases**: `-v`

**Request Format**:
```
todo --version
```

**Success Response**:
```
Todo Console Application v1.0.0
```

## Error Contract

### Standard Error Format

All errors follow the standardized format:
```
Error: [descriptive message]
```

### Common Error Types

1. **Validation Errors**: Input doesn't meet validation requirements
2. **Resource Not Found**: Attempting to access a non-existent task
3. **Argument Errors**: Missing required arguments or invalid argument format
4. **Command Errors**: Unrecognized command or invalid command structure

## Success Contract

### Standard Success Format

Most commands return a confirmation message:
```
[Operation] [entity] successfully!
[Additional details if relevant]
```

## Performance Contract

### Response Time Expectations

- All operations should complete within 100ms for up to 1000 tasks
- CLI startup time should be under 500ms
- Large list operations (1000+ tasks) should complete within 1 second

## Data Contract

### Task Data Format

Internal representation:
```json
{
  "id": integer,
  "title": string,
  "description": string,
  "completed": boolean
}
```

Display format:
```
[ID] [STATUS] Title
    Description: [description or "No description"]
```

## Exit Codes

- `0`: Success - operation completed successfully
- `1`: General error - unexpected error occurred
- `2`: Usage error - invalid command or arguments
- `3`: Resource not found - requested task doesn't exist