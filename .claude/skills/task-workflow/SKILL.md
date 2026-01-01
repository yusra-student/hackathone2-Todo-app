---
name: task-workflow
description: Manage task status transitions and workflow states. Use when implementing task state changes, workflow rules, status validation, or task lifecycle management.
allowed-tools: Read, Edit, Write, Grep, Glob
---

# Task Workflow Management

## Overview

This skill provides guidance for implementing task status transitions and workflow management.

## Instructions

### Status Transitions

Define valid state transitions:

```
pending -> in_progress -> completed
pending -> completed (skip in_progress)
in_progress -> pending (revert)
completed -> pending (reopen)
```

### Transition Rules

1. **pending -> in_progress**
   - Task is being actively worked on
   - Set `startedAt` timestamp

2. **in_progress -> completed**
   - Task is finished
   - Set `completedAt` timestamp
   - Calculate duration

3. **completed -> pending**
   - Reopening a task
   - Clear `completedAt`
   - Log reopen reason

### Implementation

```typescript
interface TaskTransition {
  from: TaskStatus;
  to: TaskStatus;
  timestamp: Date;
  reason?: string;
}

function canTransition(current: TaskStatus, target: TaskStatus): boolean {
  const validTransitions: Record<TaskStatus, TaskStatus[]> = {
    pending: ["in_progress", "completed"],
    in_progress: ["pending", "completed"],
    completed: ["pending"],
  };
  return validTransitions[current].includes(target);
}
```

### Workflow Events

Trigger events on status changes:

1. `task.started` - when moved to in_progress
2. `task.completed` - when marked complete
3. `task.reopened` - when completed task is reopened

### Validation

Before transitioning:

1. Verify transition is valid
2. Check user permissions
3. Validate required fields are set
4. Log the transition with timestamp

## Best Practices

- Maintain transition history for audit
- Provide visual feedback for status changes
- Support undo for recent transitions
- Send notifications on key status changes
- Track time spent in each status
