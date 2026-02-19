---
id: 006
title: add-multi-task-loop
stage: green
date: 2026-02-17
surface: agent
model: qwen-code
feature: todo-advanced-intelligent
branch: main
user: RB TECH
command: /sp.implement (enhancement)
labels: ["enhancement", "usability", "multi-add", "add-task"]
links:
  spec: specs_history/005-todo-advanced-intelligent-spec.md
  plan: specs_history/006-todo-advanced-intelligent-plan.md
  tasks: specs_history/007-todo-advanced-intelligent-tasks.md
  ticket: null
  adr: null
  pr: null
files:
  - src/main.py
tests:
  - null
---

## Prompt

Add a multi-add loop to option 1 (Add Task) so users can add multiple tasks sequentially without returning to the main menu each time. After adding each task, ask "Add another task? (y/n):" and continue if 'y'.

## Response snapshot

Successfully implemented multi-task add loop in handle_add_task():

**Changes Made:**
- Modified handle_add_task() in src/main.py to wrap add prompts in a while loop
- After each task is added, asks "Add another task? (y/n):"
- If 'y' or 'yes': continues to add another task
- If 'n' or any other input: exits loop and returns to main menu
- All existing input validations and prompts remain unchanged
- No other files modified

**User Experience:**
- Users can now add 1, 2, 3, or more tasks in one session
- Each task goes through the full input flow (title, description, priority, tags, due_date, recurrence)
- After each task, confirmation is shown with task details
- Clean exit message when returning to main menu

## Outcome

- ✅ Impact: Improved usability for batch task entry
- 🧪 Tests: Ready for manual testing - add multiple tasks in one go
- 📁 Files: 1 file modified (src/main.py)
- 🔁 Next prompts: Test adding 3+ tasks sequentially
- 🧠 Reflection: Simple while loop enhancement, no breaking changes

## Evaluation notes (flywheel)

- Failure modes observed: None - straightforward enhancement
- Graders run and results (PASS/FAIL): N/A - manual testing pending
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Test adding multiple tasks with various due dates and recurrence settings
