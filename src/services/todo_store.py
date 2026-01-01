"""In-memory storage service for Todo items."""

from typing import Optional

from src.models.todo import Todo
from src.constants import STATUS_PENDING


class TodoStore:
    """In-memory storage for Todo items.

    Maintains a dictionary of todos keyed by ID and tracks
    the next available ID for auto-generation.
    """

    def __init__(self) -> None:
        """Initialize an empty todo store."""
        self._todos: dict[int, Todo] = {}
        self._next_id: int = 1

    def add(self, title: str, description: str = "") -> int:
        """Add a new todo item.

        Args:
            title: The title of the todo (required).
            description: Optional description for the todo.

        Returns:
            The ID assigned to the new todo.
        """
        todo_id = self._next_id
        self._todos[todo_id] = Todo(
            todo_id=todo_id,
            title=title,
            description=description,
            status=STATUS_PENDING
        )
        self._next_id += 1
        return todo_id

    def get_by_id(self, todo_id: int) -> Optional[Todo]:
        """Get a todo by its ID.

        Args:
            todo_id: The ID of the todo to retrieve.

        Returns:
            The Todo if found, None otherwise.
        """
        return self._todos.get(todo_id)

    def get_all(self) -> list[Todo]:
        """Get all todos.

        Returns:
            A list of all Todo items.
        """
        return list(self._todos.values())

    def update(self, todo_id: int, title: Optional[str] = None,
               description: Optional[str] = None) -> bool:
        """Update a todo's title and/or description.

        Args:
            todo_id: The ID of the todo to update.
            title: New title (None to keep current).
            description: New description (None to keep current).

        Returns:
            True if the todo was found and updated, False otherwise.
        """
        todo = self._todos.get(todo_id)
        if todo is None:
            return False

        if title is not None:
            todo.title = title
        if description is not None:
            todo.description = description

        return True

    def delete(self, todo_id: int) -> bool:
        """Delete a todo by its ID.

        Args:
            todo_id: The ID of the todo to delete.

        Returns:
            True if the todo was found and deleted, False otherwise.
        """
        if todo_id in self._todos:
            del self._todos[todo_id]
            return True
        return False

    def set_status(self, todo_id: int, status: str) -> bool:
        """Set the status of a todo.

        Args:
            todo_id: The ID of the todo to update.
            status: The new status value.

        Returns:
            True if the todo was found and updated, False otherwise.
        """
        todo = self._todos.get(todo_id)
        if todo is None:
            return False

        todo.status = status
        return True
