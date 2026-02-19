# Tasks: Todo Advanced Intelligent Features

**Input**: Design documents from `specs_history/005-todo-advanced-intelligent-spec.md`, `specs_history/006-todo-advanced-intelligent-plan.md`
**Prerequisites**: plan.md (required), spec.md (required)
**Tests**: Tests are OPTIONAL - not included unless explicitly requested

**Organization**: Tasks are organized by implementation phases from the plan. Each phase builds on the previous one.

## Format: `[ID] [P?] [Story?] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which feature area this task belongs to (e.g., [RECURRENCE], [REMINDER], [MENU])
- Include exact file paths in descriptions

## Path Conventions

- Single project: `src/`, at repository root
- Paths shown below assume existing intermediate codebase structure

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Verify project structure and dependencies

- [x] T001 Verify Python 3.13+ environment and stdlib availability (datetime, calendar, webbrowser)
- [x] T002 [P] Review existing codebase structure in src/ directory
- [x] T003 [P] Backup current working code (git commit or manual backup)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Extend Task model - MUST be complete before ANY advanced features

**⚠️ CRITICAL**: No advanced feature work can begin until this phase is complete

- [x] T004 [P] Update import in src/todo.py: change `from datetime import date` to `from datetime import date, datetime`
- [x] T005 [P] Add `import calendar` to src/todo.py for month-end date handling
- [x] T006 Update Task dataclass in src/todo.py:
  - Change `due_date: Optional[date]` to `due_date: Optional[datetime]`
  - Add `recurrence: str = "none"` field
  - Add `recurrence_interval: int = 1` field
  - Add `last_rescheduled: Optional[datetime] = None` field
- [x] T007 Update add_task() in src/todo.py to initialize new fields with defaults
- [x] T008 Update update_task() in src/todo.py to handle new fields (allow None for optional updates)

**Checkpoint**: Foundation ready - Task model extended with advanced fields

---

## Phase 3: Due Date with Time Input (Priority: High) 🎯

**Goal**: Users can set due dates with time in YYYY-MM-DD HH:MM format

**Independent Test**: Can add task with due date "2026-02-17 14:30" and see it stored as datetime

### Implementation for Due Date with Time

- [x] T009 [RECURRENCE] Create helper function `parse_due_date()` in src/todo.py:
  - Accept string in "YYYY-MM-DD HH:MM" or "YYYY-MM-DD" format
  - Return datetime object (default time to 23:59 if only date provided)
  - Raise ValueError on invalid format
- [x] T010 [RECURRENCE] Update add_task() in src/todo.py:
  - Replace date.fromisoformat() call with parse_due_date() function
  - Accept datetime for due_date parameter
- [x] T011 [RECURRENCE] Update update_task() in src/todo.py:
  - Replace date.fromisoformat() call with parse_due_date() function
  - Accept datetime for due_date_str parameter
- [x] T012 [RECURRENCE] Update get_task_details_from_user() in src/cli.py:
  - Change prompt to "Enter due date (YYYY-MM-DD HH:MM) or press Enter to skip"
  - Show format hint to user
- [x] T013 [RECURRENCE] Update get_update_details_from_user() in src/cli.py:
  - Add due date input prompt with datetime format
  - Allow skipping by pressing Enter

**Checkpoint**: Due date with time input complete - can set and parse datetime

---

## Phase 4: Recurrence Input (Priority: High)

**Goal**: Users can set recurrence type and interval when adding/updating tasks

**Independent Test**: Can add task with recurrence "weekly" and interval 2

### Implementation for Recurrence Input

- [x] T014 [RECURRENCE] Create helper function `validate_recurrence()` in src/todo.py:
  - Check recurrence is one of: "none", "daily", "weekly", "monthly", "yearly"
  - Return True/False
- [x] T015 [RECURRENCE] Create helper function `validate_recurrence_interval()` in src/todo.py:
  - Check interval is positive integer (>= 1)
  - Return True/False
- [x] T016 [RECURRENCE] Update add_task() signature in src/todo.py:
  - Add `recurrence: str = "none"` parameter
  - Add `recurrence_interval: int = 1` parameter
  - Validate recurrence and interval before creating task
- [x] T017 [RECURRENCE] Update update_task() in src/todo.py:
  - Add optional `recurrence` and `recurrence_interval` parameters
  - Allow updating these fields
- [x] T018 [RECURRENCE] Update get_task_details_from_user() in src/cli.py:
  - Add recurrence type menu (1=none, 2=daily, 3=weekly, 4=monthly, 5=yearly)
  - Add recurrence interval input (default 1)
  - Return recurrence and recurrence_interval
- [x] T019 [RECURRENCE] Update get_update_details_from_user() in src/cli.py:
  - Add option to modify recurrence settings
  - Show current recurrence and allow change

**Checkpoint**: Recurrence input complete - can set recurrence type and interval

---

## Phase 5: Recurrence Auto-Reschedule Logic (Priority: High) 🎯

**Goal**: Marking recurring task complete creates new task instance with advanced due_date

**Independent Test**: Create weekly recurring task, mark complete, verify new task created with due_date +7 days

### Implementation for Recurrence Auto-Reschedule

- [x] T020 [RECURRENCE] Create `calculate_next_due_date()` function in src/todo.py:
  - Input: current due_date (datetime), recurrence (str), interval (int)
  - Handle daily: due_date + timedelta(days=interval)
  - Handle weekly: due_date + timedelta(weeks=interval)
  - Handle monthly: advance month using calendar.monthrange() for overflow
  - Handle yearly: advance year, handle leap year (Feb 29 → Feb 28)
  - Return new datetime
- [x] T021 [RECURRENCE] Create `reschedule_task()` function in src/todo.py:
  - Input: original task, current datetime
  - Calculate new due_date using calculate_next_due_date()
  - Create new Task with new ID, same properties, advanced due_date
  - Set last_rescheduled on new task
  - Append to tasks list
  - Return new task
- [x] T022 [RECURRENCE] Update mark_complete() in src/todo.py:
  - After toggling complete, check if task.recurrence != "none"
  - If yes, call reschedule_task() to create new instance
  - Print message: "Recurring task rescheduled. New task ID: X"

**Checkpoint**: Recurrence auto-reschedule complete - recurring tasks create new instances on completion

---

## Phase 6: Overdue Detection and Visual Markers (Priority: Medium)

**Goal**: Overdue tasks display [OVERDUE] indicator in list view

**Independent Test**: Create task with past due date, verify [OVERDUE] shows in list

### Implementation for Overdue Detection

- [x] T023 [REMINDER] Create `is_overdue()` helper function in src/todo.py:
  - Input: task
  - Return True if task.due_date < datetime.now() and task.complete == False
- [x] T024 [REMINDER] Update display_tasks() in src/cli.py:
  - Check each task with is_overdue()
  - Add [OVERDUE] indicator before other indicators
  - Ensure [OVERDUE] takes precedence over [R: type]
- [x] T025 [REMINDER] Update sort_tasks() in src/sorters.py:
  - When sorting by due date, overdue tasks sort before other pending
  - Within overdue: sort by how overdue (most overdue first)

**Checkpoint**: Overdue detection complete - overdue tasks marked and sorted correctly

---

## Phase 7: Reminder Check Mechanism (Priority: Medium)

**Goal**: App checks for tasks due soon or overdue after each command

**Independent Test**: Create task due in 2 minutes, wait, verify reminder check identifies it

### Implementation for Reminder Check

- [x] T026 [REMINDER] Create `check_reminders()` function in src/todo.py:
  - Scan all tasks where complete == False
  - Calculate time_until_due = task.due_date - datetime.now()
  - Identify "due soon": 0 < time_until_due <= 5 minutes
  - Identify "overdue": task.due_date < datetime.now()
  - Return tuple: (due_soon_list, overdue_list)
- [x] T027 [REMINDER] Add global state in src/main.py:
  - `reminder_enabled: bool = True`
  - `dismissed_reminders: set = set()` for dismissed task IDs
- [x] T028 [REMINDER] Integrate check_reminders() into main loop in src/main.py:
  - Call after each user command (before showing menu)
  - Only if reminder_enabled is True
  - Pass results to print_reminders()

**Checkpoint**: Reminder check mechanism complete - app scans for due/overdue tasks

---

## Phase 8: Console Alerts and Browser Notifications (Priority: Medium) 🎯

**Goal**: Users see reminder alerts for due/overdue tasks

**Independent Test**: Create task due now, verify console alert displays

### Implementation for Console Alerts

- [x] T029 [REMINDER] Create `print_reminders()` function in src/cli.py:
  - Input: due_soon_list, overdue_list
  - For each in due_soon: print "⏰ REMINDER: '{title}' is due soon!"
  - For each in overdue: print "⚠️ OVERDUE: '{title}'"
  - Skip if task.id in dismissed_reminders set
- [x] T030 [REMINDER] Add "Dismiss Reminders" option in main menu in src/main.py:
  - New menu option (e.g., 11)
  - Handler: clear dismissed_reminders set, print "Reminders dismissed"
- [x] T031 [REMINDER] Add `browser_notifications_enabled: bool = False` setting in src/main.py
- [x] T032 [REMINDER] Create `send_browser_notification()` function in src/cli.py:
  - Use webbrowser.open() with data URI
  - HTML message: "Task '{title}' is due now!"
  - Only if browser_notifications_enabled is True
- [x] T033 [REMINDER] Add "Toggle Browser Notifications" menu option in src/main.py:
  - Toggle browser_notifications_enabled on/off
  - Display current status

**Checkpoint**: Console alerts complete - users see reminders for due/overdue tasks

---

## Phase 9: Menu Enhancements (Priority: Low)

**Goal**: Users can view upcoming/overdue tasks separately and toggle reminders

**Independent Test**: Click "View Overdue", see only overdue tasks; toggle reminders off, alerts stop

### Implementation for Menu Enhancements

- [x] T034 [MENU] Create `view_upcoming_tasks()` handler in src/main.py:
  - Filter tasks due within next 7 days (pending only)
  - Use display_tasks() to show results
- [x] T035 [MENU] Create `view_overdue_tasks()` handler in src/main.py:
  - Filter tasks that are overdue (pending only)
  - Use display_tasks() to show results
- [x] T036 [MENU] Create `toggle_reminder_checks()` handler in src/main.py:
  - Toggle reminder_enabled on/off
  - Print current status: "Reminder checks enabled/disabled"
- [x] T037 [MENU] Update show_menu() in src/main.py:
  - Add "11. View upcoming tasks"
  - Add "12. View overdue tasks"
  - Add "13. Toggle reminder checks"
  - Add "14. Toggle browser notifications" (if browser notifications implemented)
- [x] T038 [MENU] Update menu_options dict in src/main.py:
  - Map new menu options to handlers

**Checkpoint**: Menu enhancements complete - users can view upcoming/overdue separately

---

## Phase 10: Edge Case Handling and Testing (Priority: Low)

**Goal**: All edge cases handled, integration testing complete

**Independent Test**: Test monthly recurrence on Jan 31, yearly on Feb 29, invalid intervals

### Implementation for Edge Cases

- [x] T039 [RECURRENCE] Add edge case handling in calculate_next_due_date():
  - Monthly: Jan 31 → Feb 28/29 → Mar 31 (use calendar.monthrange())
  - Yearly: Feb 29 → Feb 28 in non-leap years
  - Test with multiple edge cases
- [x] T040 [RECURRENCE] Add warning in add_task() if recurrence set without due_date:
  - Print "Warning: Recurrence without due date may not work as expected"
- [x] T041 [REMINDER] Add reminder cooldown (optional):
  - Don't repeat same reminder within 1 minute
  - Track last_reminder_time per task
- [x] T042 [MENU] Add reminder status to menu header in show_menu():
  - Show "Reminder checks: ON/OFF" in menu header
- [ ] T043 Test all 25 acceptance criteria from spec 005
- [ ] T044 Test no regression in basic CRUD and intermediate features

**Checkpoint**: All edge cases handled, full integration complete

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Documentation and final validation

- [ ] T045 [P] Update docstrings in src/todo.py for new functions
- [ ] T046 [P] Add inline comments for complex recurrence logic
- [ ] T047 [P] Run full application test: add recurring task, set due date, wait for reminder
- [ ] T048 [P] Verify all validation gates from plan 006 pass

---

## Dependencies & Execution Order

### Phase Dependencies

- **Phase 1 (Setup)**: No dependencies - can start immediately
- **Phase 2 (Foundational)**: BLOCKS all other phases - Task model must be extended first
- **Phase 3 (Due Date Time)**: Depends on Phase 2
- **Phase 4 (Recurrence Input)**: Depends on Phase 2
- **Phase 5 (Recurrence Reschedule)**: Depends on Phases 2, 3, 4
- **Phase 6 (Overdue Detection)**: Depends on Phase 2
- **Phase 7 (Reminder Check)**: Depends on Phase 6
- **Phase 8 (Console Alerts)**: Depends on Phase 7
- **Phase 9 (Menu Enhancements)**: Depends on Phases 5, 6, 7, 8
- **Phase 10 (Edge Cases)**: Depends on all previous phases

### Within Each Phase

- Tasks marked [P] can run in parallel (different files, no dependencies)
- Sequential tasks must complete in order within phase

### Parallel Opportunities

- **Phase 1**: All tasks can run in parallel
- **Phase 2**: T004, T005 can run in parallel; T006 depends on T004/T005 completion
- **Phase 3**: T009 can run in parallel with T010/T011 updates (different functions)
- **Phase 4**: T014, T015 can run in parallel
- **Phase 6**: T023, T024 can run in parallel; T025 depends on T024
- **Phase 8**: T029, T031 can run in parallel

---

## Parallel Example: Phase 2 (Foundational)

```bash
# Run these in parallel first:
Task: "T004 Update import in src/todo.py"
Task: "T005 Add import calendar to src/todo.py"

# Then run sequentially:
Task: "T006 Update Task dataclass"
Task: "T007 Update add_task()"
Task: "T008 Update update_task()"
```

---

## Implementation Strategy

### MVP First (Phases 2-5 Only)

1. Complete Phase 1-2: Model extension
2. Complete Phase 3: Due date with time
3. Complete Phase 4: Recurrence input
4. Complete Phase 5: Recurrence auto-reschedule
5. **STOP and VALIDATE**: Test recurring task creation and rescheduling
6. Deploy/demo if ready

### Incremental Delivery

1. Complete Phases 1-5 → Recurring tasks with auto-reschedule ready
2. Add Phase 6-7 → Overdue detection and reminder checks
3. Add Phase 8 → Console alerts
4. Add Phase 9 → Menu enhancements
5. Add Phase 10 → Edge cases and polish
6. Each phase adds value without breaking previous phases

---

## Notes

- [P] tasks = different files, no dependencies, can run in parallel
- [RECURRENCE], [REMINDER], [MENU] labels map task to feature area
- Each phase should be independently testable
- Commit after each phase or logical group
- Stop at checkpoints to validate independently
- Avoid: vague tasks, same file conflicts, skipping foundational phase

## Task Summary

- **Total Tasks**: 48
- **Phase 1 (Setup)**: 3 tasks
- **Phase 2 (Foundational)**: 5 tasks (BLOCKING)
- **Phase 3 (Due Date Time)**: 5 tasks
- **Phase 4 (Recurrence Input)**: 6 tasks
- **Phase 5 (Recurrence Reschedule)**: 3 tasks
- **Phase 6 (Overdue Detection)**: 3 tasks
- **Phase 7 (Reminder Check)**: 3 tasks
- **Phase 8 (Console Alerts)**: 5 tasks
- **Phase 9 (Menu Enhancements)**: 5 tasks
- **Phase 10 (Edge Cases)**: 5 tasks
- **Phase N (Polish)**: 4 tasks
