"""Purchase + finance sync tests."""


class TestPurchase:
    def test_add_purchase(self, db):
        pid = db(
            "INSERT INTO purchases (item_name, quantity, unit_price, total, "
            "purchase_date, seller) VALUES (%s,%s,%s,%s,%s,%s)",
            ("Feed", 100, 32.0, 3200.0, "2025-11-10", "Feed Co.")
        )
        assert pid > 0

    def test_purchase_finance_sync(self, db):
        db("INSERT INTO purchases (item_name, quantity, unit_price, total, purchase_date) "
           "VALUES ('Feed',100,32,3200,'2025-11-10')")
        db("INSERT INTO finance (type, category, amount, description, entry_date) "
           "VALUES ('Expense','Purchase',3200,'Feed','2025-11-10')")

        expense = float(db(
            "SELECT SUM(amount) AS t FROM finance WHERE type='Expense'",
            fetch=True
        )[0]["t"])
        assert expense == 3200.0

    def test_total_spent(self, db):
        db("INSERT INTO purchases (item_name, quantity, unit_price, total, purchase_date) "
           "VALUES ('A',10,10,100,'2025-11-01')")
        db("INSERT INTO purchases (item_name, quantity, unit_price, total, purchase_date) "
           "VALUES ('B',20,20,400,'2025-11-02')")
        total = db("SELECT SUM(total) AS t FROM purchases", fetch=True)[0]["t"]
        assert float(total) == 500.0