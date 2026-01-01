"""Input validation utilities for the CLI."""

from typing import Optional


def validate_non_empty_string(value: str) -> bool:
    """Validate that a string is non-empty after stripping whitespace.

    Args:
        value: The string to validate.

    Returns:
        True if the string is non-empty, False otherwise.
    """
    return bool(value and value.strip())


def parse_int_id(value: str) -> Optional[int]:
    """Parse a string value as an integer ID.

    Args:
        value: The string to parse.

    Returns:
        The parsed integer if valid, None otherwise.
    """
    try:
        return int(value.strip())
    except (ValueError, AttributeError):
        return None
