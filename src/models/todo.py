"""Todo model representing a single task item."""

from src.constants import STATUS_PENDING


class Todo:
    """Represents a single todo item.

    Attributes:
        id: Unique integer identifier (auto-generated).
        title: Non-empty string describing the task.
        description: Optional string with additional details.
        status: Either "pending" or "completed".
    """

    def __init__(self, todo_id: int, title: str, description: str = "",
                 status: str = STATUS_PENDING) -> None:
        """Initialize a new Todo item.

        Args:
            todo_id: Unique identifier for the todo.
            title: The title of the todo (required, non-empty).
            description: Optional description for the todo.
            status: The status of the todo (default: pending).
        """
        self.id = todo_id
        self.title = title
        self.description = description
        self.status = status

    def __str__(self) -> str:
        """Return a formatted string representation of the todo.

        Returns:
            A human-readable string showing all todo attributes.
        """
        desc_display = self.description if self.description else "(no description)"
        return (
            f"[{self.id}] {self.title}\n"
            f"    Description: {desc_display}\n"
            f"    Status: {self.status}"
        )
