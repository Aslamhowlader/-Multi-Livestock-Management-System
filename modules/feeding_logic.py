"""Pure logic for Feeding module."""
from database import validate_date


def validate_feeding_input(animal_id, feed_name, quantity, unit, feed_date):
    animal_id = (str(animal_id) if animal_id else "").strip()
    if not animal_id:
        raise ValueError("Animal ID is required.")
    try:
        animal_id = int(animal_id)
    except ValueError:
        raise ValueError("Animal ID must be a number.")

    try:
        qty = float(quantity)
    except (TypeError, ValueError):
        raise ValueError("Quantity must be numeric.")
    if qty < 0:
        raise ValueError("Quantity must be non-negative.")

    if feed_date:
        feed_date = str(feed_date).strip()
        if feed_date and not validate_date(feed_date):
            raise ValueError("Feed date must be YYYY-MM-DD.")
    else:
        feed_date = None

    return {
        "animal_id": animal_id,
        "feed_name": (feed_name or "").strip() or None,
        "quantity": qty,
        "unit": (unit or "kg").strip() or "kg",
        "feed_date": feed_date,
    }