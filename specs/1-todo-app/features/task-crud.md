# Task CRUD Operations Specification

**Feature**: Todo Console Application
**Section**: Features
**Created**: 2026-02-04

## Add Task Operation

### Description
Allows users to create new tasks with a required title and optional description.

### Functional Requirements
- **FR-CRUD-001**: System MUST accept a title parameter when adding a task
- **FR-CRUD-002**: System MUST accept an optional description parameter when adding a task
- **FR-CRUD-003**: System MUST assign a unique ID to each new task
- **FR-CRUD-004**: System MUST set the initial completion status to "incomplete"
- **FR-CRUD-005**: System MUST validate that the title is not empty or whitespace only
- **FR-CRUD-006**: System MUST store the new task in memory
- **FR-CRUD-007**: System MUST return confirmation of successful task creation with the new task ID

### Acceptance Criteria
- **AC-CRUD-001**: When a user adds a task with a valid title and description, the task appears in the task list
- **AC-CRUD-002**: When a user adds a task with only a title, the task is created with empty description
- **AC-CRUD-003**: When a user attempts to add a task with an empty title, an appropriate error message is displayed
- **AC-CRUD-004**: Each newly created task receives a unique sequential ID

### Edge Cases
- Attempting to add a task with an empty or whitespace-only title
- Adding a task with a very long title or description
- Adding tasks with special characters in title or description

---

## View Task List Operation

### Description
Allows users to see all tasks in their todo list with complete information.

### Functional Requirements
- **FR-CRUD-008**: System MUST display all tasks with their ID, title, description, and completion status
- **FR-CRUD-009**: System MUST format the output in a readable, user-friendly manner
- **FR-CRUD-010**: System MUST indicate if the task list is empty
- **FR-CRUD-011**: System MUST sort tasks in a consistent order (e.g., by ID or creation order)
- **FR-CRUD-012**: System MUST display completion status clearly (e.g., "Complete" or "Incomplete")

### Acceptance Criteria
- **AC-CRUD-005**: When the task list is not empty, all tasks are displayed with complete information
- **AC-CRUD-006**: When the task list is empty, a clear message indicates there are no tasks
- **AC-CRUD-007**: Task completion status is clearly distinguishable in the output
- **AC-CRUD-008**: Tasks are displayed in a consistent, logical order

### Edge Cases
- Viewing an empty task list
- Viewing a task list with a large number of tasks
- Viewing tasks with very long titles or descriptions

---

## Update Task Operation

### Description
Allows users to modify the title or description of an existing task.

### Functional Requirements
- **FR-CRUD-013**: System MUST accept a task ID parameter to identify the task to update
- **FR-CRUD-014**: System MUST accept optional title and description parameters for updates
- **FR-CRUD-015**: System MUST validate that the task ID corresponds to an existing task
- **FR-CRUD-016**: System MUST preserve the original completion status of the task
- **FR-CRUD-017**: System MUST validate that if title is provided, it is not empty
- **FR-CRUD-018**: System MUST update the task in memory with new values
- **FR-CRUD-019**: System MUST return confirmation of successful update

### Acceptance Criteria
- **AC-CRUD-009**: When a valid task ID and new values are provided, the task is updated successfully
- **AC-CRUD-010**: When a non-existent task ID is provided, an appropriate error message is displayed
- **AC-CRUD-011**: Only the specified properties (title/description) are updated, others remain unchanged
- **AC-CRUD-012**: The completion status remains unchanged after an update

### Edge Cases
- Attempting to update a task that doesn't exist
- Updating a task with an empty title
- Updating a task with very long title or description values

---

## Delete Task Operation

### Description
Allows users to remove tasks from their todo list.

### Functional Requirements
- **FR-CRUD-020**: System MUST accept a task ID parameter to identify the task to delete
- **FR-CRUD-021**: System MUST validate that the task ID corresponds to an existing task
- **FR-CRUD-022**: System MUST remove the task from memory
- **FR-CRUD-023**: System MUST return confirmation of successful deletion
- **FR-CRUD-024**: System MUST ensure the deleted task no longer appears in task lists

### Acceptance Criteria
- **AC-CRUD-013**: When a valid task ID is provided, the task is removed from the list
- **AC-CRUD-014**: When a non-existent task ID is provided, an appropriate error message is displayed
- **AC-CRUD-015**: After deletion, the task does not appear when viewing the task list
- **AC-CRUD-016**: Deletion of one task does not affect other tasks in the list

### Edge Cases
- Attempting to delete a task that doesn't exist
- Attempting to delete the last remaining task in the list
- Deleting a task with a very large ID number

---

## Mark Task Complete/Incomplete Operation

### Description
Allows users to change the completion status of tasks.

### Functional Requirements
- **FR-CRUD-025**: System MUST accept a task ID parameter to identify the task to modify
- **FR-CRUD-026**: System MUST accept a status parameter (complete/incomplete) or have separate commands
- **FR-CRUD-027**: System MUST validate that the task ID corresponds to an existing task
- **FR-CRUD-028**: System MUST update only the completion status property of the task
- **FR-CRUD-029**: System MUST return confirmation of successful status change
- **FR-CRUD-030**: System MUST preserve all other task properties during status change

### Acceptance Criteria
- **AC-CRUD-017**: When a valid task ID and complete status are provided, the task status changes to "complete"
- **AC-CRUD-018**: When a valid task ID and incomplete status are provided, the task status changes to "incomplete"
- **AC-CRUD-019**: When a non-existent task ID is provided, an appropriate error message is displayed
- **AC-CRUD-020**: Only the completion status is changed, all other properties remain the same

### Edge Cases
- Attempting to change status of a task that doesn't exist
- Attempting to change status of a task that is already in the target status
- Using the same command to toggle between complete/incomplete states