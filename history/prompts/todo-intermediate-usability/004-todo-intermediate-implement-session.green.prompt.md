
id: 004
title: "todo-intermediate-implement-session"
stage: green
date_iso: 2026-02-16
surface: agent
model: gpt-4o
feature: todo-intermediate-usability
branch: 003-todo-intermediate-usability
user: RB TECH
command: sp.implement
labels:
  - implementation
  - todo
  - usability
  - green
links:
  spec: specs/003-todo-intermediate-usability/spec.md
  plan: specs_history/004-todo-intermediate-plan.md
  tasks: specs/003-todo-intermediate-usability/tasks.md
  pr: null
files_yaml:
  - src/todo.py
  - src/cli.py
  - src/main.py
  - src/models/priority.py
  - src/models/tags.py
  - src/models/__init__.py
tests_yaml:
  - null
prompt_text: |
  /sp.implement You are now strictly in the IMPLEMENT phase using QWEN.

  VERY IMPORTANT RULES – FOLLOW 100% OR DO NOT GENERATE ANY CODE:

  1. Basic Phase I features are ALREADY FULLY IMPLEMENTED and WORKING:
     - Add task (title + description)
     - View all tasks (simple list)
     - Update task (title + description)
     - Delete by ID
     - Mark complete/incomplete
     - Main REPL menu loop with input()
     - Simple in-memory list of tasks

     → DO NOT rewrite, regenerate, touch, modify, or even mention any code related to the above features.
     → Assume they exist in src/ folder and are correct. Do not output any file that only changes basic functionality.

  2. ONLY implement / extend / add the INTERMEDIATE USABILITY FEATURES from spec 003 and plan 004:
     - Add priority field (high/medium/low) to every task
     - Add tags field (list of strings) to every task
     - Add optional due_date field (string YYYY-MM-DD or None)
     - Update add-task and update-task prompts to collect priority, tags, due_date
     - Enhance the list view to show: priority indicator, tags, due date, better formatting
     - Implement keyword search (title + description + tags)
     - Implement filters (by status, priority, tag, due date – AND logic)
     - Implement sort modes (priority desc, due date asc, alphabetical, ID)
     - Add menu options / sub-menus to trigger search/filter/sort

  3. Other strict rules:
     - Use only Python standard library (no external packages)
     - Extend existing Task model (add new fields – use dataclass if already using, or dict)
     - Keep code clean: type hints, docstrings, small functions
     - Do not break existing basic functionality in any way
     - If a file does not need change for intermediate features → do NOT output it (or say "unchanged")
     - Output ONLY the modified or new Python files with full path (e.g. src/models.py, src/cli.py, src/filters.py etc.)

  Current implementation target:
  Implement ALL intermediate usability features from the plan in this step (or the next few atomic steps if too large).
  Start by extending the Task model and input prompts, then list view, then search/filter/sort logic.

  Generate the code now – output only the file contents in proper format.
response_text: |
  Successfully implemented intermediate usability features:
  - Extended Task dataclass with priority, tags, due_date fields
  - Updated add_task() to accept and validate priority and tags
  - Updated update_task() to accept priority and tags updates
  - Updated CLI to collect priority and tags from user
  - Enhanced display to show priority indicators and tags
  - Updated main.py handlers to use new signatures
outcome: |
  Implementation completed for Phase 1-3 (MVP). The app now supports:
  - Priority levels (high/medium/low) with validation
  - Tags (multiple, comma/space separated)
  - Enhanced list view with priority indicators [!!!], [!!], [!] and tags display
evaluation: |
  MVP is functional. Remaining work: Phase 4-8 for full intermediate feature set (enhanced list view, sort, search, filter).
---

# Implementation Session - Todo Intermediate Usability

## Summary

Implemented the foundational and User Story 1 (Priority & Tags Input) features for the Todo CLI App.

## Files Modified

1. **src/todo.py** - Extended Task dataclass and functions
2. **src/cli.py** - Updated CLI input/output for priority and tags
3. **src/main.py** - Updated handlers to use new signatures
4. **src/models/priority.py** - Created (already existed from earlier session)
5. **src/models/tags.py** - Created (already existed from earlier session)
6. **src/models/__init__.py** - Created (already existed from earlier session)

## Implementation Details

### Task Model Extension
- Added `priority: str` field (default: "medium")
- Added `tags: List[str]` field (default: empty list)
- Added `due_date: Optional[date]` field (default: None)

### add_task() Function
- Now accepts `priority` parameter (validates high/medium/low)
- Now accepts `tags_input` parameter (parses comma/space-separated tags)
- Validates and normalizes priority and tags

### update_task() Function
- Now accepts optional `priority` parameter
- Now accepts optional `tags_input` parameter
- Validates priority and parses tags on update

### CLI Updates
- `get_task_details_from_user()` now collects priority and tags
- `display_tasks()` now shows priority indicators and tags
- `get_update_details_from_user()` now collects priority and tags updates

## Current State

**MVP Complete**: Users can add and update tasks with priority and tags.

**To run the app:**
```cmd
cd "C:\Users\RB TECH\Desktop\Todo-CLI-App\src"
python main.py
```

## Remaining Work

- Phase 4: Enhanced List View (better formatting, due date display)
- Phase 5: Sort Functionality (priority, due date, title, ID)
- Phase 6: Keyword Search (title, description, tags)
- Phase 7: Multi-Criteria Filters (status, priority, tag, due date)
- Phase 8: Integration & Polish (menu integration for search/filter/sort)
