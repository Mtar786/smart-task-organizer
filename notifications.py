"""Notification utilities.

Currently this module implements a simple console notification.  In a real
application you might extend these functions to send emails, Slack messages
or push notifications by integrating with the appropriate APIs.
"""

from __future__ import annotations

from datetime import datetime, timedelta
from typing import Iterable

from .task import Task


def send_notification(task: Task, channel: str = "console") -> None:
    """Send a reminder that a task is due.

    Currently only the ``console`` channel is supported, which prints to
    ``stdout``.  Additional channels can be added by branching on the
    ``channel`` argument and integrating with external services.

    Args:
        task: The task for which to send the notification.
        channel: The notification channel (default is ``"console"``).
    """
    if channel == "console":
        due_str = task.due_date.isoformat() if task.due_date else "unspecified"
        print(f"REMINDER: Task '{task.description}' is due on {due_str}.")
    else:
        # Placeholder for other channels
        raise NotImplementedError(f"Unsupported notification channel: {channel}")


def send_due_soon_notifications(tasks: Iterable[Task], *, days_ahead: int = 1) -> None:
    """Notify about tasks whose due date is within ``days_ahead`` days.

    Iterates over the tasks and sends a console notification for each task
    whose due date is within the next ``days_ahead`` days from now.  Tasks
    without a due date are ignored.

    Args:
        tasks: A collection of tasks to check.
        days_ahead: The number of days ahead of the current time to look for
            upcoming tasks.
    """
    now = datetime.now()
    horizon = now + timedelta(days=days_ahead)
    for task in tasks:
        if task.due_date and now <= task.due_date <= horizon:
            send_notification(task, channel="console")