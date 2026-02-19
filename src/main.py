"""
Main entry point for the Todo CLI App.

Extended with advanced intelligent features:
- Recurring tasks with auto-reschedule
- Due dates with time and reminders
- Menu enhancements for viewing upcoming/overdue tasks
"""

import sys
from typing import Callable
from datetime import datetime, timedelta
from todo import (
    add_task, view_tasks, update_task, delete_task, mark_complete,
    check_reminders, is_overdue
)
from cli import (
    get_task_details_from_user, display_tasks, get_update_details_from_user,
    get_task_id_for_deletion, get_task_id_and_status, display_error, get_valid_task_id,
    print_reminders, send_browser_notification, display_upcoming_tasks, display_overdue_tasks
)
from search import search_tasks
from sorters import sort_tasks, SORT_PRIORITY, SORT_DUE_DATE, SORT_TITLE, SORT_ID
from filters import filter_tasks, FilterState, FILTER_DUE_ALL


# Global state for sort, filter, and reminders
current_sort_mode: str = SORT_ID
filter_state: FilterState = FilterState()

# Advanced features state
reminder_enabled: bool = True
dismissed_reminders: set = set()
browser_notifications_enabled: bool = False


def handle_add_task() -> None:
    """Handle the add task functionality with multi-add loop."""
    print("\n=== Add Task(s) ===")
    
    while True:
        try:
            title, description, priority, tags_input, due_date_input, recurrence, recurrence_interval = get_task_details_from_user()
            task = add_task(title, description, priority, tags_input, due_date_input, recurrence, recurrence_interval)
            print(f"\n✓ Task added successfully with ID: {task.id}")
            print(f"  [{task.id}] {task.title}")
            print(f"  Priority: {task.priority}")
            print(f"  Tags: {', '.join(task.tags) if task.tags else 'none'}")
            print(f"  Due: {task.due_date.strftime('%Y-%m-%d %H:%M') if task.due_date else 'none'}")
            if task.recurrence != "none":
                print(f"  Recurrence: {task.recurrence} (every {task.recurrence_interval})")
        except ValueError as e:
            display_error(str(e))
        
        # Ask if user wants to add another task
        print()
        another = input("Add another task? (y/n): ").strip().lower()
        if another != 'y' and another != 'yes':
            print("\nReturning to main menu...")
            return


def handle_view_tasks() -> None:
    """Handle the view tasks functionality with filters and sort."""
    tasks_list = view_tasks()

    # Apply filters
    tasks_list = filter_tasks(tasks_list, filter_state)

    # Apply sort
    tasks_list = sort_tasks(tasks_list, current_sort_mode)

    display_tasks(tasks_list)

    # Show active filters and sort mode
    if filter_state.has_active_filters():
        print(f"Active filters: {filter_state.get_active_filters_summary()}")
    print(f"Sort mode: {current_sort_mode}")


def handle_update_task() -> None:
    """Handle the update task functionality with advanced fields."""
    try:
        task_id = get_valid_task_id()
        title, description, priority, tags_input, due_date_input, recurrence, recurrence_interval = get_update_details_from_user()

        task = update_task(task_id, title, description, priority, tags_input, due_date_input, recurrence, recurrence_interval)
        print(f"\nTask updated successfully:")
        print(f"Updated task: [{task.id}] {task.title}")
        print(f"  Priority: {task.priority}")
        print(f"  Tags: {', '.join(task.tags) if task.tags else 'none'}")
        print(f"  Due: {task.due_date.strftime('%Y-%m-%d %H:%M') if task.due_date else 'none'}")
        if task.recurrence != "none":
            print(f"  Recurrence: {task.recurrence} (every {task.recurrence_interval})")
    except ValueError as e:
        display_error(str(e))


def handle_delete_task() -> None:
    """Handle the delete task functionality."""
    try:
        task_id = get_task_id_for_deletion()
        success = delete_task(task_id)

        if success:
            print(f"\nTask with ID {task_id} deleted successfully.")
        else:
            display_error(f"No task found with ID {task_id}.")
    except Exception as e:
        display_error(str(e))


def handle_mark_complete() -> None:
    """Handle the mark task as complete/incomplete with auto-reschedule for recurring tasks."""
    try:
        task_id, status = get_task_id_and_status()
        task = mark_complete(task_id, status)

        status_str = "complete" if status else "incomplete"
        print(f"\nTask marked as {status_str}:")
        print(f"Task: [{task.id}] {task.title}")
    except ValueError as e:
        display_error(str(e))


def handle_search() -> None:
    """Handle the search functionality."""
    query = input("\nEnter search query (or #tag to search tags only): ").strip()

    tasks_list = view_tasks()
    results = search_tasks(tasks_list, query)

    # Apply sort to results
    results = sort_tasks(results, current_sort_mode)

    print(f"\nSearch results for '{query}':")
    display_tasks(results)

    if not results:
        print("No matching tasks found.")


def handle_filter() -> None:
    """Handle the filter functionality."""
    print("\n=== Filter Tasks ===")
    print(f"Current: {filter_state.get_active_filters_summary()}")
    print()

    # Status filter
    print("Filter by status:")
    print("  1. All")
    print("  2. Pending")
    print("  3. Completed")
    status_choice = input("Select (1-3, or Enter to skip): ").strip()
    if status_choice == '1':
        filter_state.status = "all"
    elif status_choice == '2':
        filter_state.status = "pending"
    elif status_choice == '3':
        filter_state.status = "completed"

    # Priority filter
    print("\nFilter by priority:")
    print("  1. All")
    print("  2. High")
    print("  3. Medium")
    print("  4. Low")
    priority_choice = input("Select (1-4, or Enter to skip): ").strip()
    if priority_choice == '1':
        filter_state.priority = "all"
    elif priority_choice == '2':
        filter_state.priority = "high"
    elif priority_choice == '3':
        filter_state.priority = "medium"
    elif priority_choice == '4':
        filter_state.priority = "low"

    # Tag filter
    print("\nFilter by tag:")
    tag_input = input("Enter tag name (or Enter to skip): ").strip()
    if tag_input:
        filter_state.tag = tag_input
    else:
        filter_state.tag = None

    # Due date filter
    print("\nFilter by due date:")
    print("  1. All")
    print("  2. Today")
    print("  3. This week")
    print("  4. Overdue")
    print("  5. No due date")
    due_choice = input("Select (1-5, or Enter to skip): ").strip()
    if due_choice == '1':
        filter_state.due_date = "all"
    elif due_choice == '2':
        filter_state.due_date = "today"
    elif due_choice == '3':
        filter_state.due_date = "this_week"
    elif due_choice == '4':
        filter_state.due_date = "overdue"
    elif due_choice == '5':
        filter_state.due_date = "no_due_date"

    print(f"\nFilters updated: {filter_state.get_active_filters_summary()}")


def handle_sort() -> None:
    """Handle the sort functionality."""
    global current_sort_mode

    print("\n=== Sort Tasks ===")
    print(f"Current sort mode: {current_sort_mode}")
    print()
    print("Sort options:")
    print("  1. By ID (creation order)")
    print("  2. By Priority (high → low)")
    print("  3. By Due Date (earliest first)")
    print("  4. By Title (A-Z)")

    choice = input("Select (1-4): ").strip()

    if choice == '1':
        current_sort_mode = SORT_ID
    elif choice == '2':
        current_sort_mode = SORT_PRIORITY
    elif choice == '3':
        current_sort_mode = SORT_DUE_DATE
    elif choice == '4':
        current_sort_mode = SORT_TITLE
    else:
        display_error("Invalid choice. Sort mode unchanged.")
        return

    print(f"\nSort mode changed to: {current_sort_mode}")


def handle_reset_filters() -> None:
    """Handle resetting all filters."""
    filter_state.reset()
    print("\nFilters reset to default.")


def handle_dismiss_reminders() -> None:
    """Handle dismissing current reminders."""
    global dismissed_reminders
    dismissed_reminders.clear()
    print("\nReminders dismissed for this session.")


def handle_toggle_reminder_checks() -> None:
    """Handle toggling reminder checks on/off."""
    global reminder_enabled
    reminder_enabled = not reminder_enabled
    status = "enabled" if reminder_enabled else "disabled"
    print(f"\nReminder checks {status}.")


def handle_toggle_browser_notifications() -> None:
    """Handle toggling browser notifications on/off."""
    global browser_notifications_enabled
    browser_notifications_enabled = not browser_notifications_enabled
    status = "enabled" if browser_notifications_enabled else "disabled"
    print(f"\nBrowser notifications {status}.")


def handle_view_upcoming() -> None:
    """Handle viewing upcoming tasks (due within 7 days)."""
    tasks_list = view_tasks()
    display_upcoming_tasks(tasks_list)


def handle_view_overdue() -> None:
    """Handle viewing overdue tasks."""
    tasks_list = view_tasks()
    display_overdue_tasks(tasks_list)


def handle_exit() -> None:
    """Handle the exit functionality."""
    print("\nExiting the application. Goodbye!")
    sys.exit(0)


def show_menu() -> None:
    """Display the main menu with advanced features."""
    print("\n" + "="*60)
    print("TODO CLI APP - Advanced Intelligent Features")
    print("="*60)
    print("1. Add task")
    print("2. View tasks")
    print("3. Update task")
    print("4. Delete task")
    print("5. Mark complete/incomplete")
    print("6. Search tasks")
    print("7. Filter tasks")
    print("8. Sort tasks")
    print("9. Reset filters")
    print("10. View upcoming tasks")
    print("11. View overdue tasks")
    print("12. Dismiss reminders")
    print("13. Toggle reminder checks")
    print("14. Toggle browser notifications")
    print("15. Exit")
    print("="*60)

    # Show reminder status
    reminder_status = "ON" if reminder_enabled else "OFF"
    print(f"Reminder checks: {reminder_status}")
    if browser_notifications_enabled:
        print("Browser notifications: ON")


def get_user_choice() -> str:
    """Get the user's menu choice."""
    choice = input("Select an option (1-15): ").strip()
    return choice


def check_and_show_reminders() -> None:
    """Check for reminders and display them."""
    if not reminder_enabled:
        return

    due_soon, overdue = check_reminders()

    if due_soon or overdue:
        print_reminders(due_soon, overdue, dismissed_reminders)

        # Send browser notifications if enabled
        if browser_notifications_enabled:
            for task in due_soon + overdue:
                if task.id not in dismissed_reminders:
                    send_browser_notification(task)


def main() -> None:
    """Main application loop with reminder checks."""
    # Map menu options to their corresponding handler functions
    menu_options: dict[str, Callable[[], None]] = {
        '1': handle_add_task,
        '2': handle_view_tasks,
        '3': handle_update_task,
        '4': handle_delete_task,
        '5': handle_mark_complete,
        '6': handle_search,
        '7': handle_filter,
        '8': handle_sort,
        '9': handle_reset_filters,
        '10': handle_view_upcoming,
        '11': handle_view_overdue,
        '12': handle_dismiss_reminders,
        '13': handle_toggle_reminder_checks,
        '14': handle_toggle_browser_notifications,
        '15': handle_exit
    }

    print("Welcome to the Todo CLI App with Advanced Intelligent Features!")
    print("Features: Recurring tasks, due dates with time, and reminders")

    while True:
        try:
            show_menu()
            choice = get_user_choice()

            if choice in menu_options:
                menu_options[choice]()

                # Check and show reminders after each operation (except exit)
                if choice != '15':
                    check_and_show_reminders()
                    input("\nPress Enter to continue...")

            else:
                display_error("Invalid option. Please select a number between 1 and 15.")
        except KeyboardInterrupt:
            print("\n\nOperation interrupted by user. Exiting...")
            sys.exit(0)
        except Exception as e:
            display_error(f"An unexpected error occurred: {str(e)}")
            input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()
