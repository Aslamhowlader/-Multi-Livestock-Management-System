"""Pure logic for Inventory module."""

VALID_CATEGORIES = {"Feed", "Medicine", "Equipment"}
LOW_STOCK_THRESHOLD = 5


def validate_inventory_input(item_name, category, quantity,
                             unit, unit_price):
    name = (item_name or "").strip()
    if not name:
        raise ValueError("Item name is required.")

    cat = (category or "").strip()
    if cat not in VALID_CATEGORIES:
        raise ValueError(f"Category must be one of {VALID_CATEGORIES}.")

    try:
        qty = float(quantity) if str(quantity or "").strip() else 0.0
    except (TypeError, ValueError):
        raise ValueError("Quantity must be numeric.")
    if qty < 0:
        raise ValueError("Quantity must be non-negative.")

    try:
        price = float(unit_price) if str(unit_price or "").strip() else 0.0
    except (TypeError, ValueError):
        raise ValueError("Unit price must be numeric.")
    if price < 0:
        raise ValueError("Unit price must be non-negative.")

    return {
        "item_name": name,
        "category": cat,
        "quantity": qty,
        "unit": (unit or "-").strip() or "-",
        "unit_price": price,
    }


def is_low_stock(quantity):
    return float(quantity) <= LOW_STOCK_THRESHOLD