"""
Filters module for the Todo CLI App.

Provides multi-criteria filtering functionality for tasks.
"""

from typing import List, Optional, Dict, Any
from datetime import datetime, timedelta
from todo import Task


# Filter constants
FILTER_STATUS_ALL = "all"
FILTER_STATUS_PENDING = "pending"
FILTER_STATUS_COMPLETED = "completed"

FILTER_PRIORITY_ALL = "all"

FILTER_DUE_ALL = "all"
FILTER_DUE_TODAY = "today"
FILTER_DUE_WEEK = "this_week"
FILTER_DUE_OVERDUE = "overdue"
FILTER_DUE_NONE = "no_due_date"


class FilterState:
    """Holds current filter settings."""

    def __init__(self):
        self.status: str = FILTER_STATUS_ALL
        self.priority: str = FILTER_PRIORITY_ALL
        self.tag: Optional[str] = None
        self.due_date: str = FILTER_DUE_ALL

    def reset(self):
        """Reset all filters to default."""
        self.status = FILTER_STATUS_ALL
        self.priority = FILTER_PRIORITY_ALL
        self.tag = None
        self.due_date = FILTER_DUE_ALL

    def has_active_filters(self) -> bool:
        """Check if any filters are active."""
        return (
            self.status != FILTER_STATUS_ALL or
            self.priority != FILTER_PRIORITY_ALL or
            self.tag is not None or
            self.due_date != FILTER_DUE_ALL
        )

    def get_active_filters_summary(self) -> str:
        """Get a summary of active filters."""
        if not self.has_active_filters():
            return "No active filters"

        parts = []
        if self.status != FILTER_STATUS_ALL:
            parts.append(f"Status: {self.status}")
        if self.priority != FILTER_PRIORITY_ALL:
            parts.append(f"Priority: {self.priority}")
        if self.tag:
            parts.append(f"Tag: #{self.tag}")
        if self.due_date != FILTER_DUE_ALL:
            parts.append(f"Due: {self.due_date}")

        return " | ".join(parts)


def filter_tasks(tasks_list: List[Task], filter_state: FilterState) -> List[Task]:
    """
    Filter tasks based on filter state (AND logic).

    Args:
        tasks_list: List of tasks to filter
        filter_state: Current filter settings

    Returns:
        Filtered list of tasks
    """
    result = tasks_list.copy()

    # Apply each filter (AND logic)
    result = filter_by_status(result, filter_state.status)
    result = filter_by_priority(result, filter_state.priority)

    if filter_state.tag:
        result = filter_by_tag(result, filter_state.tag)

    result = filter_by_due_date(result, filter_state.due_date)

    return result


def filter_by_status(tasks_list: List[Task], status: str) -> List[Task]:
    """
    Filter tasks by completion status.

    Args:
        tasks_list: List of tasks to filter
        status: all, pending, or completed

    Returns:
        Filtered list of tasks
    """
    if status == FILTER_STATUS_ALL:
        return tasks_list.copy()
    elif status == FILTER_STATUS_PENDING:
        return [t for t in tasks_list if not t.complete]
    elif status == FILTER_STATUS_COMPLETED:
        return [t for t in tasks_list if t.complete]
    else:
        return tasks_list.copy()


def filter_by_priority(tasks_list: List[Task], priority: str) -> List[Task]:
    """
    Filter tasks by priority.

    Args:
        tasks_list: List of tasks to filter
        priority: all, high, medium, or low

    Returns:
        Filtered list of tasks
    """
    if priority == FILTER_PRIORITY_ALL:
        return tasks_list.copy()
    else:
        return [t for t in tasks_list if t.priority == priority]


def filter_by_tag(tasks_list: List[Task], tag: str) -> List[Task]:
    """
    Filter tasks by tag (exact match, case-insensitive).

    Args:
        tasks_list: List of tasks to filter
        tag: Tag to filter by

    Returns:
        Filtered list of tasks
    """
    tag_lower = tag.lower().strip()
    return [t for t in tasks_list if tag_lower in [tg.lower() for tg in t.tags]]


def filter_by_due_date(tasks_list: List[Task], due_filter: str) -> List[Task]:
    """
    Filter tasks by due date criteria.

    Args:
        tasks_list: List of tasks to filter
        due_filter: all, today, this_week, overdue, or no_due_date

    Returns:
        Filtered list of tasks
    """
    if due_filter == FILTER_DUE_ALL:
        return tasks_list.copy()

    now = datetime.now()
    today_start = now.replace(hour=0, minute=0, second=0, microsecond=0)
    today_end = now.replace(hour=23, minute=59, second=59, microsecond=999999)

    if due_filter == FILTER_DUE_TODAY:
        return [t for t in tasks_list if t.due_date and today_start <= t.due_date <= today_end]

    elif due_filter == FILTER_DUE_WEEK:
        week_end = now + timedelta(days=7)
        return [t for t in tasks_list if t.due_date and now <= t.due_date <= week_end]

    elif due_filter == FILTER_DUE_OVERDUE:
        return [t for t in tasks_list if t.due_date and t.due_date < now and not t.complete]

    elif due_filter == FILTER_DUE_NONE:
        return [t for t in tasks_list if t.due_date is None]

    else:
        return tasks_list.copy()
