"""Simple command‑line interface for displaying tasks.

The functions in this module provide a straightforward way to present tasks to
the user in a terminal.  For a more interactive interface or integration
with a web framework, you can create additional modules without modifying
the core logic.
"""

from __future__ import annotations

from typing import Iterable

from .task import Task


def display_tasks(tasks: Iterable[Task]) -> None:
    """Print a formatted list of tasks to the console.

    Each task is printed with its rank in the list, priority, description,
    due date and estimated hours.  If a field is missing, a placeholder is
    shown instead.

    Args:
        tasks: The sequence of tasks to display.
    """
    print("\nTask List:\n" + "=" * 40)
    for index, task in enumerate(tasks, start=1):
        priority = task.priority if task.priority is not None else "?"
        due = task.due_date.isoformat() if task.due_date else "(none)"
        est = f"{task.estimated_hours:.1f}" if task.estimated_hours is not None else "?"
        print(f"{index:>2}. [Priority {priority}] {task.description}")
        print(f"    Due: {due}")
        print(f"    Estimated hours: {est}\n")