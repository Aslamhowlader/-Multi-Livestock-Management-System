"""Vaccination tests."""
import pytest
from datetime import date, timedelta


class TestVaccination:
    def test_add(self, db, seed_animal):
        vid = db(
            "INSERT INTO vaccinations (animal_id, vaccine_name, "
            "vaccine_date, due_date, notes) VALUES (%s,%s,%s,%s,%s)",
            (seed_animal, "FMD", "2025-06-15", "2025-12-15", "Bi-annual")
        )
        assert vid > 0

    def test_due_soon(self, db, seed_animal):
        today = date.today()
        due = (today + timedelta(days=10)).strftime("%Y-%m-%d")
        db("INSERT INTO vaccinations (animal_id, vaccine_name, due_date) "
           "VALUES (%s,%s,%s)", (seed_animal, "FMD", due))

        rows = db(
            "SELECT * FROM vaccinations WHERE due_date IS NOT NULL "
            "AND due_date <= CURDATE() + INTERVAL 30 DAY", fetch=True
        )
        assert len(rows) == 1

    def test_overdue(self, db, seed_animal):
        past = (date.today() - timedelta(days=5)).strftime("%Y-%m-%d")
        db("INSERT INTO vaccinations (animal_id, vaccine_name, due_date) "
           "VALUES (%s,%s,%s)", (seed_animal, "FMD", past))

        rows = db(
            "SELECT * FROM vaccinations WHERE due_date < CURDATE()", fetch=True
        )
        assert len(rows) == 1