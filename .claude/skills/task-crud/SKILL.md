---
name: task-crud
description: Create, read, update, and delete todo tasks. Use when implementing task creation, viewing task details, editing tasks, or removing tasks from the todo list.
allowed-tools: Read, Edit, Write, Grep, Glob
---

# Task CRUD Operations

## Overview

This skill provides guidance for implementing Create, Read, Update, and Delete operations for todo tasks.

## Instructions

### Create Task

When implementing task creation:

1. Validate required fields (title is mandatory)
2. Generate unique task ID
3. Set default values:
   - `status`: "pending"
   - `createdAt`: current timestamp
   - `priority`: "medium" (if not specified)
4. Return the created task object

### Read Task(s)

When implementing task retrieval:

1. **Single task**: Fetch by ID, return 404 if not found
2. **All tasks**: Return array, support pagination if large dataset
3. Include all task properties in response

### Update Task

When implementing task updates:

1. Verify task exists before updating
2. Only update provided fields (partial update)
3. Update `updatedAt` timestamp
4. Validate field values (e.g., valid status, priority)
5. Return updated task object

### Delete Task

When implementing task deletion:

1. Verify task exists
2. Consider soft delete vs hard delete based on requirements
3. Return confirmation or deleted task

## Task Data Model

```typescript
interface Task {
  id: string;
  title: string;
  description?: string;
  status: "pending" | "in_progress" | "completed";
  priority: "low" | "medium" | "high";
  dueDate?: Date;
  createdAt: Date;
  updatedAt: Date;
  tags?: string[];
}
```

## Best Practices

- Always validate input data
- Use consistent error handling
- Return appropriate HTTP status codes (201 for create, 200 for update, 204 for delete)
- Implement idempotency where appropriate
- Log CRUD operations for debugging
