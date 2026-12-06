"""End-to-end integration tests."""


class TestFullLifecycle:
    def test_animal_lifecycle(self, db, cow_type_id):
        # 1. Add animal
        aid = db(
            "INSERT INTO animals (tag_no, animal_type_id, breed, gender, weight) "
            "VALUES (%s,%s,%s,%s,%s)",
            ("LIFE-001", cow_type_id, "Holstein", "Female", 420.0)
        )

        # 2. Add vaccination
        db("INSERT INTO vaccinations (animal_id, vaccine_name, due_date) "
           "VALUES (%s,%s,%s)", (aid, "FMD", "2025-12-20"))

        # 3. Add feeding
        db("INSERT INTO feeding (animal_id, feed_name, quantity, unit, feed_date) "
           "VALUES (%s,%s,%s,%s,%s)", (aid, "Grass", 25.0, "kg", "2025-12-01"))

        # 4. Add production
        db("INSERT INTO production (animal_id, product_type, quantity, unit, record_date) "
           "VALUES (%s,%s,%s,%s,%s)", (aid, "Milk", 18.5, "L", "2025-12-01"))

        # 5. Add health record
        db("INSERT INTO health_records (animal_id, disease, treatment) "
           "VALUES (%s,%s,%s)", (aid, "Mastitis", "Antibiotics"))

        # 6. Sell product
        db("INSERT INTO sales (item_name, quantity, unit_price, total, sale_date) "
           "VALUES ('Milk',18,70,1260,'2025-12-01')")
        db("INSERT INTO finance (type, category, amount, description, entry_date) "
           "VALUES ('Income','Sale',1260,'Milk','2025-12-01')")

        # Verify all
        assert db("SELECT COUNT(*) AS c FROM animals WHERE id=%s",
                  (aid,), fetch=True)[0]["c"] == 1
        assert db("SELECT COUNT(*) AS c FROM vaccinations WHERE animal_id=%s",
                  (aid,), fetch=True)[0]["c"] == 1
        assert db("SELECT COUNT(*) AS c FROM feeding WHERE animal_id=%s",
                  (aid,), fetch=True)[0]["c"] == 1
        assert db("SELECT COUNT(*) AS c FROM health_records WHERE animal_id=%s",
                  (aid,), fetch=True)[0]["c"] == 1

        income = float(db("SELECT SUM(amount) AS t FROM finance "
                          "WHERE type='Income'", fetch=True)[0]["t"])
        assert income == 1260.0

        # 7. Delete → cascade
        db("DELETE FROM animals WHERE id=%s", (aid,))
        assert db("SELECT COUNT(*) AS c FROM vaccinations",
                  fetch=True)[0]["c"] == 0
        assert db("SELECT COUNT(*) AS c FROM production",
                  fetch=True)[0]["c"] == 0


class TestTransactionRollback:
    def test_rollback_on_error(self, db_mod):
        """Transaction fails → all rolled back."""
        from database import execute_transaction
        # First inserts fine, second fails (duplicate PK)
        db_mod.execute("INSERT INTO animal_types (id, name) VALUES (100,'Test')")
        with pytest.raises(RuntimeError):
            execute_transaction([
                ("INSERT INTO animal_types (id, name) VALUES (101,'A')", ()),
                ("INSERT INTO animal_types (id, name) VALUES (100,'Dup')", ()),
            ])
        # Rollback removes 101
        rows = db_mod.execute("SELECT name FROM animal_types WHERE id=101",
                              fetch=True)
        assert len(rows) == 0


import pytest