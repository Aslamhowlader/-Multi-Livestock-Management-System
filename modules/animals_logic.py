"""Pure logic for Animals module — testable without Tk."""
from database import validate_date


def validate_animal_input(tag, breed, gender, birth, weight_raw):
    tag = (tag or "").strip()
    if not tag:
        raise ValueError("Tag No is required.")

    if birth:
        birth = str(birth).strip()
        if birth and not validate_date(birth):
            raise ValueError("Birth date must be YYYY-MM-DD.")
    else:
        birth = None

    if weight_raw is not None and str(weight_raw).strip() != "":
        try:
            weight = float(weight_raw)
        except (TypeError, ValueError):
            raise ValueError("Weight must be a positive number.")
        if weight < 0:
            raise ValueError("Weight must be a positive number.")
    else:
        weight = None

    gender = (gender or "Female").strip()
    if gender not in ("Male", "Female"):
        raise ValueError("Gender must be 'Male' or 'Female'.")

    return {
        "tag": tag,
        "breed": (breed or "").strip() or None,
        "gender": gender,
        "birth": birth,
        "weight": weight,
    }