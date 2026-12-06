"""Feeding tests."""


class TestFeeding:
    def test_add(self, db, seed_animal):
        fid = db(
            "INSERT INTO feeding (animal_id, feed_name, quantity, unit, feed_date) "
            "VALUES (%s,%s,%s,%s,%s)",
            (seed_animal, "Grass", 25.0, "kg", "2025-12-01")
        )
        assert fid > 0

    def test_total_consumption(self, db, seed_animal):
        for q in (10, 15, 20):
            db("INSERT INTO feeding (animal_id, feed_name, quantity) "
               "VALUES (%s,%s,%s)", (seed_animal, "Grass", q))

        total = db("SELECT SUM(quantity) AS s FROM feeding WHERE animal_id=%s",
                   (seed_animal,), fetch=True)[0]["s"]
        assert float(total) == 45.0

    def test_this_month(self, db, seed_animal):
        from datetime import date
        today = date.today().strftime("%Y-%m-%d")
        db("INSERT INTO feeding (animal_id, feed_name, quantity, feed_date) "
           "VALUES (%s,%s,%s,%s)", (seed_animal, "Grass", 10, today))

        count = db(
            "SELECT COUNT(*) AS c FROM feeding "
            "WHERE MONTH(feed_date)=MONTH(CURDATE())", fetch=True
        )[0]["c"]
        assert count == 1