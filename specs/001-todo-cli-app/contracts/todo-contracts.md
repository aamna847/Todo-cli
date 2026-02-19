# Internal Function Contracts for Todo CLI App

## Task Management Functions

### add_task(title: str, description: str = "") -> dict
- Purpose: Adds a new task to the in-memory storage
- Parameters:
  - title: Non-empty string representing the task title
  - description: Optional string representing the task description
- Returns: Dictionary representing the created task with id, title, description, and complete status
- Side effects: Modifies the global task list by appending a new task
- Validation: Raises ValueError if title is empty

### view_tasks() -> list
- Purpose: Retrieves all tasks from in-memory storage
- Parameters: None
- Returns: List of task dictionaries
- Side effects: None

### update_task(task_id: int, title: str = None, description: str = None) -> dict
- Purpose: Updates an existing task's title and/or description
- Parameters:
  - task_id: Integer representing the ID of the task to update
  - title: Optional string for new title
  - description: Optional string for new description
- Returns: Updated task dictionary
- Side effects: Modifies the specified task in the global task list
- Validation: Raises ValueError if task_id doesn't exist or if title is empty

### delete_task(task_id: int) -> bool
- Purpose: Removes a task from in-memory storage
- Parameters:
  - task_id: Integer representing the ID of the task to delete
- Returns: Boolean indicating success (True) or failure (False)
- Side effects: Removes the specified task from the global task list
- Validation: Raises ValueError if task_id doesn't exist

### mark_complete(task_id: int, complete: bool = True) -> dict
- Purpose: Updates the completion status of a task
- Parameters:
  - task_id: Integer representing the ID of the task to update
  - complete: Boolean representing the new completion status (default True)
- Returns: Updated task dictionary
- Side effects: Modifies the completion status of the specified task
- Validation: Raises ValueError if task_id doesn't exist