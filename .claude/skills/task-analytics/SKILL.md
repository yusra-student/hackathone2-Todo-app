---
name: task-analytics
description: Generate task reports, statistics, and productivity insights. Use when implementing task dashboards, completion metrics, productivity reports, or task summaries.
allowed-tools: Read, Grep, Glob
---

# Task Analytics and Reporting

## Overview

This skill provides guidance for implementing task analytics, reports, and productivity insights.

## Instructions

### Core Metrics

Calculate and display:

1. **Completion Rate**: completed / total tasks
2. **Overdue Count**: tasks past due date
3. **Average Completion Time**: mean time from creation to completion
4. **Tasks by Status**: distribution across statuses
5. **Tasks by Priority**: distribution across priorities

### Dashboard Components

```typescript
interface TaskStats {
  total: number;
  completed: number;
  inProgress: number;
  pending: number;
  overdue: number;
  completionRate: number;
  avgCompletionTime: number; // in hours
}

interface ProductivityMetrics {
  tasksCompletedToday: number;
  tasksCompletedThisWeek: number;
  tasksCompletedThisMonth: number;
  streak: number; // consecutive days with completions
}
```

### Reports

1. **Daily Summary**
   - Tasks completed today
   - Tasks added today
   - Upcoming deadlines

2. **Weekly Report**
   - Completion trend
   - Most productive day
   - Priority distribution

3. **Progress Report**
   - Goal vs actual
   - Burndown chart data
   - Velocity metrics

### Visualizations

Support data for:

- Pie chart: task status distribution
- Bar chart: tasks by priority
- Line chart: completion trend over time
- Calendar heatmap: activity by day

### Implementation Tips

```typescript
function calculateCompletionRate(tasks: Task[]): number {
  const completed = tasks.filter(t => t.status === "completed").length;
  return tasks.length > 0 ? (completed / tasks.length) * 100 : 0;
}

function getOverdueTasks(tasks: Task[]): Task[] {
  const now = new Date();
  return tasks.filter(t =>
    t.dueDate &&
    new Date(t.dueDate) < now &&
    t.status !== "completed"
  );
}
```

## Best Practices

- Cache computed metrics
- Update stats incrementally when possible
- Provide date range filters for reports
- Export reports as CSV/PDF
- Show trends with percentage changes
