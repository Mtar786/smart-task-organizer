"""Natural‑language analysis functions for tasks.

This module provides simple heuristics to analyse task descriptions.  The
``analyze_task`` function updates a ``Task`` instance in place by assigning
priority, estimating effort, and extracting a due date.  The heuristics here
are deliberately lightweight; for more robust NLP consider integrating a
library such as spaCy and using trained models.
"""

from __future__ import annotations

import re
from datetime import datetime
from typing import Optional

from dateutil.parser import parse as date_parse

from .task import Task


def _extract_due_date(description: str) -> Optional[datetime]:
    """Attempt to find a date in the description.

    This helper uses ``dateutil.parser.parse`` with fuzzy matching enabled to
    identify date‑like fragments in the text.  If a future date is found,
    it is returned; otherwise ``None`` is returned.

    Args:
        description: The task description.

    Returns:
        A ``datetime`` instance if a plausible future date is detected, else
        ``None``.
    """
    try:
        # dateutil will pick out date‑like tokens even in noisy text when
        # ``fuzzy=True``.  It may interpret generic words as dates (e.g. "next"),
        # so we filter out cases where the parsed date is in the past.
        dt = date_parse(description, fuzzy=True, default=datetime.now())
        now = datetime.now(dt.tzinfo)
        if dt > now:
            return dt
    except (ValueError, OverflowError):
        pass
    return None


def analyze_task(task: Task) -> Task:
    """Populate the metadata fields of a ``Task`` based on its description.

    The analysis assigns a priority according to the presence of keywords
    (``urgent`` -> 3, ``important`` -> 2, everything else -> 1), estimates the
    number of hours required based on the length of the description, and
    extracts an optional due date.  The task is modified in place and also
    returned for convenience.

    Args:
        task: The task to analyse.

    Returns:
        The same ``Task`` instance with updated fields.
    """
    text = task.description.lower()
    # Assign priority based on keywords
    if "urgent" in text:
        task.priority = 3
    elif "important" in text:
        task.priority = 2
    else:
        task.priority = 1

    # Estimate hours: simple heuristic based on word count (approx. 20 words per hour)
    word_count = len(task.description.split())
    task.estimated_hours = max(1.0, word_count / 20.0)

    # Extract due date using dateutil's parser
    task.due_date = _extract_due_date(task.description)
    return task