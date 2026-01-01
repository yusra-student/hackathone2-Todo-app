"""Constants for the Todo application."""

# Status values (T007)
STATUS_PENDING = "pending"
STATUS_COMPLETED = "completed"

# Menu options (T008)
MENU_ADD = 1
MENU_VIEW = 2
MENU_UPDATE = 3
MENU_DELETE = 4
MENU_MARK_COMPLETE = 5
MENU_MARK_INCOMPLETE = 6
MENU_EXIT = 7

# User-facing messages (T009)
# Success messages
MSG_TODO_ADDED = "Todo added successfully with ID: {id}"
MSG_TODO_UPDATED = "Todo updated successfully."
MSG_TODO_DELETED = "Todo deleted successfully."
MSG_TODO_MARKED_COMPLETE = "Todo marked as completed."
MSG_TODO_MARKED_INCOMPLETE = "Todo marked as pending."
MSG_GOODBYE = "Goodbye!"

# Error messages
MSG_TODO_NOT_FOUND = "Todo not found."
MSG_INVALID_INPUT = "Invalid input. Please try again."
MSG_INVALID_MENU_CHOICE = "Invalid menu choice. Please select a valid option."
MSG_EMPTY_TITLE = "Title cannot be empty."
MSG_INVALID_ID = "Invalid ID format. Please enter a number."
MSG_NO_TODOS = "No todos found."

# Prompt messages
PROMPT_TITLE = "Enter title: "
PROMPT_DESCRIPTION = "Enter description (optional): "
PROMPT_TODO_ID = "Enter todo ID: "
PROMPT_NEW_TITLE = "Enter new title (leave empty to keep current): "
PROMPT_NEW_DESCRIPTION = "Enter new description (leave empty to keep current): "
PROMPT_MENU_CHOICE = "Enter your choice: "
