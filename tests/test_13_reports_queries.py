"""Reports query tests."""


class TestReportsQueries:
    def test_income_grouped_by_month(self, db):
        db("INSERT INTO finance (type, amount, entry_date) "
           "VALUES ('Income',1000,'2025-11-15')")
        db("INSERT INTO finance (type, amount, entry_date) "
           "VALUES ('Income',2000,'2025-11-20')")
        db("INSERT INTO finance (type, amount, entry_date) "
           "VALUES ('Income',3000,'2025-12-01')")

        rows = db(
            "SELECT DATE_FORMAT(entry_date,'%Y-%m') AS m, SUM(amount) AS t "
            "FROM finance WHERE type='Income' GROUP BY m ORDER BY m",
            fetch=True
        )
        assert len(rows) == 2
        assert rows[0]["m"] == "2025-11"
        assert float(rows[0]["t"]) == 3000.0
        assert rows[1]["m"] == "2025-12"
        assert float(rows[1]["t"]) == 3000.0

    def test_production_summary(self, db, seed_animal):
        db("INSERT INTO production (animal_id, product_type, quantity, unit) "
           "VALUES (%s,'Milk',10,'L')", (seed_animal,))
        db("INSERT INTO production (animal_id, product_type, quantity, unit) "
           "VALUES (%s,'Milk',20,'L')", (seed_animal,))

        rows = db(
            "SELECT product_type, SUM(quantity) AS s FROM production "
            "GROUP BY product_type", fetch=True
        )
        assert len(rows) == 1
        assert float(rows[0]["s"]) == 30.0

    def test_active_animals_count(self, db, seed_animal):
        count = db("SELECT COUNT(*) AS c FROM animals WHERE status='Active'",
                   fetch=True)[0]["c"]
        assert count == 1