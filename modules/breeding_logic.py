"""Pure logic for Breeding module."""
from database import validate_date

VALID_STATUS = {"Mated", "Pregnant", "Not Pregnant", "Delivered"}


def validate_breeding_input(female_id, male_id, mating_date,
                            pregnancy_status, expected_delivery,
                            delivery_date, notes):
    if not female_id or not str(female_id).strip():
        raise ValueError("Female ID is required.")
    try:
        female_id = int(female_id)
    except ValueError:
        raise ValueError("Female ID must be a number.")

    if male_id and str(male_id).strip():
        try:
            male_id = int(male_id)
        except ValueError:
            raise ValueError("Male ID must be a number.")
    else:
        male_id = None

    for d, label in [(mating_date, "Mating"),
                     (expected_delivery, "Expected delivery"),
                     (delivery_date, "Delivery")]:
        if d and str(d).strip():
            if not validate_date(str(d).strip()):
                raise ValueError(f"{label} date must be YYYY-MM-DD.")

    status = (pregnancy_status or "Mated").strip()
    if status not in VALID_STATUS:
        raise ValueError(f"Status must be one of {VALID_STATUS}.")

    return {
        "female_id": female_id,
        "male_id": male_id,
        "mating_date": str(mating_date).strip() if mating_date else None,
        "pregnancy_status": status,
        "expected_delivery": str(expected_delivery).strip()
                             if expected_delivery else None,
        "delivery_date": str(delivery_date).strip() if delivery_date else None,
        "notes": (notes or "").strip() or None,
    }