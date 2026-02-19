"""
Module for managing tasks in the Todo CLI App.

Extended with advanced intelligent features:
- Recurring tasks with auto-reschedule
- Due dates with time (datetime)
- Reminder system
"""

from dataclasses import dataclass, field
from typing import List, Optional, Tuple
from datetime import date, datetime, timedelta
import calendar

from models.priority import validate_priority, normalize_priority, VALID_PRIORITIES
from models.tags import parse_tags, normalize_tags


# Valid recurrence types
VALID_RECURRENCES = ["none", "daily", "weekly", "monthly", "yearly"]


@dataclass
class Task:
    """
    Represents a task in the Todo CLI App.

    Attributes:
        id: Unique identifier for the task
        title: Task title (required, non-empty)
        description: Task description (optional)
        complete: Completion status (default False)
        priority: Priority level - high, medium, low (default: medium)
        tags: List of tag strings (default: empty list)
        due_date: Optional due date as datetime (default: None)
        recurrence: Recurrence pattern - none, daily, weekly, monthly, yearly (default: "none")
        recurrence_interval: Number of recurrence periods (default: 1)
        last_rescheduled: When task was last rescheduled (default: None)
    """
    id: int
    title: str
    description: str = ""
    complete: bool = False
    priority: str = "medium"
    tags: List[str] = field(default_factory=list)
    due_date: Optional[datetime] = None
    recurrence: str = "none"
    recurrence_interval: int = 1
    last_rescheduled: Optional[datetime] = None


# In-memory storage for tasks
tasks: List[Task] = []
next_id: int = 1


def parse_due_date(due_date_str: str) -> Optional[datetime]:
    """
    Parse a due date string into a datetime object.
    
    Accepts formats:
    - "YYYY-MM-DD HH:MM" (full datetime)
    - "YYYY-MM-DD" (date only, defaults to 23:59)
    
    Args:
        due_date_str: Date string to parse
        
    Returns:
        datetime object or None if input is empty/invalid
        
    Raises:
        ValueError: If format is invalid
    """
    if not due_date_str or not due_date_str.strip():
        return None
    
    due_date_str = due_date_str.strip()
    
    # Try full datetime format first
    try:
        return datetime.strptime(due_date_str, "%Y-%m-%d %H:%M")
    except ValueError:
        pass
    
    # Try date-only format (defaults to 23:59)
    try:
        date_only = datetime.strptime(due_date_str, "%Y-%m-%d")
        return date_only.replace(hour=23, minute=59)
    except ValueError:
        raise ValueError(f"Invalid date format: {due_date_str}. Use YYYY-MM-DD or YYYY-MM-DD HH:MM")


def validate_recurrence(recurrence: str) -> bool:
    """
    Validate recurrence type.
    
    Args:
        recurrence: Recurrence string to validate
        
    Returns:
        True if valid, False otherwise
    """
    return recurrence.lower() in VALID_RECURRENCES


def validate_recurrence_interval(interval: int) -> bool:
    """
    Validate recurrence interval.
    
    Args:
        interval: Interval to validate
        
    Returns:
        True if valid (>= 1), False otherwise
    """
    return isinstance(interval, int) and interval >= 1


def calculate_next_due_date(current_due: datetime, recurrence: str, interval: int) -> datetime:
    """
    Calculate the next due date based on recurrence pattern.
    
    Args:
        current_due: Current due date
        recurrence: Recurrence type (daily, weekly, monthly, yearly)
        interval: Recurrence interval (e.g., 1 for every, 2 for every other)
        
    Returns:
        New due date as datetime
    """
    if recurrence == "daily":
        return current_due + timedelta(days=interval)
    elif recurrence == "weekly":
        return current_due + timedelta(weeks=interval)
    elif recurrence == "monthly":
        # Handle month-end dates correctly
        current_day = current_due.day
        new_month = current_due.month + interval
        new_year = current_due.year
        
        # Adjust year if month exceeds 12
        while new_month > 12:
            new_month -= 12
            new_year += 1
        
        # Get last day of new month
        _, last_day = calendar.monthrange(new_year, new_month)
        new_day = min(current_day, last_day)
        
        return current_due.replace(year=new_year, month=new_month, day=new_day)
    elif recurrence == "yearly":
        # Handle leap year (Feb 29 -> Feb 28 in non-leap years)
        new_year = current_due.year + interval
        new_month = current_due.month
        
        # Check for Feb 29 in non-leap year
        if current_due.month == 2 and current_due.day == 29:
            if not calendar.isleap(new_year):
                return current_due.replace(year=new_year, month=2, day=28)
        
        return current_due.replace(year=new_year)
    else:
        return current_due


def reschedule_task(original_task: Task, current_time: datetime) -> Task:
    """
    Create a new task instance with advanced due date for recurring tasks.
    
    Args:
        original_task: The completed recurring task
        current_time: Current datetime for tracking
        
    Returns:
        New Task instance with advanced due date
    """
    global next_id
    
    # Calculate new due date
    new_due_date = calculate_next_due_date(
        original_task.due_date,
        original_task.recurrence,
        original_task.recurrence_interval
    )
    
    # Create new task with same properties
    new_task = Task(
        id=next_id,
        title=original_task.title,
        description=original_task.description,
        priority=original_task.priority,
        tags=original_task.tags.copy(),
        due_date=new_due_date,
        recurrence=original_task.recurrence,
        recurrence_interval=original_task.recurrence_interval,
        last_rescheduled=current_time
    )
    
    tasks.append(new_task)
    next_id += 1
    
    return new_task


def is_overdue(task: Task) -> bool:
    """
    Check if a task is overdue.
    
    Args:
        task: Task to check
        
    Returns:
        True if task is overdue (past due date and not complete)
    """
    if task.due_date is None or task.complete:
        return False
    return task.due_date < datetime.now()


def check_reminders() -> Tuple[List[Task], List[Task]]:
    """
    Check for tasks that are due soon or overdue.
    
    Returns:
        Tuple of (due_soon_tasks, overdue_tasks)
        - due_soon: due within 5 minutes
        - overdue: past due date
    """
    due_soon = []
    overdue = []
    
    now = datetime.now()
    five_minutes = timedelta(minutes=5)
    
    for task in tasks:
        if task.complete or task.due_date is None:
            continue
        
        time_until_due = task.due_date - now
        
        if time_until_due < timedelta(0):
            # Overdue
            overdue.append(task)
        elif time_until_due <= five_minutes:
            # Due soon (within 5 minutes)
            due_soon.append(task)
    
    return (due_soon, overdue)


def add_task(title: str, description: str = "", priority: str = "medium", 
             tags_input: str = "", due_date_input: Optional[str] = None,
             recurrence: str = "none", recurrence_interval: int = 1) -> Task:
    """
    Add a new task to the in-memory storage.

    Args:
        title: Task title (required, non-empty)
        description: Task description (optional)
        priority: Task priority - high, medium, low (default: medium)
        tags_input: Comma or space-separated tags string (optional)
        due_date_input: Due date as string (YYYY-MM-DD or YYYY-MM-DD HH:MM)
        recurrence: Recurrence type (none, daily, weekly, monthly, yearly)
        recurrence_interval: Recurrence interval (default: 1)

    Returns:
        The newly created Task object

    Raises:
        ValueError: If title is empty, priority is invalid, or recurrence is invalid
    """
    global next_id

    if not title or not title.strip():
        raise ValueError("Title cannot be empty")

    # Validate and normalize priority
    if not validate_priority(priority):
        raise ValueError(f"Invalid priority: {priority}. Must be one of: {', '.join(VALID_PRIORITIES)}")
    normalized_priority = normalize_priority(priority)

    # Parse and normalize tags
    task_tags = parse_tags(tags_input)
    
    # Parse due date
    task_due_date = None
    if due_date_input:
        try:
            task_due_date = parse_due_date(due_date_input)
        except ValueError as e:
            raise ValueError(str(e))

    # Validate recurrence
    if not validate_recurrence(recurrence):
        raise ValueError(f"Invalid recurrence: {recurrence}. Must be one of: {', '.join(VALID_RECURRENCES)}")
    
    if not validate_recurrence_interval(recurrence_interval):
        raise ValueError(f"Invalid recurrence interval: {recurrence_interval}. Must be >= 1")

    task = Task(
        id=next_id,
        title=title.strip(),
        description=description.strip(),
        priority=normalized_priority,
        tags=task_tags,
        due_date=task_due_date,
        recurrence=recurrence,
        recurrence_interval=recurrence_interval
    )
    tasks.append(task)
    next_id += 1

    return task


def view_tasks() -> List[Task]:
    """
    Retrieve all tasks from in-memory storage.
    
    Returns:
        List of all Task objects
    """
    return tasks.copy()


def update_task(task_id: int, title: Optional[str] = None, description: Optional[str] = None,
                priority: Optional[str] = None, tags_input: Optional[str] = None,
                due_date_input: Optional[str] = None, recurrence: Optional[str] = None,
                recurrence_interval: Optional[int] = None) -> Task:
    """
    Update an existing task's fields.

    Args:
        task_id: ID of the task to update
        title: New title (optional)
        description: New description (optional)
        priority: New priority (optional)
        tags_input: New tags (optional)
        due_date_input: New due date (optional)
        recurrence: New recurrence type (optional)
        recurrence_interval: New recurrence interval (optional)

    Returns:
        The updated Task object

    Raises:
        ValueError: If task_id doesn't exist or validation fails
    """
    task_index = None
    for i, task in enumerate(tasks):
        if task.id == task_id:
            task_index = i
            break

    if task_index is None:
        raise ValueError(f"Task with ID {task_id} does not exist")

    task = tasks[task_index]

    if title is not None:
        if not title.strip():
            raise ValueError("Title cannot be empty")
        task.title = title.strip()

    if description is not None:
        task.description = description.strip()

    if priority is not None:
        if not validate_priority(priority):
            raise ValueError(f"Invalid priority: {priority}. Must be one of: {', '.join(VALID_PRIORITIES)}")
        task.priority = normalize_priority(priority)

    if tags_input is not None:
        task.tags = parse_tags(tags_input)
    
    if due_date_input is not None:
        try:
            task.due_date = parse_due_date(due_date_input)
        except ValueError:
            pass  # Ignore invalid dates

    if recurrence is not None:
        if not validate_recurrence(recurrence):
            raise ValueError(f"Invalid recurrence: {recurrence}. Must be one of: {', '.join(VALID_RECURRENCES)}")
        task.recurrence = recurrence

    if recurrence_interval is not None:
        if not validate_recurrence_interval(recurrence_interval):
            raise ValueError(f"Invalid recurrence interval: {recurrence_interval}. Must be >= 1")
        task.recurrence_interval = recurrence_interval

    return task


def delete_task(task_id: int) -> bool:
    """
    Remove a task from in-memory storage.
    
    Args:
        task_id: ID of the task to delete
        
    Returns:
        True if task was deleted, False if task didn't exist
    """
    global tasks
    
    initial_length = len(tasks)
    tasks = [task for task in tasks if task.id != task_id]
    
    return len(tasks) < initial_length


def mark_complete(task_id: int, complete: bool = True) -> Task:
    """
    Update the completion status of a task.
    If task is recurring, creates a new task instance with advanced due date.
    
    Args:
        task_id: ID of the task to update
        complete: New completion status (default True)
        
    Returns:
        The updated Task object (or the new task if recurring)
        
    Raises:
        ValueError: If task_id doesn't exist
    """
    for task in tasks:
        if task.id == task_id:
            task.complete = complete
            
            # If marking complete and task is recurring, create new instance
            if complete and task.recurrence != "none":
                current_time = datetime.now()
                new_task = reschedule_task(task, current_time)
                print(f"\nRecurring task rescheduled. New task ID: {new_task.id}")
                print(f"New due date: {new_task.due_date.strftime('%Y-%m-%d %H:%M') if new_task.due_date else 'none'}")
                return new_task
            
            return task
    
    raise ValueError(f"Task with ID {task_id} does not exist")


def get_next_id() -> int:
    """
    Get the next available ID for a new task.
    
    Returns:
        The next available ID
    """
    return next_id
