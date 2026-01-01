# Tasks: In-Memory Python Console Todo Application

**Input**: Design documents from `/specs/1-todo-console-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories)

**Tests**: Tests are not explicitly requested in the specification. Manual testing via acceptance scenarios.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2)
- Include exact file paths in descriptions

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create directory structure: `src/`, `src/models/`, `src/services/`, `src/cli/` per plan.md
- [x] T002 [P] Create `src/__init__.py` package marker
- [x] T003 [P] Create `src/models/__init__.py` package marker
- [x] T004 [P] Create `src/services/__init__.py` package marker
- [x] T005 [P] Create `src/cli/__init__.py` package marker
- [x] T006 [P] Create `README.md` at repository root (per constitution Principle V)

**Checkpoint**: Project structure ready for implementation ✅

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T007 Create `src/constants.py` with status values (STATUS_PENDING="pending", STATUS_COMPLETED="completed")
- [x] T008 Add menu option constants to `src/constants.py` (MENU_ADD=1, MENU_VIEW=2, etc.)
- [x] T009 Add user-facing messages to `src/constants.py` (success, error, prompt messages)
- [x] T010 Create Todo model in `src/models/todo.py` with id, title, description, status attributes
- [x] T011 Add `__str__` method to Todo model for formatted display
- [x] T012 Create TodoStore class in `src/services/todo_store.py` with `_todos` dict and `_next_id` counter
- [x] T013 Implement `add(title, description)` method in TodoStore returning new ID
- [x] T014 Implement `get_by_id(id)` method in TodoStore returning Todo or None
- [x] T015 Implement `get_all()` method in TodoStore returning list of all Todos
- [x] T016 Implement `update(id, title, description)` method in TodoStore returning success bool
- [x] T017 Implement `delete(id)` method in TodoStore returning success bool
- [x] T018 Implement `set_status(id, status)` method in TodoStore returning success bool
- [x] T019 Create `src/cli/validators.py` with `validate_non_empty_string(value)` function
- [x] T020 Add `parse_int_id(value)` function to validators returning int or None
- [x] T021 Create `src/cli/menu.py` with `display_menu()` function showing numbered options
- [x] T022 Add `get_menu_choice()` function to menu.py returning validated int or None

**Checkpoint**: Foundation ready - user story implementation can now begin ✅

---

## Phase 3: User Story 1 & 2 - Add and View Todos (Priority: P1) 🎯 MVP

**Goal**: Users can add todos and view the list of all todos

**Independent Test**: Run app → Add todo "Test" → View todos → Verify "Test" appears with ID 1, status pending

### Implementation for US1 (Add Todo)

- [x] T023 [US1] Create `handle_add_todo(store)` function in `src/cli/handlers.py`
- [x] T024 [US1] Implement title prompt with non-empty validation in add handler
- [x] T025 [US1] Implement optional description prompt in add handler
- [x] T026 [US1] Call `store.add()` and display success message with new ID

### Implementation for US2 (View Todos)

- [x] T027 [US2] Create `handle_view_todos(store)` function in `src/cli/handlers.py`
- [x] T028 [US2] Implement empty list check displaying "No todos found"
- [x] T029 [US2] Implement formatted display of all todos (ID, title, description, status)

**Checkpoint**: Users can add and view todos - MVP functional ✅

---

## Phase 4: User Story 6 - Exit Application (Priority: P1)

**Goal**: Users can exit the application gracefully

**Independent Test**: Run app → Select Exit → Verify goodbye message and termination

### Implementation for US6 (Exit)

- [x] T030 [US6] Create `src/main.py` entry point
- [x] T031 [US6] Implement main loop: display menu → get choice → dispatch to handler
- [x] T032 [US6] Implement exit option (choice 7) with goodbye message and loop termination
- [x] T033 [US6] Add invalid menu choice error handling returning to menu
- [x] T034 [US6] Add try/except for KeyboardInterrupt (Ctrl+C) graceful exit

**Checkpoint**: Complete P1 stories - Application is runnable MVP ✅

---

## Phase 5: User Story 3 - Mark Complete/Incomplete (Priority: P2)

**Goal**: Users can toggle todo status between pending and completed

**Independent Test**: Add todo → Mark complete → View (status=completed) → Mark incomplete → View (status=pending)

### Implementation for US3 (Toggle Status)

- [x] T035 [US3] Create `handle_mark_complete(store)` function in `src/cli/handlers.py`
- [x] T036 [US3] Implement ID prompt with integer validation
- [x] T037 [US3] Call `store.set_status(id, STATUS_COMPLETED)` with error handling for not found
- [x] T038 [US3] Display success message on completion
- [x] T039 [US3] Create `handle_mark_incomplete(store)` function in `src/cli/handlers.py`
- [x] T040 [US3] Implement ID prompt with integer validation (reuse pattern from T036)
- [x] T041 [US3] Call `store.set_status(id, STATUS_PENDING)` with error handling for not found
- [x] T042 [US3] Display success message on status change
- [x] T043 [US3] Wire mark complete (choice 5) and mark incomplete (choice 6) in main loop

**Checkpoint**: Status toggling works - P2 complete ✅

---

## Phase 6: User Story 4 - Update Todo (Priority: P3)

**Goal**: Users can update a todo's title and/or description

**Independent Test**: Add todo → Update title → View (new title shown) → Update description → View (new description shown)

### Implementation for US4 (Update)

- [x] T044 [US4] Create `handle_update_todo(store)` function in `src/cli/handlers.py`
- [x] T045 [US4] Implement ID prompt with integer validation and existence check
- [x] T046 [US4] Prompt for new title (allow empty to keep current, validate non-empty if provided)
- [x] T047 [US4] Prompt for new description (allow empty, empty means clear description)
- [x] T048 [US4] Call `store.update()` with appropriate parameters
- [x] T049 [US4] Display success message or error if todo not found
- [x] T050 [US4] Wire update handler (choice 3) in main loop

**Checkpoint**: Update functionality complete ✅

---

## Phase 7: User Story 5 - Delete Todo (Priority: P3)

**Goal**: Users can permanently remove a todo

**Independent Test**: Add todo → Delete by ID → View (todo gone)

### Implementation for US5 (Delete)

- [x] T051 [US5] Create `handle_delete_todo(store)` function in `src/cli/handlers.py`
- [x] T052 [US5] Implement ID prompt with integer validation
- [x] T053 [US5] Call `store.delete(id)` with error handling for not found
- [x] T054 [US5] Display success confirmation or "Todo not found" error
- [x] T055 [US5] Wire delete handler (choice 4) in main loop

**Checkpoint**: All CRUD operations complete - P3 stories done ✅

---

## Phase 8: Polish & Integration

**Purpose**: Final integration and validation

- [x] T056 Verify all imports work correctly across modules
- [x] T057 Test complete user flow: add → view → mark complete → update → delete → exit
- [x] T058 Validate all acceptance scenarios from spec.md pass manual testing
- [x] T059 [P] Update README.md with usage instructions

**Checkpoint**: Implementation complete ✅

---

## Dependencies & Execution Order

### Phase Dependencies

```
Phase 1 (Setup) ─────────────────────────────────────────────┐
    ↓                                                        │
Phase 2 (Foundational) ──────────────────────────────────────┤
    ↓                                                        │
Phase 3 (US1+US2: Add/View) ← depends on T010-T022           │
    ↓                                                        │
Phase 4 (US6: Exit + Main Loop) ← depends on Phase 3         │
    ↓                                                        │
Phase 5 (US3: Toggle) ← depends on Phase 4 (main loop exists)│
    ↓                                                        │
Phase 6 (US4: Update) ← can run parallel with Phase 5        │
    ↓                                                        │
Phase 7 (US5: Delete) ← can run parallel with Phase 5/6      │
    ↓                                                        │
Phase 8 (Polish) ← depends on all user stories               │
```

### Within Phases

- T001 must complete before T002-T006 (directories before files)
- T007-T009 can run in parallel (same file, but independent sections)
- T010-T011 must complete before T012-T018 (model before store)
- T019-T022 can run in parallel with T010-T018 (different files)
- Within each user story phase, tasks are sequential

### Parallel Opportunities

- T002, T003, T004, T005, T006 can all run in parallel after T001
- Phase 5, 6, 7 can theoretically run in parallel once Phase 4 complete

---

## Task Summary

| Phase | Tasks | User Stories Covered | Status |
|-------|-------|---------------------|--------|
| 1. Setup | T001-T006 | Infrastructure | ✅ Complete |
| 2. Foundational | T007-T022 | Core model, store, validators, menu | ✅ Complete |
| 3. Add/View (P1) | T023-T029 | US1, US2 | ✅ Complete |
| 4. Exit (P1) | T030-T034 | US6 + Main loop | ✅ Complete |
| 5. Toggle (P2) | T035-T043 | US3 | ✅ Complete |
| 6. Update (P3) | T044-T050 | US4 | ✅ Complete |
| 7. Delete (P3) | T051-T055 | US5 | ✅ Complete |
| 8. Polish | T056-T059 | Integration | ✅ Complete |

**Total Tasks**: 59
**Completed**: 59
**Remaining**: 0

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently

## Implementation Completed

**Date**: 2026-01-01
**All 59 tasks completed successfully.**
