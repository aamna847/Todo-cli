"""
Sorters module for the Todo CLI App.

Extended to handle datetime due dates and overdue prioritization.
"""

from typing import List
from datetime import datetime
from todo import Task, is_overdue


# Sort mode constants
SORT_PRIORITY = "priority"
SORT_DUE_DATE = "due_date"
SORT_TITLE = "title"
SORT_ID = "id"

# Priority order for sorting (high first)
PRIORITY_ORDER = {"high": 0, "medium": 1, "low": 2}


def sort_tasks(tasks_list: List[Task], mode: str) -> List[Task]:
    """
    Sort tasks by the specified mode.

    Args:
        tasks_list: List of tasks to sort
        mode: Sort mode - priority, due_date, title, or id

    Returns:
        Sorted list of tasks
    """
    if mode == SORT_PRIORITY:
        return sort_by_priority(tasks_list)
    elif mode == SORT_DUE_DATE:
        return sort_by_due_date(tasks_list)
    elif mode == SORT_TITLE:
        return sort_by_title(tasks_list)
    elif mode == SORT_ID:
        return sort_by_id(tasks_list)
    else:
        return tasks_list.copy()


def sort_by_priority(tasks_list: List[Task]) -> List[Task]:
    """
    Sort tasks by priority (high → medium → low).
    Secondary sort by due date within same priority.

    Args:
        tasks_list: List of tasks to sort

    Returns:
        Sorted list of tasks
    """
    def sort_key(task: Task):
        priority_val = PRIORITY_ORDER.get(task.priority, 1)
        # Secondary sort by due date (overdue first, then earliest)
        due_date_val = _get_due_date_sort_value(task)
        return (priority_val, due_date_val)

    return sorted(tasks_list, key=sort_key)


def sort_by_due_date(tasks_list: List[Task]) -> List[Task]:
    """
    Sort tasks by due date (overdue first, then earliest first).
    Tasks without due dates go to the end.

    Args:
        tasks_list: List of tasks to sort

    Returns:
        Sorted list of tasks
    """
    def sort_key(task: Task):
        return _get_due_date_sort_value(task)

    return sorted(tasks_list, key=sort_key)


def _get_due_date_sort_value(task: Task) -> tuple:
    """
    Get a sort value for due date.
    Overdue incomplete tasks get highest priority (0), then by datetime, then no date (infinity).
    
    Returns:
        Tuple for sorting: (priority_category, due_date_or_max)
        - (0, due_date) for overdue tasks
        - (1, due_date) for normal tasks with due date
        - (2, datetime.max) for tasks without due date
    """
    if task.due_date is None:
        return (2, datetime.max)  # No due date goes last

    now = datetime.now()
    if is_overdue(task):
        # Overdue: sort by how overdue (most overdue first)
        time_overdue = (now - task.due_date).total_seconds()
        return (0, -time_overdue)  # Negative so most overdue comes first
    else:
        return (1, task.due_date)  # Future tasks by date


def sort_by_title(tasks_list: List[Task]) -> List[Task]:
    """
    Sort tasks alphabetically by title (A-Z).

    Args:
        tasks_list: List of tasks to sort

    Returns:
        Sorted list of tasks
    """
    return sorted(tasks_list, key=lambda t: t.title.lower())


def sort_by_id(tasks_list: List[Task]) -> List[Task]:
    """
    Sort tasks by ID (creation order, ascending).

    Args:
        tasks_list: List of tasks to sort

    Returns:
        Sorted list of tasks
    """
    return sorted(tasks_list, key=lambda t: t.id)
