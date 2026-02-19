# Todo App Phase Advanced – Intelligent Features Specification

## 1. Reference Documents
- Constitution: 2.1 intermediate (extended for advanced features)
- Previous Specs: 001-todo-phase1-detailed-spec.md, 003-todo-intermediate-usability-spec.md
- Previous Plan: 004-todo-intermediate-plan.md

## 2. Scope of This Specification
This document specifies only the advanced intelligent features: recurring tasks with auto-rescheduling and due dates with time reminders/notifications. All prior basic and intermediate features are assumed complete and must remain unchanged except for minimal extensions (e.g., adding due_date as datetime to Task if only date was present from intermediate). The intermediate spec already includes due_date as Optional[date], so this spec extends it to datetime for time-aware reminders and adds recurrence fields.

## 3. Data Model Extensions (only new/changed fields)
Extend the existing Task model with the following changes:
- due_date: datetime.datetime (full date and time, not just date) — change from Optional[date] to Optional[datetime] for time-aware reminders; default None
- recurrence: str (one of: "none", "daily", "weekly", "monthly", "yearly") — default "none"
- recurrence_interval: int (e.g., 1 for every week, 2 for every other week) — default 1; only meaningful when recurrence != "none"
- last_rescheduled: Optional[datetime] — tracks when task was last auto-rescheduled (for debugging/audit); default None

## 4. Recurring Tasks Feature

### 4.1 Recurrence Definition
- Allowed patterns:
  - "none" — no recurrence (default)
  - "daily" — repeats every N days
  - "weekly" — repeats every N weeks (same day of week)
  - "monthly" — repeats every N months (same day of month, with edge case handling)
  - "yearly" — repeats every N years (same month and day)
- Input: during add/update, ask for recurrence type (menu: 1=none, 2=daily, 3=weekly, 4=monthly, 5=yearly) and interval (positive integer, default 1)
- Auto-reschedule: when marked complete, if recurrence != "none", create a new task instance with due_date advanced by the recurrence pattern and interval
- Reschedule calculation:
  - daily: due_date + timedelta(days=recurrence_interval)
  - weekly: due_date + timedelta(weeks=recurrence_interval)
  - monthly: advance month by recurrence_interval (handle day overflow: e.g., Jan 31 + 1 month → Feb 28/29)
  - yearly: advance year by recurrence_interval (handle leap year: Feb 29 → Feb 28 in non-leap years)

### 4.2 Recurrence Behavior
- Only auto-reschedule on mark complete (not on overdue detection)
- Keep original task history: original task remains in list as completed; new task instance gets new ID
- New task inherits: title, description, priority, tags, recurrence settings from original
- Display indicator in list view: e.g., [R: weekly] or [↻ daily] for recurring tasks
- Edge cases:
  - Leap years: Feb 29 yearly → Feb 28 in non-leap years
  - Month-end dates: Jan 31 monthly → Feb 28/29, then Mar 31 (use calendar.monthrange for correct day)
  - Invalid recurrence interval: enforce interval >= 1
  - Recurrence without due_date: allow but warn user (recurrence needs anchor date)

## 5. Due Dates & Time Reminders Feature

### 5.1 Due Date/Time Setting
- Format: YYYY-MM-DD HH:MM (24-hour format)
- Time component optional: if only date provided (YYYY-MM-DD), default time to 23:59
- Input validation: use datetime.strptime for parsing; reject invalid dates/times with clear error message
- Picker: simple console input with format hint (e.g., "Enter due date (YYYY-MM-DD HH:MM) or press Enter to skip")
- Integration: extend add/update prompts to always ask for due_date (optional, can skip by pressing Enter)
- Display: show due_date with time if not 23:59, otherwise show date only

### 5.2 Reminders & Notifications
- Check mechanism: in main loop, after each user command, check if any pending task is due soon or overdue
- Thresholds:
  - "due soon": due within 5 minutes (0 < time_until_due <= 5 minutes)
  - "overdue": due_date < current_time and task not completed
- Notification: console-based alert print (e.g., "⏰ REMINDER: 'Task title' is due now!" or "⚠️ OVERDUE: 'Task title'")
- Reminder frequency: repeat alert every loop cycle if task is due/overdue (persistent until completed or dismissed)
- Dismiss option: provide "dismiss reminders" menu option to clear current alerts (does not modify task)
- Overdue handling: mark in list view with [OVERDUE] indicator; sort overdue tasks higher than pending tasks when sorting by due date
- "Browser notifications": interpret as optional webbrowser module call to open a data URI with alert message (stdlib only); disabled by default; can be toggled on in settings

## 6. List View & Menu Enhancements (minimal, only for advanced integration)

### 6.1 List View Additions
- Show due_date with time: "2026-02-17 14:30" or "2026-02-17" if time is 23:59
- Show recurrence indicator: [R: weekly] or [↻ daily] for tasks with recurrence != "none"
- Show reminder status: if reminder check is active and task is due soon, show [⏰] indicator
- Overdue indicator: [OVERDUE] takes precedence over other indicators

### 6.2 Menu Additions
- New menu option: "View Upcoming" — shows tasks due within next 7 days
- New menu option: "View Overdue" — shows all overdue tasks (pending only)
- New menu option: "Toggle Reminder Checks" — enable/disable automatic reminder alerts (default: enabled)
- Extend add/update prompts: ask for recurrence type and interval after due_date

## 7. Non-Functional Requirements
- Threading for background checks: use simple time.sleep in main loop without blocking input; OR use threading.Timer for periodic checks (interval: 30-60 seconds)
- Timezone: assume local system time (no UTC handling); use datetime.now() for current time
- Performance: O(n) scan for reminders acceptable for small in-memory lists (<1000 tasks)
- Memory: no additional persistence; recurrence data stored only in memory
- User experience: reminders should not interrupt user input; display after command output

## 8. Acceptance Criteria Summary
1. Users can set recurrence type (none/daily/weekly/monthly/yearly) when adding a task
2. Users can set recurrence interval (positive integer) for recurring tasks
3. Users can update recurrence settings on existing tasks
4. Recurring tasks display a recurrence indicator [R: type] in the list view
5. When a recurring task is marked complete, a new task instance is automatically created
6. Auto-rescheduled task inherits title, description, priority, tags, and recurrence settings from original
7. Auto-rescheduled task receives a new unique ID
8. Auto-rescheduled task's due_date is advanced correctly by recurrence pattern and interval
9. Monthly recurrence handles month-end dates correctly (e.g., Jan 31 → Feb 28 → Mar 31)
10. Yearly recurrence handles leap years correctly (Feb 29 → Feb 28 in non-leap years)
11. Users can set due_date with time in YYYY-MM-DD HH:MM format
12. Due date input validates format and rejects invalid dates/times
13. Due date without time defaults to 23:59 on the specified date
14. Reminder checks run automatically in the main loop (default: enabled)
15. Console reminder alerts display for tasks due within 5 minutes
16. Console overdue alerts display for tasks past their due_date
17. Reminder alerts repeat every loop cycle until task is completed or dismissed
18. Users can dismiss current reminders via menu option
19. Overdue tasks display [OVERDUE] indicator in list view
20. Overdue tasks sort higher than other pending tasks when sorting by due date
21. Users can view upcoming tasks (due within 7 days) via dedicated menu option
22. Users can view overdue tasks via dedicated menu option
23. Users can toggle reminder checks on/off via menu option
24. Browser notifications (via webbrowser module) are optional and disabled by default
25. All prior basic CRUD and intermediate features (priority, tags, search, filter, sort) remain fully functional

## 9. Out-of-Scope for Advanced Phase
- Real-time OS-level desktop notifications (e.g., Windows toast, macOS notifications)
- Email or SMS reminders
- Calendar export (iCal, Google Calendar integration)
- Calendar sync (two-way sync with external calendars)
- AI-based due date prediction or smart scheduling
- Task dependencies (blocking/waiting relationships)
- Subtasks or nested tasks
- User accounts or multi-user support
- Data persistence (still in-memory only; data lost on exit)
- Web or GUI interface (console-only remains)
- External libraries beyond Python stdlib (no plyer, no schedule, no APScheduler)

## 10. Spec Metadata
- Spec ID: 005
- Focus: advanced intelligent features (recurring tasks, due dates with reminders)
- Version: 1.0
- Next step: generate plan for implementing these advanced extensions (/sp.plan)
