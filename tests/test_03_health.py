"""Health records tests."""
import pytest


class TestHealthAdd:
    def test_add(self, db, seed_animal):
        rid = db(
            "INSERT INTO health_records (animal_id, disease, diagnosis, "
            "treatment, vet_name, visit_date) VALUES (%s,%s,%s,%s,%s,%s)",
            (seed_animal, "Mastitis", "Bacterial infection",
             "Antibiotics 5d", "Dr. Rahman", "2025-12-01")
        )
        assert rid > 0
        row = db("SELECT * FROM health_records WHERE id=%s",
                 (rid,), fetch=True)[0]
        assert row["disease"] == "Mastitis"
        assert row["vet_name"] == "Dr. Rahman"

    def test_count_per_animal(self, db, seed_animal):
        for disease in ("Mastitis", "Foot Rot", "Fever"):
            db("INSERT INTO health_records (animal_id, disease) VALUES (%s,%s)",
               (seed_animal, disease))

        count = db(
            "SELECT COUNT(*) AS c FROM health_records WHERE animal_id=%s",
            (seed_animal,), fetch=True
        )[0]["c"]
        assert count == 3

    def test_delete_by_animal(self, db, seed_animal):
        db("INSERT INTO health_records (animal_id, disease) VALUES (%s,%s)",
           (seed_animal, "Test"))
        db("DELETE FROM animals WHERE id=%s", (seed_animal,))
        count = db("SELECT COUNT(*) AS c FROM health_records",
                   fetch=True)[0]["c"]
        assert count == 0