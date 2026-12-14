"""The "Swept" marker: a note that records a weekly mail sweep with nothing to capture."""
from __future__ import annotations

from datetime import date

from .models import IntakeNote

MARKER_TITLE = "swept"


def is_marker_title(title: str) -> bool:
    return title.strip().casefold() == MARKER_TITLE


def is_marker(note: IntakeNote) -> bool:
    return is_marker_title(note.title)


def captured_date(note: IntakeNote) -> date:
    modified = note.modified
    if modified.tzinfo is not None:
        modified = modified.astimezone().replace(tzinfo=None)
    return modified.date()
