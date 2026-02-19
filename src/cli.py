"""
Module for handling command-line interface interactions in the Todo CLI App.

Extended with advanced intelligent features:
- Due date with time input
- Recurrence type and interval input
- Overdue and recurrence indicators in display
- Reminder alerts
"""

from typing import Optional, List, Tuple
from todo import Task, add_task, view_tasks, update_task, delete_task, mark_complete, is_overdue, check_reminders, VALID_RECURRENCES
from models.priority import get_priority_indicator, VALID_PRIORITIES
from models.tags import format_tags
from datetime import datetime, timedelta
import webbrowser


def get_task_details_from_user() -> tuple[str, str, str, str, Optional[str], str, int]:
    """
    Get task details from user input.

    Returns:
        A tuple containing: title, description, priority, tags_input, due_date_input, recurrence, recurrence_interval
    """
    title = input("Enter task title: ").strip()
    description = input("Enter task description (optional): ").strip()

    # Get priority
    print(f"Priority options: {', '.join(VALID_PRIORITIES)}")
    priority_input = input("Enter priority (h/m/l or high/medium/low, default: medium): ").strip().lower()

    # Convert shortcuts to full priority names
    priority_map = {'h': 'high', 'm': 'medium', 'l': 'low'}
    priority = priority_map.get(priority_input, priority_input if priority_input else 'medium')

    # Validate priority
    if priority not in VALID_PRIORITIES:
        print(f"Invalid priority '{priority}'. Using default: medium")
        priority = 'medium'

    # Get tags
    tags_input = input("Enter tags (comma or space separated, optional): ").strip()

    # Get due date with time
    due_date_input = input("Enter due date (YYYY-MM-DD or YYYY-MM-DD HH:MM, optional): ").strip()
    if due_date_input:
        try:
            # Validate format
            if ' ' in due_date_input:
                datetime.strptime(due_date_input, "%Y-%m-%d %H:%M")
            else:
                datetime.strptime(due_date_input, "%Y-%m-%d")
        except ValueError:
            print(f"Invalid date format. Ignoring due date.")
            due_date_input = None

    # Get recurrence type
    print("\nRecurrence options:")
    print("  1. None (one-time task)")
    print("  2. Daily")
    print("  3. Weekly")
    print("  4. Monthly")
    print("  5. Yearly")
    recurrence_choice = input("Select recurrence (1-5, default: 1): ").strip()

    recurrence_map = {'1': 'none', '2': 'daily', '3': 'weekly', '4': 'monthly', '5': 'yearly'}
    recurrence = recurrence_map.get(recurrence_choice, 'none')

    # Get recurrence interval
    recurrence_interval = 1
    if recurrence != 'none':
        interval_input = input(f"Repeat every how many {recurrence}(s)? (default: 1): ").strip()
        if interval_input:
            try:
                recurrence_interval = int(interval_input)
                if recurrence_interval < 1:
                    print("Interval must be >= 1. Using default: 1")
                    recurrence_interval = 1
            except ValueError:
                print("Invalid interval. Using default: 1")

    # Warn if recurrence without due date
    if recurrence != 'none' and not due_date_input:
        print("\nWarning: Recurrence without due date may not work as expected")

    return title, description, priority, tags_input, due_date_input, recurrence, recurrence_interval


def display_tasks(tasks_list: List[Task]) -> None:
    """
    Display all tasks in a formatted way with advanced indicators.

    Args:
        tasks_list: List of Task objects to display
    """
    if not tasks_list:
        print("\nNo tasks found.")
        return

    print("\nTask List:")
    print("-" * 120)
    print(f"{'ID':<4} {'Pri':<6} {'Status':<8} {'Title':<25} {'Tags':<20} {'Due':<16} {'Rec':<10} {'Description':<20}")
    print("-" * 120)

    for task in tasks_list:
        status = "[x]" if task.complete else "[ ]"
        priority_indicator = get_priority_indicator(task.priority)
        tags_str = format_tags(task.tags, prefix="#", separator=" ")
        if len(tags_str) > 18:
            tags_str = tags_str[:15] + "..."

        # Format due date with overdue indicator
        due_str = ""
        if task.due_date:
            # Show time only if not 23:59
            if task.due_date.hour == 23 and task.due_date.minute == 59:
                due_str = task.due_date.strftime("%Y-%m-%d")
            else:
                due_str = task.due_date.strftime("%Y-%m-%d %H:%M")

            # Check if overdue
            if is_overdue(task):
                due_str += " [OVERDUE]"

        # Recurrence indicator
        rec_str = ""
        if task.recurrence != "none":
            rec_str = f"[R:{task.recurrence}]"
            if task.recurrence_interval > 1:
                rec_str += f"/{task.recurrence_interval}"

        # Truncate description
        desc = task.description if len(task.description) <= 20 else task.description[:17] + "..."

        print(f"{task.id:<4} {priority_indicator:<6} {status:<8} {task.title[:24]:<25} {tags_str:<20} {due_str:<16} {rec_str:<10} {desc:<20}")

    print("-" * 120)


def get_update_details_from_user() -> tuple[Optional[str], Optional[str], Optional[str], Optional[str], Optional[str], Optional[str], Optional[int]]:
    """
    Get update details from user input.

    Returns:
        A tuple containing: title, description, priority, tags, due_date, recurrence, recurrence_interval (or None for each)
    """
    print("Leave blank to keep current value")
    new_title = input("Enter new title (optional): ").strip()
    new_description = input("Enter new description (optional): ").strip()

    # Get priority update
    priority_input = input("Enter new priority (h/m/l or high/medium/low, optional): ").strip().lower()
    priority_map = {'h': 'high', 'm': 'medium', 'l': 'low'}

    if priority_input:
        new_priority = priority_map.get(priority_input, priority_input)
        if new_priority not in VALID_PRIORITIES:
            print(f"Invalid priority '{new_priority}'. Keeping current priority.")
            new_priority = None
    else:
        new_priority = None

    # Get tags update
    new_tags_input = input("Enter new tags (comma or space separated, optional): ").strip()

    # Get due date update
    new_due_date_input = input("Enter new due date (YYYY-MM-DD or YYYY-MM-DD HH:MM, optional): ").strip()
    if new_due_date_input:
        try:
            if ' ' in new_due_date_input:
                datetime.strptime(new_due_date_input, "%Y-%m-%d %H:%M")
            else:
                datetime.strptime(new_due_date_input, "%Y-%m-%d")
        except ValueError:
            print(f"Invalid date format. Keeping current due date.")
            new_due_date_input = None

    # Get recurrence update
    print("\nRecurrence options (leave blank to keep current):")
    print("  1. None")
    print("  2. Daily")
    print("  3. Weekly")
    print("  4. Monthly")
    print("  5. Yearly")
    recurrence_choice = input("Select recurrence (1-5, or Enter to skip): ").strip()

    new_recurrence = None
    if recurrence_choice:
        recurrence_map = {'1': 'none', '2': 'daily', '3': 'weekly', '4': 'monthly', '5': 'yearly'}
        new_recurrence = recurrence_map.get(recurrence_choice)
        if new_recurrence is None:
            print("Invalid choice. Keeping current recurrence.")

    # Get recurrence interval update
    new_recurrence_interval = None
    if new_recurrence and new_recurrence != 'none':
        interval_input = input(f"Repeat every how many {new_recurrence}(s)? (default: 1): ").strip()
        if interval_input:
            try:
                new_recurrence_interval = int(interval_input)
                if new_recurrence_interval < 1:
                    print("Interval must be >= 1. Keeping current interval.")
                    new_recurrence_interval = None
            except ValueError:
                print("Invalid interval. Keeping current interval.")
                new_recurrence_interval = None

    # Return None if the user left the field blank
    title = new_title if new_title else None
    description = new_description if new_description else None
    priority = new_priority if new_priority else None
    tags = new_tags_input if new_tags_input else None
    due_date_str = new_due_date_input if new_due_date_input else None
    recurrence = new_recurrence
    recurrence_interval = new_recurrence_interval

    return title, description, priority, tags, due_date_str, recurrence, recurrence_interval


def get_task_id_for_deletion() -> int:
    """
    Get task ID for deletion from user input.

    Returns:
        The task ID to delete
    """
    while True:
        try:
            task_id_str = input("Enter task ID to delete: ").strip()
            task_id = int(task_id_str)
            return task_id
        except ValueError:
            print("Invalid input. Please enter a valid task ID (integer).")


def get_task_id_and_status() -> tuple[int, bool]:
    """
    Get task ID and completion status from user input.

    Returns:
        A tuple containing the task ID and completion status
    """
    while True:
        try:
            task_id_str = input("Enter task ID to mark (in)complete: ").strip()
            task_id = int(task_id_str)

            status_input = input("Mark as complete? (y/n): ").strip().lower()
            if status_input in ['y', 'yes']:
                status = True
            elif status_input in ['n', 'no']:
                status = False
            else:
                print("Invalid input. Please enter 'y' for yes or 'n' for no.")
                continue

            return task_id, status
        except ValueError:
            print("Invalid input. Please enter a valid task ID (integer).")


def display_error(message: str) -> None:
    """
    Display an error message to the user.

    Args:
        message: The error message to display
    """
    print(f"\nError: {message}")


def get_valid_task_id() -> int:
    """
    Get a valid task ID from user input.

    Returns:
        The task ID
    """
    while True:
        try:
            task_id_str = input("Enter task ID: ").strip()
            task_id = int(task_id_str)
            return task_id
        except ValueError:
            print("Invalid input. Please enter a valid task ID (integer).")


def print_reminders(due_soon: List[Task], overdue: List[Task], dismissed_ids: set) -> None:
    """
    Print reminder alerts for due soon and overdue tasks.

    Args:
        due_soon: List of tasks due within 5 minutes
        overdue: List of overdue tasks
        dismissed_ids: Set of task IDs to skip
    """
    for task in due_soon:
        if task.id not in dismissed_ids:
            print(f"\n⏰ REMINDER: '{task.title}' is due soon!")
            if task.due_date:
                print(f"   Due: {task.due_date.strftime('%Y-%m-%d %H:%M')}")

    for task in overdue:
        if task.id not in dismissed_ids:
            print(f"\n⚠️ OVERDUE: '{task.title}'")
            if task.due_date:
                print(f"   Was due: {task.due_date.strftime('%Y-%m-%d %H:%M')}")


def send_browser_notification(task: Task) -> None:
    """
    Open a browser window with a task reminder (optional feature).

    Args:
        task: Task to notify about
    """
    html_content = f"""
    <html>
    <head><title>Task Reminder</title></head>
    <body style="font-family: Arial; padding: 40px; background: #fff3cd;">
        <h1 style="color: #856404;">⏰ Task Reminder</h1>
        <p style="font-size: 18px;">Task: <strong>{task.title}</strong></p>
        <p>Due: {task.due_date.strftime('%Y-%m-%d %H:%M') if task.due_date else 'Not set'}</p>
        <p style="color: #856404;">This is a reminder that this task is due soon!</p>
    </body>
    </html>
    """
    data_uri = f"data:text/html;charset=utf-8,{html_content}"
    webbrowser.open(data_uri)


def display_upcoming_tasks(tasks_list: List[Task]) -> None:
    """
    Display tasks due within the next 7 days (not overdue, not complete).

    Args:
        tasks_list: All tasks to filter
    """
    now = datetime.now()
    seven_days = timedelta(days=7)

    upcoming = [
        task for task in tasks_list
        if not task.complete and task.due_date and
        now < task.due_date <= now + seven_days
    ]

    print("\n=== Upcoming Tasks (Next 7 Days) ===")
    if not upcoming:
        print("\nNo upcoming tasks due within the next 7 days.")
        return
    display_tasks(upcoming)


def display_overdue_tasks(tasks_list: List[Task]) -> None:
    """
    Display all overdue tasks (past due date, not complete).

    Args:
        tasks_list: All tasks to filter
    """
    overdue = [task for task in tasks_list if is_overdue(task)]

    print("\n=== Overdue Tasks ===")
    if not overdue:
        print("\nNo overdue tasks.")
        return
    display_tasks(overdue)
