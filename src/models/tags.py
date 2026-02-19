"""
Tags module for the Todo CLI App.

Provides tag parsing, normalization, and validation utilities.
"""

from typing import List


# Maximum length for individual tags
MAX_TAG_LENGTH = 20


def parse_tags(tags_input: str) -> List[str]:
    """
    Parse a tags input string into a list of tags.

    Supports comma-separated or space-separated tags.

    Args:
        tags_input: Raw tags input string (e.g., "work, urgent, python")

    Returns:
        List of normalized tag strings
    """
    if not tags_input or not tags_input.strip():
        return []

    # Split by comma or whitespace
    # First replace commas with spaces, then split by whitespace
    normalized = tags_input.replace(",", " ")
    raw_tags = normalized.split()

    # Normalize each tag
    return [normalize_tag(tag) for tag in raw_tags if tag.strip()]


def normalize_tag(tag: str) -> str:
    """
    Normalize a single tag.

    - Strip whitespace
    - Convert to lowercase
    - Truncate to max length if needed

    Args:
        tag: Raw tag string

    Returns:
        Normalized tag string
    """
    normalized = tag.strip().lower()
    if len(normalized) > MAX_TAG_LENGTH:
        normalized = normalized[:MAX_TAG_LENGTH]
    return normalized


def normalize_tags(tags: List[str]) -> List[str]:
    """
    Normalize a list of tags.

    Args:
        tags: List of tag strings

    Returns:
        List of normalized tag strings
    """
    return [normalize_tag(tag) for tag in tags]


def validate_tags(tags: List[str]) -> bool:
    """
    Validate a list of tags.

    Args:
        tags: List of tag strings to validate

    Returns:
        True if all tags are valid, False otherwise
    """
    for tag in tags:
        if not tag or not tag.strip():
            return False
        if len(tag) > MAX_TAG_LENGTH:
            return False
    return True


def format_tags(tags: List[str], prefix: str = "", separator: str = ", ") -> str:
    """
    Format a list of tags for display.

    Args:
        tags: List of tag strings
        prefix: Optional prefix for each tag (e.g., "#")
        separator: Separator between tags

    Returns:
        Formatted tags string
    """
    if not tags:
        return ""

    formatted = [f"{prefix}{tag}" for tag in tags]
    return separator.join(formatted)


def has_tag(tags: List[str], search_tag: str) -> bool:
    """
    Check if a tag exists in the list (case-insensitive).

    Args:
        tags: List of tag strings
        search_tag: Tag to search for

    Returns:
        True if tag is found, False otherwise
    """
    normalized_search = normalize_tag(search_tag)
    return normalized_search in [normalize_tag(t) for t in tags]
