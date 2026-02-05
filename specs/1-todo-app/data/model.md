# Data Model Specification

**Feature**: Todo Console Application
**Section**: Data Structure
**Created**: 2026-02-04

## Entity Definitions

### Task Entity

**Description**: Represents a single todo item in the application.

**Attributes**:
- **id** (Integer, Required, Unique)
  - Purpose: Unique identifier for each task
  - Constraints: Auto-generated, sequential numbering, positive integers only
  - Range: 1 to maximum integer value supported by the platform

- **title** (String, Required)
  - Purpose: The main text describing what needs to be done
  - Constraints: Non-empty, trimmed of leading/trailing whitespace
  - Length: 1-255 characters
  - Validation: Must contain at least one non-whitespace character

- **description** (String, Optional)
  - Purpose: Additional details about the task
  - Constraints: May be empty/null
  - Length: 0-1000 characters
  - Default: Empty string if not provided

- **completed** (Boolean, Required)
  - Purpose: Status indicator showing if the task is completed
  - Values: true (completed) or false (incomplete)
  - Default: false (incomplete) when task is created

**Example Representation**:
```json
{
  "id": 1,
  "title": "Buy groceries",
  "description": "Milk, bread, eggs",
  "completed": false
}
```

### TaskList Collection

**Description**: In-memory collection that stores all Task entities.

**Structure**:
- Type: Dynamic array/list of Task entities
- Access: Indexed by ID for efficient retrieval
- Operations: Add, retrieve, update, delete, list all
- Persistence: In-memory only, cleared when application exits

## Relationships

### Within Task Entity
- The `id` attribute uniquely identifies each Task entity
- The `completed` status is independent of other attributes
- Changes to `title` or `description` do not affect the `id` or `completed` status

## Validation Rules

### Creation Validation
- **Title Required**: When creating a Task, `title` must be provided and non-empty
- **ID Assignment**: System automatically assigns a unique `id` that doesn't conflict with existing tasks
- **Status Default**: New tasks automatically have `completed` set to `false`

### Update Validation
- **ID Reference**: Update operations must reference an existing Task `id`
- **Title Validation**: If updating the `title`, it must meet the same validation rules as creation (non-empty)
- **Field Independence**: Updating one field does not affect other fields unless explicitly specified

### Deletion Validation
- **Existence Check**: Deletion operations must verify the referenced `id` exists before removal
- **No Cascading Effects**: Deleting a Task does not affect other Tasks in the collection

## Data Constraints

### Storage Constraints
- **Memory Limit**: No explicit upper limit, but subject to system memory constraints
- **Type Safety**: All attribute types must be strictly enforced
- **Immutability**: Task `id` cannot be changed after creation

### Business Constraints
- **Unique IDs**: No two Tasks may share the same `id`
- **Required Title**: Every Task must have a non-empty `title`
- **Binary Status**: Completion status is strictly boolean (true/false)

## Data Operations

### Create Operation
- **Action**: Add a new Task to the TaskList
- **Input**: title (required), description (optional)
- **Process**:
  1. Validate input parameters
  2. Generate unique ID
  3. Set completion status to false
  4. Add to TaskList
- **Output**: The created Task with assigned ID

### Read Operations
- **Get All**: Retrieve all Tasks in the TaskList
- **Get by ID**: Retrieve a specific Task by its ID
- **Filter by Status**: Retrieve all Tasks with specific completion status
- **Search**: Retrieve Tasks that match title or description patterns

### Update Operation
- **Action**: Modify existing Task attributes
- **Input**: ID (required), title (optional), description (optional)
- **Process**:
  1. Verify Task with given ID exists
  2. Apply changes to specified fields
  3. Preserve unchanged fields
- **Output**: The updated Task

### Delete Operation
- **Action**: Remove a Task from the TaskList
- **Input**: ID (required)
- **Process**:
  1. Verify Task with given ID exists
  2. Remove Task from collection
  3. Maintain collection integrity
- **Output**: Confirmation of deletion

## Data Integrity

### Consistency Rules
- **Atomic Operations**: Each operation on the TaskList maintains consistency
- **No Orphaned References**: After deletion, no references to the deleted Task exist
- **State Validation**: All Tasks maintain valid states per defined constraints

### Error Handling
- **Validation Failures**: Operations that violate constraints return descriptive error messages
- **Reference Errors**: Attempts to access non-existent Tasks result in appropriate error responses
- **Type Mismatches**: Incorrect data types result in validation errors before processing

## Performance Considerations

### Retrieval Efficiency
- **Indexing**: TaskList supports O(1) retrieval by ID
- **Listing**: Full listing performance scales linearly with Task count O(n)

### Memory Usage
- **Efficient Storage**: Each Task stores only required attributes
- **Garbage Collection**: Removed Tasks are eligible for memory cleanup