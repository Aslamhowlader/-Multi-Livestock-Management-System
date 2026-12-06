"""Pure logic for Production module."""
from database import validate_date

VALID_TYPES = {"Milk", "Egg", "Weight"}


def validate_production_input(animal_id, product_type, quantity,
                              unit, record_date):
    animal_id = (str(animal_id) if animal_id else "").strip()
    if not animal_id:
        raise ValueError("Animal ID is required.")
    try:
        animal_id = int(animal_id)
    except ValueError:
        raise ValueError("Animal ID must be a number.")

    ptype = (product_type or "").strip()
    if ptype not in VALID_TYPES:
        raise ValueError(f"Product type must be one of {VALID_TYPES}.")

    try:
        qty = float(quantity)
    except (TypeError, ValueError):
        raise ValueError("Quantity must be numeric.")
    if qty < 0:
        raise ValueError("Quantity must be non-negative.")

    if record_date:
        record_date = str(record_date).strip()
        if record_date and not validate_date(record_date):
            raise ValueError("Record date must be YYYY-MM-DD.")
    else:
        record_date = None

    default_unit = {"Milk": "L", "Egg": "pc", "Weight": "kg"}[ptype]
    return {
        "animal_id": animal_id,
        "product_type": ptype,
        "quantity": qty,
        "unit": (unit or default_unit).strip() or default_unit,
        "record_date": record_date,
    }