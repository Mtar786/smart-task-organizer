"""Task models and ingestion functions.

This module defines the ``Task`` dataclass used throughout the application and
provides a simple placeholder function to fetch tasks.  In a real system,
``fetch_tasks`` should be replaced with calls to APIs from Trello, Asana,
Google Tasks, Slack or whichever task management services you use.  Each
``Task`` instance holds a description along with optional metadata fields for
due date, priority and estimated effort.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import List, Optional


@dataclass
class Task:
    """Represents a single task.

    Attributes:
        id:            A unique identifier for the task.  This could be an
                        identifier from an external system or a UUID.
        description:   A natural‑language description of the task.
        due_date:      An optional due date for the task (``datetime`` or
                        ``None``).  Extracted via NLP heuristics.
        priority:      An integer priority (higher values indicate higher
                        priority).  Derived from keywords in the description.
        estimated_hours: Estimated number of hours to complete the task.
    """

    id: str
    description: str
    due_date: Optional[datetime] = None
    priority: Optional[int] = None  # Higher number indicates higher priority
    estimated_hours: Optional[float] = None


def fetch_tasks() -> List[Task]:
    """Return a list of example tasks.

    In lieu of connecting to external services this function returns a static
    list of tasks with varied descriptions.  Modify this function to pull
    tasks from your own data sources.

    Returns:
        List[Task]: A list of ``Task`` instances with just the id and
            description populated.
    """
    return [
        Task(id="1", description="Finish urgent report by tomorrow afternoon."),
        Task(id="2", description="Call client and schedule meeting next week."),
        Task(id="3", description="Plan vacation and book flights for next month."),
        Task(id="4", description="Read important document and summarise by Friday."),
    ]