"""Production tests."""


class TestProduction:
    def test_add_milk(self, db, seed_animal):
        pid = db(
            "INSERT INTO production (animal_id, product_type, quantity, "
            "unit, record_date) VALUES (%s,%s,%s,%s,%s)",
            (seed_animal, "Milk", 18.5, "L", "2025-12-01")
        )
        assert pid > 0

    def test_sum_by_type(self, db, seed_animal):
        for q in (10, 15, 20):
            db("INSERT INTO production (animal_id, product_type, quantity, unit) "
               "VALUES (%s,%s,%s,%s)", (seed_animal, "Milk", q, "L"))

        total = db(
            "SELECT SUM(quantity) AS s FROM production "
            "WHERE product_type='Milk'", fetch=True
        )[0]["s"]
        assert float(total) == 45.0

    def test_egg_and_weight(self, db, seed_animal):
        db("INSERT INTO production (animal_id, product_type, quantity, unit) "
           "VALUES (%s,'Egg',%s,'pc')", (seed_animal, 100))
        db("INSERT INTO production (animal_id, product_type, quantity, unit) "
           "VALUES (%s,'Weight',%s,'kg')", (seed_animal, 55.5))

        count = db("SELECT COUNT(DISTINCT product_type) AS c FROM production",
                   fetch=True)[0]["c"]
        assert count == 2