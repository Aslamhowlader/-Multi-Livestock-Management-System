"""Dashboard SQL queries."""
import pytest
from datetime import date, datetime


class TestDashboardStats:
    def test_active_animals(self, db, seed_animal, cow_type_id):
        db("INSERT INTO animals (tag_no, animal_type_id, status) "
           "VALUES ('C-002',%s,'Sold')", (cow_type_id,))

        active = db("SELECT COUNT(*) AS c FROM animals WHERE status='Active'",
                    fetch=True)[0]["c"]
        assert active == 1

    def test_income_expense(self, db):
        db("INSERT INTO finance (type, amount, entry_date) VALUES ('Income',5000,'2025-12-01')")
        db("INSERT INTO finance (type, amount, entry_date) VALUES ('Expense',2000,'2025-12-01')")

        income = float(db("SELECT IFNULL(SUM(amount),0) AS t FROM finance "
                          "WHERE type='Income'", fetch=True)[0]["t"])
        assert income == 5000.0


class TestDashboardActivity:
    def test_activity_returns_date_types(self, db, seed_animal):
        """All timestamps must be date/datetime compatible (no mixing crash)."""
        rows = db("SELECT tag_no, created_at FROM animals ORDER BY created_at DESC",
                  fetch=True)
        assert len(rows) == 1
        # created_at is a datetime
        assert isinstance(rows[0]["created_at"], (date, datetime))


class TestDashboardDueVaccinations:
    def test_due_soon(self, db, seed_animal):
        from datetime import date, timedelta
        due = (date.today() + timedelta(days=15)).strftime("%Y-%m-%d")
        db("INSERT INTO vaccinations (animal_id, vaccine_name, due_date) "
           "VALUES (%s,%s,%s)", (seed_animal, "FMD", due))

        rows = db(
            "SELECT * FROM vaccinations WHERE due_date IS NOT NULL "
            "AND due_date <= CURDATE() + INTERVAL 30 DAY", fetch=True
        )
        assert len(rows) == 1