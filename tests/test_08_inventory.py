"""Inventory tests."""


class TestInventory:
    def test_add(self, db):
        iid = db(
            "INSERT INTO inventory (item_name, category, quantity, unit, "
            "unit_price) VALUES (%s,%s,%s,%s,%s)",
            ("Grass", "Feed", 100, "kg", 5.0)
        )
        assert iid > 0

    def test_low_stock(self, db):
        db("INSERT INTO inventory (item_name, category, quantity, unit, unit_price) "
           "VALUES ('Vaccine','Medicine',3,'vial',120)")
        db("INSERT INTO inventory (item_name, category, quantity, unit, unit_price) "
           "VALUES ('Grass','Feed',100,'kg',5)")

        low = db("SELECT item_name FROM inventory WHERE quantity <= 5",
                 fetch=True)
        assert len(low) == 1
        assert low[0]["item_name"] == "Vaccine"

    def test_total_value(self, db):
        db("INSERT INTO inventory (item_name, category, quantity, unit, unit_price) "
           "VALUES ('A','Feed',10,'kg',5)")
        db("INSERT INTO inventory (item_name, category, quantity, unit, unit_price) "
           "VALUES ('B','Feed',5,'kg',8)")
        total = db("SELECT SUM(quantity*unit_price) AS t FROM inventory",
                   fetch=True)[0]["t"]
        assert float(total) == 90.0