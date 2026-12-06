"""Breeding tests."""


class TestBreeding:
    def test_add(self, db, seed_animal, seed_male):
        bid = db(
            "INSERT INTO breeding (female_id, male_id, mating_date, "
            "pregnancy_status, expected_delivery) VALUES (%s,%s,%s,%s,%s)",
            (seed_animal, seed_male, "2025-08-20", "Pregnant", "2026-05-20")
        )
        assert bid > 0

    def test_status_counts(self, db, seed_animal, seed_male):
        for status in ("Mated", "Pregnant", "Delivered"):
            db("INSERT INTO breeding (female_id, male_id, pregnancy_status) "
               "VALUES (%s,%s,%s)", (seed_animal, seed_male, status))

        pregnant = db(
            "SELECT COUNT(*) AS c FROM breeding WHERE pregnancy_status='Pregnant'",
            fetch=True
        )[0]["c"]
        assert pregnant == 1

    def test_male_fk_set_null_on_delete(self, db, seed_animal, seed_male):
        db("INSERT INTO breeding (female_id, male_id) VALUES (%s,%s)",
           (seed_animal, seed_male))
        db("DELETE FROM animals WHERE id=%s", (seed_male,))

        row = db("SELECT male_id FROM breeding WHERE female_id=%s",
                 (seed_animal,), fetch=True)[0]
        assert row["male_id"] is None