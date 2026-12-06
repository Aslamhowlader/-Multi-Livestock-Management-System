"""Finance tests."""


class TestFinance:
    def test_income_expense_profit(self, db):
        db("INSERT INTO finance (type, category, amount, entry_date) "
           "VALUES ('Income','Sale',5000,'2025-12-01')")
        db("INSERT INTO finance (type, category, amount, entry_date) "
           "VALUES ('Expense','Purchase',2000,'2025-12-02')")

        inc = float(db("SELECT IFNULL(SUM(amount),0) AS t FROM finance "
                       "WHERE type='Income'", fetch=True)[0]["t"])
        exp = float(db("SELECT IFNULL(SUM(amount),0) AS t FROM finance "
                       "WHERE type='Expense'", fetch=True)[0]["t"])
        assert inc == 5000.0
        assert exp == 2000.0
        assert inc - exp == 3000.0

    def test_filter_type(self, db):
        db("INSERT INTO finance (type, amount, entry_date) VALUES ('Income',100,'2025-12-01')")
        db("INSERT INTO finance (type, amount, entry_date) VALUES ('Expense',200,'2025-12-02')")
        db("INSERT INTO finance (type, amount, entry_date) VALUES ('Income',300,'2025-12-03')")

        incomes = db("SELECT * FROM finance WHERE type='Income'", fetch=True)
        assert len(incomes) == 2

    def test_empty_returns_zero(self, db):
        inc = float(db("SELECT IFNULL(SUM(amount),0) AS t FROM finance "
                       "WHERE type='Income'", fetch=True)[0]["t"])
        assert inc == 0.0