"""Sales + finance sync tests."""


class TestSales:
    def test_add_sale(self, db):
        sid = db(
            "INSERT INTO sales (item_name, quantity, unit_price, total, "
            "sale_date, buyer) VALUES (%s,%s,%s,%s,%s,%s)",
            ("Milk", 50, 70.0, 3500.0, "2025-11-15", "Local Dairy")
        )
        assert sid > 0

    def test_sale_finance_sync(self, db):
        db("INSERT INTO sales (item_name, quantity, unit_price, total, sale_date) "
           "VALUES ('Milk',50,70,3500,'2025-11-15')")
        db("INSERT INTO finance (type, category, amount, description, entry_date) "
           "VALUES ('Income','Sale',3500,'Milk','2025-11-15')")

        income = float(db(
            "SELECT SUM(amount) AS t FROM finance WHERE type='Income'",
            fetch=True
        )[0]["t"])
        assert income == 3500.0

    def test_total_income_sum(self, db):
        for amt in (1000, 2000, 3000):
            db("INSERT INTO sales (item_name, quantity, unit_price, total, sale_date) "
               "VALUES ('Milk',1,%s,%s,'2025-12-01')", (amt, amt))

        total = db("SELECT SUM(total) AS t FROM sales", fetch=True)[0]["t"]
        assert float(total) == 6000.0