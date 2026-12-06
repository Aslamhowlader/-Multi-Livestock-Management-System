"""Pure logic for Finance module."""
from database import validate_date

VALID_TYPES = {"Income", "Expense"}


def validate_finance_input(tx_type, category, amount,
                           description, entry_date):
    t = (tx_type or "").strip()
    if t not in VALID_TYPES:
        raise ValueError(f"Type must be one of {VALID_TYPES}.")

    try:
        amt = float(amount)
    except (TypeError, ValueError):
        raise ValueError("Amount must be numeric.")
    if amt < 0:
        raise ValueError("Amount must be non-negative.")

    if entry_date:
        entry_date = str(entry_date).strip()
        if entry_date and not validate_date(entry_date):
            raise ValueError("Entry date must be YYYY-MM-DD.")
    else:
        entry_date = None

    return {
        "type": t,
        "category": (category or "").strip() or None,
        "amount": amt,
        "description": (description or "").strip() or None,
        "entry_date": entry_date,
    }


def compute_profit(income, expense):
    return float(income) - float(expense)