# Implementation Plan: In-Memory Python Console Todo Application

**Branch**: `1-todo-console-app` | **Date**: 2026-01-01 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `/specs/1-todo-console-app/spec.md`

## Summary

Build a command-line todo application in Python 3.13+ that enables users to create, view, update, delete, and toggle completion status of todo items. All data is stored in memory using Python data structures, with a menu-driven console interface for user interaction.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: None (standard library only)
**Storage**: In-memory (Python dictionary/list)
**Testing**: Manual testing per acceptance scenarios (unittest available if needed)
**Target Platform**: Any platform with Python 3.13+ and terminal access
**Project Type**: Single project
**Performance Goals**: Immediate response for all operations (in-memory)
**Constraints**: No persistence, no external packages, CLI only
**Scale/Scope**: Single user, single session, unlimited todos in memory

## Constitution Check

*GATE: Must pass before implementation. All items verified.*

| Principle | Requirement | Status |
|-----------|-------------|--------|
| I. Spec-Driven | Specification approved before plan | ✅ PASS |
| II. Agentic Workflow | Following Spec → Plan → Tasks → Implement | ✅ PASS |
| III. Technical Constraints | Python 3.13+, in-memory, CLI only | ✅ PASS |
| IV. Code Quality | Clean code principles defined | ✅ PASS |
| V. Project Structure | /src, /specs, README.md, CLAUDE.md | ✅ PASS |
| VI. Feature Scope | CRUD + toggle only (Phase-I) | ✅ PASS |
| VII. Review & Approval | Spec reviewed, plan in progress | ✅ PASS |

## Project Structure

### Documentation (this feature)

```text
specs/1-todo-console-app/
├── spec.md              # Feature specification
├── plan.md              # This file (implementation plan)
├── checklists/
│   └── requirements.md  # Spec validation checklist
└── tasks.md             # Task breakdown (created by /sp.tasks)
```

### Source Code (repository root)

```text
src/
├── __init__.py          # Package marker
├── main.py              # Application entry point
├── models/
│   ├── __init__.py
│   └── todo.py          # Todo data class
├── services/
│   ├── __init__.py
│   └── todo_store.py    # In-memory storage and CRUD operations
├── cli/
│   ├── __init__.py
│   ├── menu.py          # Menu display and navigation
│   ├── handlers.py      # Operation handlers (add, view, etc.)
│   └── validators.py    # Input validation utilities
└── constants.py         # Status values, menu options, messages
```

**Structure Decision**: Single project layout selected per constitution Principle V. Separation of concerns achieved through models/, services/, and cli/ subdirectories.

## Implementation Steps

### Step 1: Project Structure Setup

Establish the directory structure and Python package configuration as defined above. Create all necessary `__init__.py` files to enable proper imports. Ensure README.md and CLAUDE.md exist at repository root.

### Step 2: Constants and Configuration

Define all constant values in a single location: status values ("pending", "completed"), menu option numbers, user-facing messages (success, error, prompts). This supports Principle IV (no magic numbers/hardcoded strings).

### Step 3: Todo Data Model

Create the Todo entity as a data class or simple class with four attributes: id (int), title (str), description (str), and status (str). The model represents a single todo item and provides a string representation for display.

### Step 4: In-Memory Storage (TodoStore)

Implement the TodoStore service that maintains a dictionary of todos keyed by ID and tracks the next available ID. Provide methods for all CRUD operations: add (returns new ID), get_by_id, get_all, update, delete, and toggle_status.

### Step 5: Input Validation

Create validation utilities for user input: validate non-empty strings for titles, parse and validate integer IDs, handle invalid/non-numeric input gracefully. Return clear error messages for each validation failure.

### Step 6: Menu Display

Implement the main menu display showing numbered options: (1) Add Todo, (2) View Todos, (3) Update Todo, (4) Delete Todo, (5) Mark Complete, (6) Mark Incomplete, (7) Exit. Include clear formatting for readability.

### Step 7: Add Todo Handler

Implement the add operation flow: prompt for title (validate non-empty), prompt for optional description (accept empty), create todo via TodoStore, display success message with assigned ID.

### Step 8: View Todos Handler

Implement the view operation: retrieve all todos from TodoStore, format and display each todo's ID, title, description, and status. Handle empty list case with "No todos found" message.

### Step 9: Update Todo Handler

Implement the update operation flow: prompt for todo ID, validate ID exists, prompt for new title (validate non-empty or keep current), prompt for new description (allow empty), update via TodoStore, display success message.

### Step 10: Delete Todo Handler

Implement the delete operation flow: prompt for todo ID, validate ID exists, delete via TodoStore, display confirmation message. Handle non-existent ID with error message.

### Step 11: Toggle Status Handlers

Implement mark complete and mark incomplete operations: prompt for todo ID, validate ID exists, call toggle_status on TodoStore with target status, display success message showing new status.

### Step 12: Main Application Loop

Create the main entry point that initializes TodoStore, runs the menu loop, dispatches to appropriate handlers based on user selection, handles exit gracefully with goodbye message. Wrap in try/except for unexpected errors.

### Step 13: Error Handling Integration

Ensure all handlers catch and display appropriate error messages for: invalid menu selection, invalid ID format, non-existent todo ID, empty title on create/update. Return user to main menu after errors.

### Step 14: Final Integration and Validation

Connect all components, verify imports work correctly, test complete user flows for each user story. Validate against all acceptance scenarios in the specification.

## Complexity Tracking

> No constitution violations detected. Structure follows minimal viable approach.

| Aspect | Decision | Rationale |
|--------|----------|-----------|
| Storage | Dictionary by ID | O(1) lookup, simple implementation |
| Model | Data class | Minimal, clear structure |
| CLI | Separate handlers | Single responsibility per operation |

## Dependencies Between Steps

```
Step 1 (Structure)
    ↓
Step 2 (Constants) ←──────────────────┐
    ↓                                 │
Step 3 (Todo Model)                   │
    ↓                                 │
Step 4 (TodoStore) ───────────────────┤
    ↓                                 │
Step 5 (Validation) ──────────────────┤
    ↓                                 │
Step 6 (Menu) ────────────────────────┤
    ↓                                 │
Steps 7-11 (Handlers) ← depend on 4,5,6
    ↓
Step 12 (Main Loop) ← depends on all handlers
    ↓
Step 13 (Error Handling) ← integrates across all
    ↓
Step 14 (Validation) ← final integration
```

## Risk Considerations

1. **ID Generation**: Sequential IDs may have gaps after deletions. Acceptable for Phase-I; no ID reuse required.

2. **Input Handling**: Python's `input()` blocks; Ctrl+C handling should exit gracefully.

3. **Memory**: No upper bound on todos. Acceptable for Phase-I; real-world usage unlikely to exhaust memory.

## Next Steps

Run `/sp.tasks` to generate the detailed task breakdown from this plan.
