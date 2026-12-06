"""Pure logic for Sales module."""
from database import validate_date


def validate_sale_input(animal_id, item_name, quantity, unit_price,
                        sale_date, buyer):
    if not item_name or not str(item_name).strip():
        raise ValueError("Item name is required.")

    if animal_id and str(animal_id).strip():
        try:
            animal_id = int(animal_id)
        except ValueError:
            raise ValueError("Animal ID must be a number.")
    else:
        animal_id = None

    try:
        qty = float(quantity)
    except (TypeError, ValueError):
        raise ValueError("Quantity must be numeric.")
    if qty <= 0:
        raise ValueError("Quantity must be positive.")

    try:
        price = float(unit_price)
    except (TypeError, ValueError):
        raise ValueError("Unit price must be numeric.")
    if price < 0:
        raise ValueError("Unit price must be non-negative.")

    if sale_date:
        sale_date = str(sale_date).strip()
        if sale_date and not validate_date(sale_date):
            raise ValueError("Sale date must be YYYY-MM-DD.")
    else:
        sale_date = None

    return {
        "animal_id": animal_id,
        "item_name": str(item_name).strip(),
        "quantity": qty,
        "unit_price": price,
        "total": qty * price,
        "sale_date": sale_date,
        "buyer": (buyer or "").strip() or None,
    }