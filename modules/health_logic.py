"""Pure logic for Health module."""
from database import validate_date


def validate_health_input(animal_id, disease, diagnosis, treatment,
                          vet_name, visit_date):
    animal_id = (str(animal_id) if animal_id else "").strip()
    if not animal_id:
        raise ValueError("Animal ID is required.")
    try:
        animal_id = int(animal_id)
    except ValueError:
        raise ValueError("Animal ID must be a number.")

    if visit_date:
        visit_date = str(visit_date).strip()
        if visit_date and not validate_date(visit_date):
            raise ValueError("Visit date must be YYYY-MM-DD.")
    else:
        visit_date = None

    return {
        "animal_id": animal_id,
        "disease": (disease or "").strip() or None,
        "diagnosis": (diagnosis or "").strip() or None,
        "treatment": (treatment or "").strip() or None,
        "vet_name": (vet_name or "").strip() or None,
        "visit_date": visit_date,
    }