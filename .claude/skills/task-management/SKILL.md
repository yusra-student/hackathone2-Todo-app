---
name: task-management
description: Filter, sort, search, and prioritize todo tasks. Use when implementing task filtering by status/priority/date, sorting tasks, searching tasks, or bulk task operations.
allowed-tools: Read, Edit, Write, Grep, Glob
---

# Task Management Operations

## Overview

This skill provides guidance for implementing task filtering, sorting, searching, and prioritization features.

## Instructions

### Filtering Tasks

Implement filters for:

1. **By Status**: pending, in_progress, completed
2. **By Priority**: low, medium, high
3. **By Date Range**: tasks due within a period
4. **By Tags**: tasks matching specific tags
5. **Combined Filters**: support multiple filter criteria

```typescript
interface TaskFilters {
  status?: TaskStatus[];
  priority?: Priority[];
  dueDateFrom?: Date;
  dueDateTo?: Date;
  tags?: string[];
  search?: string;
}
```

### Sorting Tasks

Support sorting by:

1. `createdAt` - newest/oldest first
2. `dueDate` - upcoming deadlines first
3. `priority` - high to low or vice versa
4. `title` - alphabetical
5. `status` - group by completion state

```typescript
interface SortOptions {
  field: "createdAt" | "dueDate" | "priority" | "title" | "status";
  direction: "asc" | "desc";
}
```

### Searching Tasks

1. Search in title and description
2. Support case-insensitive matching
3. Consider fuzzy search for better UX
4. Highlight matching text in results

### Bulk Operations

1. **Bulk Status Update**: Mark multiple tasks complete
2. **Bulk Delete**: Remove multiple tasks
3. **Bulk Tag**: Add/remove tags from multiple tasks

## Best Practices

- Cache filter results for performance
- Persist user's filter/sort preferences
- Provide clear UI feedback for active filters
- Support keyboard shortcuts for common operations
- Implement undo for bulk operations
