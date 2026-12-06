"""Pure logic for Vaccination module."""
from database import validate_date


def validate_vaccination_input(animal_id, vaccine_name,
                               vaccine_date, due_date, notes):
    animal_id = (str(animal_id) if animal_id else "").strip()
    if not animal_id:
        raise ValueError("Animal ID is required.")
    try:
        animal_id = int(animal_id)
    except ValueError:
        raise ValueError("Animal ID must be a number.")

    if vaccine_date and str(vaccine_date).strip():
        if not validate_date(str(vaccine_date).strip()):
            raise ValueError("Vaccine date must be YYYY-MM-DD.")
        vaccine_date = str(vaccine_date).strip()
    else:
        vaccine_date = None

    if due_date and str(due_date).strip():
        if not validate_date(str(due_date).strip()):
            raise ValueError("Due date must be YYYY-MM-DD.")
        due_date = str(due_date).strip()
    else:
        due_date = None

    return {
        "animal_id": animal_id,
        "vaccine_name": (vaccine_name or "").strip() or None,
        "vaccine_date": vaccine_date,
        "due_date": due_date,
        "notes": (notes or "").strip() or None,
    }


def classify_due(due_date, today):
    if not due_date:
        return "normal"
    delta = (due_date - today).days
    if delta < 0:
        return "overdue"
    if delta <= 30:
        return "due_soon"
    return "upcoming"