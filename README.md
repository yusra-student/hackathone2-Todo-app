# Phase-I In-Memory Python Console Todo Application

A simple command-line todo application that stores all data in memory.

## Requirements

- Python 3.13+

## Features

- Add todo items with title and optional description
- View all todo items
- Update todo title and description
- Delete todo items
- Mark todos as complete or incomplete

## Quick Start

```bash
# Run the application
python -m src.main
```

## Menu Options

When you run the application, you'll see this menu:

```
========================================
       TODO APPLICATION - MENU
========================================
  1. Add Todo
  2. View Todos
  3. Update Todo
  4. Delete Todo
  5. Mark Complete
  6. Mark Incomplete
  7. Exit
========================================
```

## Example Usage

1. **Add a todo**: Select option 1, enter a title, and optionally a description
2. **View todos**: Select option 2 to see all your todos
3. **Mark complete**: Select option 5 and enter the todo ID
4. **Update a todo**: Select option 3, enter the ID, then new title/description
5. **Delete a todo**: Select option 4 and enter the todo ID
6. **Exit**: Select option 7 to quit

## Project Structure

```
src/
├── __init__.py          # Package marker
├── main.py              # Application entry point
├── constants.py         # Status values, menu options, messages
├── models/
│   ├── __init__.py
│   └── todo.py          # Todo data class
├── services/
│   ├── __init__.py
│   └── todo_store.py    # In-memory storage and CRUD operations
└── cli/
    ├── __init__.py
    ├── menu.py          # Menu display and navigation
    ├── handlers.py      # Operation handlers
    └── validators.py    # Input validation utilities
```

## Notes

- Data is stored in memory only and will not persist between runs
- Python 3.13+ is required
- No external dependencies needed (standard library only)

## License

This project is for educational purposes.
