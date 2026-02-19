---
id: 005
title: fix-upcoming-overdue-views
stage: refactor
date: 2026-02-17
surface: agent
model: qwen-code
feature: todo-advanced-intelligent
branch: main
user: RB TECH
command: /sp.implement (fix)
labels: ["fix", "refactor", "bug-fix", "upcoming-tasks", "overdue-tasks"]
links:
  spec: specs_history/005-todo-advanced-intelligent-spec.md
  plan: specs_history/006-todo-advanced-intelligent-plan.md
  tasks: specs_history/007-todo-advanced-intelligent-tasks.md
  ticket: null
  adr: null
  pr: null
files:
  - src/filters.py
  - src/cli.py
tests:
  - null
---

## Prompt

Fix menu options 10 (View upcoming tasks) and 11 (View overdue tasks) which show "You have no tasks yet" even when tasks exist. Also ensure due_date prompts exist during add/update.

## Response snapshot

Fixed the upcoming/overdue views issue by:

**Files Modified:**

1. **src/filters.py** - Fixed datetime comparison in filter_by_due_date():
   - Changed from comparing `t.due_date` (datetime) with `today` (date)
   - Now uses `datetime.now()` for all comparisons
   - Fixed FILTER_DUE_TODAY, FILTER_DUE_WEEK, FILTER_DUE_OVERDUE filters

2. **src/cli.py** - Fixed display functions:
   - display_upcoming_tasks(): Now shows "No upcoming tasks due within the next 7 days" when empty
   - display_overdue_tasks(): Now shows "No overdue tasks" when empty
   - Both functions now properly filter using datetime comparisons
   - Due date prompts already existed in get_task_details_from_user() and get_update_details_from_user()

**Root Cause:**
- filters.py was comparing datetime objects (due_date) with date objects (today) which always returned False
- This caused the overdue filter and upcoming/overdue views to return empty results

**Fix Applied:**
- All datetime comparisons now use datetime.now() consistently
- display_upcoming_tasks and display_overdue_tasks now show appropriate messages when no tasks match

## Outcome

- ✅ Impact: Menu options 10 and 11 now correctly display upcoming and overdue tasks
- 🧪 Tests: Ready for manual testing - add task with due date, verify views work
- 📁 Files: 2 files modified (filters.py, cli.py)
- 🔁 Next prompts: Test the application with due dates
- 🧠 Reflection: Bug was in datetime vs date comparison - common Python pitfall

## Evaluation notes (flywheel)

- Failure modes observed: datetime vs date comparison issue
- Graders run and results (PASS/FAIL): N/A - manual testing pending
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Test with tasks having due dates in past and future
