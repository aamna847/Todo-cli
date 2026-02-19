# Data Model for Todo CLI App

## Task Entity

### Fields
- `id`: int, auto-incrementing unique identifier
- `title`: str, required task title (non-empty)
- `description`: str, optional task description (can be empty)
- `complete`: bool, completion status (default False)

### Relationships
- None (standalone entity)

### Validation Rules
- `id` must be unique within the task list
- `title` must not be empty or None
- `id` must be positive integer
- `complete` must be boolean value

### State Transitions
- `complete` field can transition from False to True (mark complete)
- `complete` field can transition from True to False (mark incomplete)