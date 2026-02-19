"""
Search module for the Todo CLI App.

Provides keyword search functionality across tasks.
"""

from typing import List
from todo import Task


def search_tasks(tasks_list: List[Task], query: str) -> List[Task]:
    """
    Search tasks by keyword across title, description, and tags.

    Args:
        tasks_list: List of tasks to search
        query: Search query string

    Returns:
        List of matching tasks
    """
    if not query or not query.strip():
        return tasks_list.copy()
    
    query_lower = query.strip().lower()
    
    # Special handling: if query starts with #, search only tags
    if query_lower.startswith('#'):
        tag_query = query_lower[1:].strip()
        return [task for task in tasks_list if _matches_tag(task, tag_query)]
    
    # Search across title, description, and tags
    results = []
    for task in tasks_list:
        if _matches_query(task, query_lower):
            results.append(task)
    
    return results


def _matches_query(task: Task, query: str) -> bool:
    """Check if a task matches the search query."""
    # Search in title
    if query in task.title.lower():
        return True
    
    # Search in description
    if query in task.description.lower():
        return True
    
    # Search in tags
    if _matches_tag(task, query):
        return True
    
    return False


def _matches_tag(task: Task, tag_query: str) -> bool:
    """Check if a task's tags match the query."""
    for tag in task.tags:
        if tag_query in tag.lower():
            return True
    return False
