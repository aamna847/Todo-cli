# Todo App Phase I – Implementation Tasks

## Feature: Todo CLI App with 5 basic features

**Feature ID**: 001-todo-cli-app  
**Created**: 2026-02-14  
**Status**: Ready for Implementation

## Phase 1: Project Setup & Data Model

**Goal**: Set up project structure, define task data model, implement in-memory storage

- [X] T001 Create project directory structure with /src folder
- [X] T002 [P] Create pyproject.toml with Python 3.13+ requirement and UV setup
- [X] T003 [P] Create README.md with project overview and setup instructions
- [X] T004 Create /src/__init__.py
- [X] T005 Create /src/todo.py with Task dataclass definition
- [X] T006 Implement in-memory task storage as global list in /src/todo.py
- [X] T007 Create requirements.txt (even if empty)

## Phase 2: Core Task Operations (Add + View first — foundational read/write)

**Goal**: Implement adding tasks with validation and viewing all tasks with proper formatting

- [X] T008 [P] [US1] Implement add_task function in /src/todo.py with validation
- [X] T009 [P] [US2] Implement view_tasks function in /src/todo.py
- [X] T010 [P] Create /src/cli.py with input handling functions
- [X] T011 [US1] Create CLI function to get task details from user in /src/cli.py
- [X] T012 [US2] Create CLI function to display tasks in a formatted way in /src/cli.py

## Phase 3: Mutation Operations (Update + Delete)

**Goal**: Implement updating and deleting tasks with proper validation and error handling

- [X] T013 [P] [US3] Implement update_task function in /src/todo.py with validation
- [X] T014 [P] [US4] Implement delete_task function in /src/todo.py with validation
- [X] T015 [US3] Create CLI function to get update details from user in /src/cli.py
- [X] T016 [US4] Create CLI function to get task ID for deletion in /src/cli.py

## Phase 4: Status Management (Mark Complete)

**Goal**: Implement toggling task completion status with validation

- [X] T017 [US5] Implement mark_complete function in /src/todo.py
- [X] T018 [US5] Create CLI function to get task ID and completion status in /src/cli.py

## Phase 5: CLI Menu Loop & Polish (input validation, error messages, clean exit)

**Goal**: Implement main menu loop, error handling, input validation, and clean user experience

- [X] T019 Create /src/main.py with main application entry point
- [X] T020 Implement main menu loop in /src/main.py with options 1-6
- [X] T021 Add error handling for invalid user inputs in /src/cli.py
- [X] T022 Implement proper error messages that return to main menu in /src/cli.py
- [X] T023 Add input validation for all user inputs across all modules
- [X] T024 Ensure all operations complete in under 1 second as per spec
- [X] T025 Test complete workflow: add, view, update, delete, mark complete, exit

## Dependencies

- T008 depends on T005 (add_task needs Task dataclass)
- T009 depends on T006 (view_tasks needs storage)
- T013 depends on T005 (update_task needs Task dataclass)
- T014 depends on T006 (delete_task needs storage)
- T017 depends on T006 (mark_complete needs storage)
- T019 depends on all previous phases (main needs all functionality)
- T020 depends on T010-T018 (menu needs all CLI functions)

## Parallel Execution Examples

**Within US1 (Add Task)**:
- T008 [US1] Implement add_task function
- T011 [US1] Create CLI function to get task details

**Within US2 (View Task List)**:
- T009 [US2] Implement view_tasks function
- T012 [US2] Create CLI function to display tasks

## Implementation Strategy

1. **MVP First**: Complete Phase 1 and 2 to have a basic working app that can add and view tasks
2. **Incremental Delivery**: After each phase, test the functionality before moving to the next
3. **Error Handling**: Add error handling gradually, starting with core functionality
4. **Performance**: Optimize for the <1 second requirement in the final phase

## Independent Test Criteria

**US1 (Add Task)**: User can add a task with title and description, see confirmation with ID, and verify it appears in the task list
**US2 (View Task List)**: User can see all tasks with ID, title, description, and status indicator ([ ] or [x])
**US3 (Update Task)**: User can update an existing task's title or description by providing a valid ID
**US4 (Delete Task)**: User can remove a task by providing a valid ID and see confirmation
**US5 (Mark Complete)**: User can toggle a task's completion status by providing a valid ID and see confirmation