"""Task scheduling utilities.

This module contains functions to order tasks according to priority and due
dates.  The ``schedule_tasks`` function returns a new list of tasks sorted
such that high‑priority tasks with the earliest due dates appear first.  Tasks
without due dates are placed after tasks that have explicit deadlines.  If
two tasks have the same priority and due date, their original order is
preserved.
"""

from __future__ import annotations

from datetime import datetime
from typing import Iterable, List

from .task import Task


def schedule_tasks(tasks: Iterable[Task]) -> List[Task]:
    """Return a list of tasks sorted by priority and due date.

    Tasks are ordered primarily by the ``priority`` attribute (descending) and
    secondarily by the ``due_date`` (ascending).  Tasks without a due date
    are considered to have the latest possible due date.  If two tasks have
    identical priority and due date the order from the input iterable is
    retained.  Tasks with ``None`` priority are treated as lowest priority.

    Args:
        tasks: An iterable of ``Task`` instances.

    Returns:
        A list of ``Task`` instances sorted as described.
    """
    def sort_key(task: Task):
        # Use negative priority for descending sort; ``None`` becomes 0
        priority = task.priority if task.priority is not None else 0
        # Use far‑future date for tasks without a due date
        due = task.due_date if task.due_date is not None else datetime.max
        return (-priority, due)

    # ``sorted`` is stable in Python, so equal keys keep original order
    return sorted(list(tasks), key=sort_key)