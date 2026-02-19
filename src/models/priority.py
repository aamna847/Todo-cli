"""
Priority module for the Todo CLI App.

Provides priority levels and validation for tasks.
"""

from enum import Enum


class Priority(str, Enum):
    """Priority levels for tasks."""
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"


# Valid priority values as a list for easy validation
VALID_PRIORITIES = ["high", "medium", "low"]

# Visual indicators for each priority level
PRIORITY_INDICATORS = {
    "high": "[!!!]",
    "medium": "[!!]",
    "low": "[!]",
}


def validate_priority(priority: str) -> bool:
    """
    Validate that a priority value is valid.

    Args:
        priority: The priority value to validate

    Returns:
        True if valid, False otherwise
    """
    return priority.lower() in VALID_PRIORITIES


def normalize_priority(priority: str) -> str:
    """
    Normalize a priority value to lowercase.

    Args:
        priority: The priority value to normalize

    Returns:
        Lowercase priority value

    Raises:
        ValueError: If priority is invalid
    """
    normalized = priority.lower().strip()
    if not validate_priority(normalized):
        raise ValueError(f"Invalid priority: {priority}. Must be one of: {', '.join(VALID_PRIORITIES)}")
    return normalized


def get_priority_indicator(priority: str) -> str:
    """
    Get the visual indicator for a priority level.

    Args:
        priority: The priority level

    Returns:
        Visual indicator string (e.g., [!!!] for high)
    """
    return PRIORITY_INDICATORS.get(priority.lower(), "[?]")
