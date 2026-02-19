# Todo App Phase I – Detailed Specification

## 1. Reference Documents List:
- Constitution: constitution.md (this spec is 100% subordinate to it)
- Original project description: Todo In-Memory Python Console App with 5 basic features

## 2. Project Overview
This is a command-line interface (CLI) application for managing personal tasks in memory. The application allows users to add, view, update, delete, and mark tasks as complete. The data is stored only in memory and will be lost when the program exits. This is Phase I of the application with basic functionality.

## Clarifications
### Session 2026-02-14
- Q: What are the performance expectations for operations? → A: All operations (add, view, update, delete, mark complete) should complete in under 1 second
- Q: How should the system behave after displaying an error message? → A: The system should return to the main menu after displaying the error message
- Q: How should long descriptions be truncated in the view task list? → A: The application should truncate descriptions to 50 characters with an ellipsis (...)

## 3. Phase Scope & Constraints
- Clearly state: This is Phase I – in-memory storage ONLY. Data is lost on program exit. No persistence of any kind allowed.
- Technology constraints: Python 3.13+, standard library only for core logic, UV for project/dependency management (but no runtime deps).
- Development rule: No manual coding. All code generated via QWEN in later /implement steps.

## 4. Functional Requirements – The 5 Mandatory Features

### 4.1 Add Task
- Description: Allow users to add new tasks to the list with a title and optional description
- User story: As a user, I want to add tasks so that I can keep track of what I need to do
- Acceptance criteria:
  1. User can enter a task title and description
  2. System validates that title is not empty
  3. System assigns a unique sequential ID starting from 1
  4. Task is added to the in-memory list
  5. System shows confirmation message with the new task ID
  6. Empty title results in error message
  7. System displays the newly added task with its ID and status

### 4.2 View Task List
- Description: Display all tasks with their ID, title, description, and completion status
- User story: As a user, I want to view all tasks so that I can see what I need to do
- Acceptance criteria:
  1. System displays all tasks in the list
  2. Each task shows ID, title, description (truncated if long), and status ([ ] or [x])
  3. Empty list shows appropriate message
  4. Format is clear and readable using aligned text
  5. Status indicator shows [ ] for incomplete and [x] for complete
  6. Task IDs are displayed consistently

### 4.3 Update Task
- Description: Allow users to modify the title or description of an existing task
- User story: As a user, I want to update tasks so that I can keep them accurate and relevant
- Acceptance criteria:
  1. User provides a valid task ID
  2. System validates that the ID exists in the list
  3. User can update the title and/or description
  4. System validates that the new title is not empty
  5. Task is updated in the in-memory list
  6. Invalid ID results in error message
  7. Empty title results in error message
  8. System confirms the update was successful

### 4.4 Delete Task
- Description: Allow users to remove tasks from the list
- User story: As a user, I want to delete tasks so that I can remove completed or irrelevant items
- Acceptance criteria:
  1. User provides a valid task ID
  2. System validates that the ID exists in the list
  3. Task is removed from the in-memory list
  4. System confirms deletion was successful
  5. Invalid ID results in error message
  6. System shows updated task list after deletion

### 4.5 Mark as Complete
- Description: Allow users to mark tasks as complete or incomplete
- User story: As a user, I want to mark tasks as complete so that I can track my progress
- Acceptance criteria:
  1. User provides a valid task ID
  2. System validates that the ID exists in the list
  3. Task status is toggled between complete and incomplete
  4. System confirms the status change was successful
  5. Invalid ID results in error message
  6. System shows updated task list with correct status indicators
  7. Status is displayed as [x] when complete and [ ] when incomplete

## 5. Non-Functional Requirements
- Console application: text-based menu loop using input()
- Clean code: meaningful variable/function names, docstrings, type hints where helpful, modular structure
- Error handling: validate all inputs (non-empty title, valid integer ID, etc.); show friendly error messages; return to main menu after displaying error message
- Performance: all operations (add, view, update, delete, mark complete) should complete in under 1 second
- Project structure: /src folder with Python files (suggested: main.py, todo.py or models.py + cli.py)
- No external packages at runtime

## 6. User Interface Flow (high-level only)
The application presents a simple numbered menu loop:
1. Add task
2. View tasks
3. Update task
4. Delete task
5. Mark complete/incomplete
6. Exit

## 7. Data Model (minimal)
- Each task has: id (int, auto-increment), title (str), description (str), complete (bool, default False)
- Storage: single in-memory list of dicts or simple class instances

## 8. Out-of-Scope for Phase I (explicitly forbid)
- Persistence (file saving, JSON, pickle, database, or any form of data that survives program restart)
- Authentication, users, priorities, due dates, categories, sorting, filtering, search
- Colors, GUI, web interface
- Unit tests, pytest, linting requirements, CI/CD
- External libraries beyond Python standard library
- Advanced data structures (only basic list/dict or simple classes)

## 9. Success Criteria for This Spec
- When all 5 features are implemented, the console app must demonstrate all demo points listed in deliverables
- Judges will review: constitution → this spec → plan → tasks → generated code → running app

## 10. Spec Metadata
- Spec ID: 001
- Version: 1.0
- References constitution version: 1.0
- Created for Phase: I
- Next step in workflow: Generate implementation plan based on this spec