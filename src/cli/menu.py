"""Menu display and navigation for the CLI."""

from typing import Optional

from src.constants import (
    MENU_ADD, MENU_VIEW, MENU_UPDATE, MENU_DELETE,
    MENU_MARK_COMPLETE, MENU_MARK_INCOMPLETE, MENU_EXIT,
    PROMPT_MENU_CHOICE, MSG_INVALID_ID
)
from src.cli.validators import parse_int_id


def display_menu() -> None:
    """Display the main menu with numbered options."""
    print("\n" + "=" * 40)
    print("       TODO APPLICATION - MENU")
    print("=" * 40)
    print(f"  {MENU_ADD}. Add Todo")
    print(f"  {MENU_VIEW}. View Todos")
    print(f"  {MENU_UPDATE}. Update Todo")
    print(f"  {MENU_DELETE}. Delete Todo")
    print(f"  {MENU_MARK_COMPLETE}. Mark Complete")
    print(f"  {MENU_MARK_INCOMPLETE}. Mark Incomplete")
    print(f"  {MENU_EXIT}. Exit")
    print("=" * 40)


def get_menu_choice() -> Optional[int]:
    """Get and validate the user's menu choice.

    Returns:
        The menu choice as an integer, or None if invalid.
    """
    user_input = input(PROMPT_MENU_CHOICE)
    choice = parse_int_id(user_input)

    if choice is None:
        print(MSG_INVALID_ID)
        return None

    return choice
