<!--
SYNC IMPACT REPORT
==================
Version Change: N/A → 1.0.0 (Initial ratification)

Added Principles:
- I. Spec-Driven Development
- II. Agentic Workflow
- III. Technical Constraints
- IV. Code Quality
- V. Project Structure
- VI. Feature Scope (Phase-I)
- VII. Review & Approval

Added Sections:
- Core Principles (7 principles)
- Governance

Templates Status:
- ✅ plan-template.md - Compatible (Constitution Check section present)
- ✅ spec-template.md - Compatible (Requirements/Success Criteria align)
- ✅ tasks-template.md - Compatible (Phase-based structure aligns)

Follow-up TODOs: None
-->

# Phase-I In-Memory Python Todo Console App Constitution

## Core Principles

### I. Spec-Driven Development

The project MUST follow spec-driven development methodology:

- Code MUST NOT be written without an approved specification
- Each change requires a new spec version
- Specifications define WHAT is built; plans define HOW
- No implementation work begins without documented requirements

**Rationale**: Ensures all development is traceable to requirements, prevents scope creep, and maintains alignment between stakeholders.

### II. Agentic Workflow

Workflow order is mandatory and non-negotiable:

```
Specification → Plan → Tasks → Implementation
```

- No step can be skipped under any circumstance
- Claude Code is the only implementation agent
- Each phase MUST be completed before the next begins
- Phase outputs become inputs for subsequent phases

**Rationale**: Enforces disciplined development flow, ensures comprehensive planning, and maintains single-agent accountability.

### III. Technical Constraints

The following technical boundaries are immutable:

- **Language**: Python 3.13+ (no earlier versions)
- **Storage**: In-memory only (no persistence between sessions)
- **Interface**: Command-line only (stdin/stdout/stderr)
- **Prohibited**: Databases, ORMs, external services, UI frameworks, networking

**Rationale**: Keeps Phase-I focused on core logic without infrastructure complexity; enables rapid iteration and testing.

### IV. Code Quality

All code MUST adhere to clean code principles:

- Use meaningful, descriptive names for all identifiers
- Functions MUST be small and focused
- Each module/class/function MUST have single responsibility
- Clear separation of concerns between layers
- No magic numbers or hardcoded strings
- Self-documenting code preferred over excessive comments

**Rationale**: Ensures maintainability, readability, and ease of modification for future phases.

### V. Project Structure

The repository MUST maintain this structure:

```
/src           # All Python source code
/specs         # Versioned specification files
/tests         # Test files (when applicable)
README.md      # Project documentation (mandatory)
CLAUDE.md      # Agent instructions (mandatory)
```

- Source code MUST reside exclusively in `/src`
- Specifications MUST reside exclusively in `/specs`
- No source files in repository root

**Rationale**: Enforces consistent organization, enables tooling, and maintains clear boundaries between documentation and implementation.

### VI. Feature Scope (Phase-I)

Phase-I is strictly limited to these features:

**Included**:
- Add Todo (create new task)
- View Todos (list all tasks)
- Update Todo (modify existing task)
- Delete Todo (remove task)
- Mark Complete / Incomplete (toggle status)

**Excluded**:
- Authentication / Authorization
- Data persistence (files, databases)
- Networking / API endpoints
- Multi-user support
- Categories / Tags / Priorities (unless specified)

**Rationale**: Defines clear MVP boundaries; prevents feature creep; ensures deliverable scope.

### VII. Review & Approval

Quality gates MUST be enforced:

- Each spec MUST be reviewed before implementation begins
- Any violation of this constitution invalidates the implementation
- Implementations without approved specs MUST be rejected
- Constitution violations MUST be corrected before proceeding

**Rationale**: Maintains governance integrity; ensures compliance before work begins.

## Governance

### Amendment Procedure

1. Proposed amendments MUST be documented with rationale
2. Amendments require explicit approval before adoption
3. Version number MUST be incremented per semantic versioning:
   - **MAJOR**: Backward-incompatible principle changes
   - **MINOR**: New principles or material expansions
   - **PATCH**: Clarifications, typo fixes, non-semantic changes
4. Migration plan required for breaking changes

### Compliance Review

- All specifications MUST reference this constitution
- Implementation reviews MUST verify constitution compliance
- Non-compliant work MUST be flagged and corrected
- Use CLAUDE.md for runtime development guidance

### Supersession

This constitution supersedes all other practices, conventions, or informal agreements. In case of conflict, constitution rules prevail.

**Version**: 1.0.0 | **Ratified**: 2026-01-01 | **Last Amended**: 2026-01-01
