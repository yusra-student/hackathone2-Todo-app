"""Operation handlers for the CLI."""

from src.services.todo_store import TodoStore
from src.cli.validators import validate_non_empty_string, parse_int_id
from src.constants import (
    STATUS_PENDING, STATUS_COMPLETED,
    MSG_TODO_ADDED, MSG_TODO_UPDATED, MSG_TODO_DELETED,
    MSG_TODO_MARKED_COMPLETE, MSG_TODO_MARKED_INCOMPLETE,
    MSG_TODO_NOT_FOUND, MSG_EMPTY_TITLE, MSG_INVALID_ID, MSG_NO_TODOS,
    PROMPT_TITLE, PROMPT_DESCRIPTION, PROMPT_TODO_ID,
    PROMPT_NEW_TITLE, PROMPT_NEW_DESCRIPTION
)


def handle_add_todo(store: TodoStore) -> None:
    """Handle adding a new todo item.

    Args:
        store: The TodoStore instance to add the todo to.
    """
    # Get title with validation
    title = input(PROMPT_TITLE).strip()
    if not validate_non_empty_string(title):
        print(MSG_EMPTY_TITLE)
        return

    # Get optional description
    description = input(PROMPT_DESCRIPTION).strip()

    # Add todo and display success message
    todo_id = store.add(title, description)
    print(MSG_TODO_ADDED.format(id=todo_id))


def handle_view_todos(store: TodoStore) -> None:
    """Handle viewing all todo items.

    Args:
        store: The TodoStore instance to retrieve todos from.
    """
    todos = store.get_all()

    if not todos:
        print(MSG_NO_TODOS)
        return

    print("\n" + "-" * 40)
    print("         YOUR TODOS")
    print("-" * 40)
    for todo in todos:
        print(todo)
        print("-" * 40)


def handle_update_todo(store: TodoStore) -> None:
    """Handle updating a todo's title and/or description.

    Args:
        store: The TodoStore instance containing the todo.
    """
    # Get and validate ID
    id_input = input(PROMPT_TODO_ID)
    todo_id = parse_int_id(id_input)

    if todo_id is None:
        print(MSG_INVALID_ID)
        return

    # Check if todo exists
    todo = store.get_by_id(todo_id)
    if todo is None:
        print(MSG_TODO_NOT_FOUND)
        return

    # Get new title (empty to keep current)
    new_title = input(PROMPT_NEW_TITLE).strip()
    if new_title and not validate_non_empty_string(new_title):
        print(MSG_EMPTY_TITLE)
        return

    # Get new description (empty to keep current)
    new_description = input(PROMPT_NEW_DESCRIPTION)

    # Update with provided values
    title_to_set = new_title if new_title else None
    desc_to_set = new_description if new_description else None

    store.update(todo_id, title_to_set, desc_to_set)
    print(MSG_TODO_UPDATED)


def handle_delete_todo(store: TodoStore) -> None:
    """Handle deleting a todo by ID.

    Args:
        store: The TodoStore instance containing the todo.
    """
    # Get and validate ID
    id_input = input(PROMPT_TODO_ID)
    todo_id = parse_int_id(id_input)

    if todo_id is None:
        print(MSG_INVALID_ID)
        return

    # Attempt to delete
    if store.delete(todo_id):
        print(MSG_TODO_DELETED)
    else:
        print(MSG_TODO_NOT_FOUND)


def handle_mark_complete(store: TodoStore) -> None:
    """Handle marking a todo as complete.

    Args:
        store: The TodoStore instance containing the todo.
    """
    # Get and validate ID
    id_input = input(PROMPT_TODO_ID)
    todo_id = parse_int_id(id_input)

    if todo_id is None:
        print(MSG_INVALID_ID)
        return

    # Attempt to set status
    if store.set_status(todo_id, STATUS_COMPLETED):
        print(MSG_TODO_MARKED_COMPLETE)
    else:
        print(MSG_TODO_NOT_FOUND)


def handle_mark_incomplete(store: TodoStore) -> None:
    """Handle marking a todo as incomplete (pending).

    Args:
        store: The TodoStore instance containing the todo.
    """
    # Get and validate ID
    id_input = input(PROMPT_TODO_ID)
    todo_id = parse_int_id(id_input)

    if todo_id is None:
        print(MSG_INVALID_ID)
        return

    # Attempt to set status
    if store.set_status(todo_id, STATUS_PENDING):
        print(MSG_TODO_MARKED_INCOMPLETE)
    else:
        print(MSG_TODO_NOT_FOUND)
