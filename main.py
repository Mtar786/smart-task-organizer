"""Entry point for the Smart Task Organizer application.

When run as a module (e.g. ``python -m smart_task_organizer.main``), this
script orchestrates the following workflow:

1. Fetch tasks from the ingestion layer.
2. Analyse tasks to enrich them with priority, estimated effort and due date.
3. Sort tasks by priority and due date.
4. Display the sorted list to the user via the command‑line interface.
5. Send notifications for tasks that are due soon.

The code is structured to make it easy to swap out individual components
without touching the rest of the pipeline.  For example, you can replace
``fetch_tasks`` with API calls, or implement more sophisticated NLP in
``analyze_task``.
"""

from __future__ import annotations

from datetime import datetime

from .task import fetch_tasks
from .nlp import analyze_task
from .scheduler import schedule_tasks
from .ui import display_tasks
from .notifications import send_due_soon_notifications


def main() -> None:
    """Run the Smart Task Organizer workflow."""
    # 1. Ingest tasks
    raw_tasks = fetch_tasks()

    # 2. Analyse each task
    analysed_tasks = [analyze_task(task) for task in raw_tasks]

    # 3. Schedule tasks
    scheduled_tasks = schedule_tasks(analysed_tasks)

    # 4. Display tasks
    display_tasks(scheduled_tasks)

    # 5. Send notifications for tasks due within the next day
    send_due_soon_notifications(scheduled_tasks, days_ahead=1)


if __name__ == "__main__":
    main()