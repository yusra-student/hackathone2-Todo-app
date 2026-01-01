"""Main entry point for the Todo application."""

from src.services.todo_store import TodoStore
from src.cli.menu import display_menu, get_menu_choice
from src.cli.handlers import (
    handle_add_todo,
    handle_view_todos,
    handle_update_todo,
    handle_delete_todo,
    handle_mark_complete,
    handle_mark_incomplete
)
from src.constants import (
    MENU_ADD, MENU_VIEW, MENU_UPDATE, MENU_DELETE,
    MENU_MARK_COMPLETE, MENU_MARK_INCOMPLETE, MENU_EXIT,
    MSG_GOODBYE, MSG_INVALID_MENU_CHOICE
)


def main() -> None:
    """Run the main application loop."""
    store = TodoStore()

    print("\nWelcome to the Todo Application!")

    while True:
        try:
            display_menu()
            choice = get_menu_choice()

            if choice is None:
                continue

            if choice == MENU_ADD:
                handle_add_todo(store)
            elif choice == MENU_VIEW:
                handle_view_todos(store)
            elif choice == MENU_UPDATE:
                handle_update_todo(store)
            elif choice == MENU_DELETE:
                handle_delete_todo(store)
            elif choice == MENU_MARK_COMPLETE:
                handle_mark_complete(store)
            elif choice == MENU_MARK_INCOMPLETE:
                handle_mark_incomplete(store)
            elif choice == MENU_EXIT:
                print(MSG_GOODBYE)
                break
            else:
                print(MSG_INVALID_MENU_CHOICE)

        except KeyboardInterrupt:
            print(f"\n{MSG_GOODBYE}")
            break


if __name__ == "__main__":
    main()
