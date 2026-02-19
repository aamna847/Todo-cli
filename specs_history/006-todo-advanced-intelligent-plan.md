# Implementation Plan – Advanced Intelligent Features

## 1. Reference Documents
- Constitution: 2.1 intermediate (extended for advanced features)
- Detailed Spec: 005-todo-advanced-intelligent-spec.md
- Previous Plan: 004-todo-intermediate-plan.md (for context only)

## 2. Architectural Decisions for Advanced Features

### Task Model Extension
- Extend existing Task dataclass with:
  - `due_date: Optional[datetime]` — change from `date` to `datetime` for time-aware reminders; default None
  - `recurrence: str` — one of "none", "daily", "weekly", "monthly", "yearly"; default "none"
  - `recurrence_interval: int` — positive integer (default 1); only meaningful when recurrence != "none"
  - `last_rescheduled: Optional[datetime]` — tracks last auto-reschedule time; default None

### Reminder/Check Mechanism
- Synchronous check in main loop: scan for due/overdue tasks after each user command
- Alternative: `threading.Timer` for periodic background checks every 30-60 seconds
- Decision: start with synchronous loop check (simpler, no threading complexity); upgrade to Timer only if blocking becomes an issue

### Notification Strategy
- Console alerts: print statements with emoji indicators (⏰ REMINDER, ⚠️ OVERDUE)
- Browser notifications: optional `webbrowser.open()` with data URI showing alert message; disabled by default
- No OS-level notifications (no plyer, no win10toast, no external libs)

### Overdue Handling
- Visual marker: [OVERDUE] indicator in list view (takes precedence over other indicators)
- Sort priority: overdue tasks sort before other pending tasks when sorting by due date
- No automatic status change — user must manually mark complete

### Recurrence Logic
- Trigger: only when user marks task as complete (not on overdue detection)
- Action: create new Task instance with:
  - New auto-incremented ID
  - Same title, description, priority, tags
  - Same recurrence settings
  - due_date advanced by recurrence pattern and interval
  - `last_rescheduled` set to current datetime
- Original task remains in list as completed (preserves history)

### Integration Points
- `add_task()`: extend prompts to collect due_date (datetime) and recurrence settings
- `update_task()`: allow modifying due_date and recurrence
- `mark_complete()`: add recurrence auto-reschedule logic
- `print_task_list()`: display due_date with time, recurrence indicator, overdue marker
- Main loop: add reminder check after each command execution
- Menu: add "View Upcoming", "View Overdue", "Toggle Reminder Checks" options

## 3. Phased Implementation Order

### Phase 1: Extend Task Model with Advanced Fields
- **Goal**: Task dataclass supports due_date as datetime, recurrence, and recurrence_interval
- **Key Changes**:
  - Import `datetime` in models.py (in addition to `date`)
  - Update Task dataclass fields:
    - Change `due_date: Optional[date]` to `due_date: Optional[datetime]`
    - Add `recurrence: str` with default "none"
    - Add `recurrence_interval: int` with default 1
    - Add `last_rescheduled: Optional[datetime]` with default None
  - Update task creation in `add_task()` to initialize new fields with defaults
- **Dependencies**: Existing Task dataclass from intermediate phase
- **Complexity**: Low

### Phase 2: Update Add/Update Prompts for Due Date and Recurrence
- **Goal**: Users can set due_date with time and recurrence when adding/updating tasks
- **Key Changes**:
  - Extend `add_task()` prompt:
    - Ask for due_date: "Enter due date (YYYY-MM-DD HH:MM) or press Enter to skip"
    - Parse with `datetime.strptime()`; default to 23:59 if time omitted
    - Ask for recurrence type: menu (1=none, 2=daily, 3=weekly, 4=monthly, 5=yearly)
    - Ask for recurrence interval: positive integer (default 1)
  - Extend `update_task()` prompt:
    - Offer option to modify due_date and recurrence
    - Same input validation as add_task
  - Input validation:
    - Reject invalid date/time formats with clear error message
    - Enforce recurrence_interval >= 1
    - Warn if recurrence set without due_date (needs anchor date)
- **Dependencies**: Phase 1 (extended Task model)
- **Complexity**: Medium

### Phase 3: Implement Recurrence Auto-Reschedule Logic
- **Goal**: Marking a recurring task complete creates new task instance with advanced due_date
- **Key Changes**:
  - Create `reschedule_task()` function in services.py or tasks.py:
    - Input: original task, current datetime
    - Calculate new due_date based on recurrence pattern:
      - daily: `due_date + timedelta(days=recurrence_interval)`
      - weekly: `due_date + timedelta(weeks=recurrence_interval)`
      - monthly: use `calendar.monthrange()` to handle month-end overflow
      - yearly: advance year, handle leap year (Feb 29 → Feb 28)
    - Create new Task instance with new ID, same properties, advanced due_date
    - Set `last_rescheduled` on new task
    - Append new task to task list
  - Modify `mark_complete()`:
    - After toggling complete status, check if `recurrence != "none"`
    - If yes, call `reschedule_task()` to create new instance
- **Dependencies**: Phase 1 (recurrence fields), existing `mark_complete()` function
- **Complexity**: Medium

### Phase 4: Add Overdue Detection and Visual Markers
- **Goal**: Overdue tasks display [OVERDUE] indicator in list view
- **Key Changes**:
  - Create `is_overdue()` helper function:
    - Returns True if `due_date < datetime.now()` and `complete == False`
  - Modify `print_task_list()`:
    - Check each task with `is_overdue()`
    - Add [OVERDUE] indicator before other indicators
    - Ensure indicator takes precedence over recurrence/reminders
  - Update sort logic (if sorting by due date):
    - Overdue tasks sort before other pending tasks
    - Within overdue: sort by how overdue (most overdue first)
- **Dependencies**: Phase 1 (due_date as datetime), existing list view rendering
- **Complexity**: Low

### Phase 5: Implement Reminder Check Mechanism
- **Goal**: App periodically checks for tasks due soon or overdue
- **Key Changes**:
  - Create `check_reminders()` function:
    - Scan all pending tasks
    - Calculate `time_until_due = due_date - datetime.now()`
    - Identify "due soon": 0 < time_until_due <= 5 minutes
    - Identify "overdue": due_date < datetime.now()
    - Return list of tasks with reminders
  - Integrate into main loop:
    - Call `check_reminders()` after each user command
    - Store results in reminder state variable
  - Add reminder state management:
    - `reminder_enabled: bool` (default True)
    - `dismissed_reminders: set` of task IDs user has dismissed
- **Dependencies**: Phase 4 (overdue detection), existing main loop
- **Complexity**: Medium

### Phase 6: Add Console Alerts and Optional Browser Notifications
- **Goal**: Users see reminder alerts for due/overdue tasks
- **Key Changes**:
  - Create `print_reminders()` function:
    - For each task in reminder list:
      - Print "⏰ REMINDER: '{title}' is due now!" for due soon
      - Print "⚠️ OVERDUE: '{title}'" for overdue tasks
    - Display after command output, before menu
  - Add "Dismiss Reminders" menu option:
    - Clears current reminders for this session
    - Does not modify task data
  - Optional browser notification:
    - Add `browser_notifications_enabled: bool` setting (default False)
    - If enabled, call `webbrowser.open()` with data URI showing alert
    - Data URI: simple HTML page with reminder message
- **Dependencies**: Phase 5 (reminder check mechanism), webbrowser module
- **Complexity**: Low

### Phase 7: Menu Enhancements and Edge Case Testing
- **Goal**: Users can view upcoming/overdue tasks separately; all edge cases handled
- **Key Changes**:
  - Add "View Upcoming" menu option:
    - Filter tasks due within next 7 days (pending only)
    - Display using existing list view
  - Add "View Overdue" menu option:
    - Filter tasks that are overdue (pending only)
    - Display using existing list view
  - Add "Toggle Reminder Checks" menu option:
    - Toggle `reminder_enabled` on/off
    - Display current status in menu header
  - Edge case handling:
    - Monthly recurrence on month-end dates (Jan 31 → Feb 28 → Mar 31)
    - Yearly recurrence on leap year (Feb 29 → Feb 28 in non-leap years)
    - Recurrence without due_date (warn but allow)
    - Invalid recurrence interval (enforce >= 1)
  - Final integration testing
- **Dependencies**: Phases 3, 4, 5, 6 (all advanced features)
- **Complexity**: Medium

## 4. Dependencies Between Phases

- **Phase 2** depends on **Phase 1** — needs extended Task model to collect new fields
- **Phase 3** depends on **Phase 1** — needs recurrence fields to implement reschedule logic
- **Phase 4** depends on **Phase 1** — needs due_date as datetime for accurate overdue detection
- **Phase 5** depends on **Phase 4** — builds on overdue detection for reminder logic
- **Phase 6** depends on **Phase 5** — needs reminder check results to display alerts
- **Phase 7** depends on **Phases 3, 4, 5, 6** — integrates all advanced features into cohesive UX

## 5. Risk Mitigation Strategies

### Risk: Incorrect Date/Time Parsing Causes Crashes or Wrong Rescheduling
- **Likelihood**: Medium
- **Mitigation**: Use `datetime.strptime()` with explicit format strings; wrap in try/except; provide clear error messages; test with edge cases (leap years, month-end)
- **Detection**: Test add/update with various date formats; verify reschedule calculations manually

### Risk: Recurrence Creates Infinite or Duplicate Tasks
- **Likelihood**: Medium
- **Mitigation**: Only reschedule on mark complete (not on overdue); set `last_rescheduled` timestamp; log reschedule events for debugging
- **Detection**: Test marking recurring task complete multiple times; verify only one new task created per completion

### Risk: Reminder Thread/Loop Blocks User Input
- **Likelihood**: Medium
- **Mitigation**: Start with synchronous loop check (no threading); keep reminder scan O(n) and fast; avoid sleep in input-handling path
- **Detection**: Test app responsiveness with 100+ tasks; measure time between command and response

### Risk: Reminder Spam (Too Frequent Alerts)
- **Likelihood**: Medium
- **Mitigation**: Show each reminder once per loop cycle; add "dismiss reminders" option; consider cooldown period (don't repeat same reminder within 1 minute)
- **Detection**: Test with multiple due tasks; verify alerts don't flood screen excessively

### Risk: Timezone/DST Issues Cause Wrong Reminder Timing
- **Likelihood**: Low
- **Mitigation**: Use `datetime.now()` consistently (local time); no UTC conversion; document assumption in code comments
- **Detection**: Test across DST boundary (if possible); verify reminders fire at expected local times

### Risk: Qwen Hallucinates Persistence or External Notification Libs
- **Likelihood**: Medium
- **Mitigation**: Explicit constraint in all prompts; constitution check; reject any file I/O, JSON, pickle, or pip dependencies
- **Detection**: Review generated code for imports (stdlib only); verify no open()/json()/pickle/plyer calls

### Risk: Performance Degradation on Large Task Lists
- **Likelihood**: Low
- **Mitigation**: O(n) scan acceptable for <1000 tasks; avoid nested loops; cache reminder results between cycles
- **Detection**: Test with 200+ tasks; measure reminder check time (<100ms acceptable)

## 6. Rollback & Contingency Strategy

### Per-Phase Commits
- Commit after each phase passes validation gates
- Commit message format: "feat: Phase N — [phase goal]"

### Regression Handling
- If advanced features break Phase I/II CRUD → revert to pre-advanced commit
- Regenerate only failing phase with explicit constraint to preserve existing functionality

### Feature Toggle
- If reminder thread causes issues → disable and fallback to synchronous loop check
- If recurrence logic bugs → temporarily disable auto-reschedule; keep manual add/update working

### Fallback Strategy
- Keep Phase I and intermediate functionality fully operational at all times
- Advanced features are additive — never modify core CRUD without tests

## 7. Validation Gates (After Each Phase)

### After Phase 1
- [ ] Task dataclass includes due_date as Optional[datetime]
- [ ] Task dataclass includes recurrence, recurrence_interval, last_rescheduled fields
- [ ] Existing code compiles and runs with extended model
- [ ] Default values work correctly for all new fields

### After Phase 2
- [ ] Can add task with due_date in YYYY-MM-DD HH:MM format
- [ ] Due date without time defaults to 23:59
- [ ] Can set recurrence type (none/daily/weekly/monthly/yearly)
- [ ] Can set recurrence interval (positive integer)
- [ ] Invalid date/time formats rejected with clear error
- [ ] Can update due_date and recurrence on existing tasks

### After Phase 3
- [ ] Marking recurring task complete creates new task instance
- [ ] New task has new unique ID
- [ ] New task inherits title, description, priority, tags, recurrence settings
- [ ] New task due_date advanced correctly by recurrence pattern
- [ ] Monthly recurrence handles month-end dates correctly
- [ ] Yearly recurrence handles leap years correctly
- [ ] Original task remains as completed (history preserved)

### After Phase 4
- [ ] Overdue tasks display [OVERDUE] indicator in list view
- [ ] Overdue detection uses datetime comparison (not just date)
- [ ] Overdue tasks sort before other pending tasks when sorting by due date
- [ ] Non-overdue tasks display normally without indicator

### After Phase 5
- [ ] Reminder check runs after each user command
- [ ] "Due soon" tasks identified correctly (within 5 minutes)
- [ ] Overdue tasks identified correctly
- [ ] Reminder enabled/disabled toggle works
- [ ] Dismissed reminders tracked correctly

### After Phase 6
- [ ] Console reminder alerts display for due soon tasks
- [ ] Console overdue alerts display for overdue tasks
- [ ] Alerts repeat every loop cycle until dismissed or completed
- [ ] "Dismiss Reminders" option clears current alerts
- [ ] Browser notifications (if enabled) open with alert message

### After Phase 7
- [ ] "View Upcoming" shows tasks due within 7 days
- [ ] "View Overdue" shows all overdue pending tasks
- [ ] "Toggle Reminder Checks" enables/disables reminders
- [ ] All edge cases handled (leap years, month-end, invalid intervals)
- [ ] No regression in basic CRUD or intermediate features
- [ ] All 25 acceptance criteria from spec pass

### Final (Combined)
- [ ] Can create recurring task, mark complete, verify auto-reschedule
- [ ] Can set due_date with time, wait for reminder, verify alert
- [ ] App remains responsive with reminders enabled
- [ ] All prior features (priority, tags, search, filter, sort) still work

## 8. Success Definition

When all phases complete:
- User can create recurring tasks (daily/weekly/monthly/yearly) that auto-reschedule on completion
- User can set due dates with specific times (YYYY-MM-DD HH:MM)
- App alerts user via console when tasks are due soon or overdue
- Overdue tasks are clearly marked in list view
- Users can view upcoming and overdue tasks separately
- Reminder checks can be toggled on/off
- No regressions in basic CRUD or intermediate organization features
- App remains fully in-memory (data lost on exit) — no persistence added
- App uses stdlib only — no external libraries required

## 9. Plan Metadata
- Plan ID: 006
- Scope: advanced intelligent features only (recurring tasks, due dates with reminders)
- Version: 1.0
- Next workflow step: break into atomic implementation tasks (/sp.tasks)
