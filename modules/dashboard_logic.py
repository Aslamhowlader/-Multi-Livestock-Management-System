"""Pure helpers for Dashboard module."""
from datetime import datetime, date


def normalize_to_date(value):
    if value is None:
        return None
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, date):
        return value
    try:
        return datetime.strptime(str(value)[:10], "%Y-%m-%d").date()
    except Exception:
        return None


def sort_events(events):
    cleaned = [(d, t) for d, t in events if d is not None]
    cleaned.sort(key=lambda x: x[0], reverse=True)
    return cleaned