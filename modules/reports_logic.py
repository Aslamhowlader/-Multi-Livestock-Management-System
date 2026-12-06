"""Pure helpers for Reports module."""
from datetime import datetime


def period_format(period):
    """Return strftime format string for a given period."""
    return {
        "Daily": "%Y-%m-%d",
        "Monthly": "%Y-%m",
        "Yearly": "%Y",
    }.get(period, "%Y-%m")


def report_filename(period):
    """Generate a timestamped CSV filename for a report."""
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    return f"report_{period.lower()}_{stamp}.csv"