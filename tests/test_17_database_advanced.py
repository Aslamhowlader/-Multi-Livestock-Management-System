"""Advanced tests for database.py — cover remaining lines."""
import pytest
from datetime import datetime


class TestExecuteMany:
    def test_many_inserts_rows(self, db_mod):
        """Verify executemany adds exactly 3 rows."""
        before = db_mod.execute(
            "SELECT COUNT(*) AS c FROM animal_types", fetch=True
        )[0]["c"]
        db_mod.execute(
            "INSERT INTO animal_types (name) VALUES (%s)",
            [("Horse",), ("Camel",), ("Donkey",)],
            many=True,
        )
        after = db_mod.execute(
            "SELECT COUNT(*) AS c FROM animal_types", fetch=True
        )[0]["c"]
        assert after - before == 3


class TestTransactionRollback:
    def test_rollback_on_error(self, db_mod):
        from database import execute_transaction
        db_mod.execute(
            "INSERT INTO animal_types (id, name) VALUES (100, 'X')"
        )
        with pytest.raises(RuntimeError, match="Transaction failed"):
            execute_transaction([
                ("INSERT INTO animal_types (id, name) VALUES (101, 'A')", ()),
                ("INSERT INTO animal_types (id, name) VALUES (100, 'Dup')", ()),
            ])
        rows = db_mod.execute(
            "SELECT name FROM animal_types WHERE id=101", fetch=True
        )
        assert len(rows) == 0


class TestValidateDatetime:
    def test_valid(self):
        from database import validate_datetime
        assert validate_datetime("2025-12-06 15:30:00") == \
            "2025-12-06 15:30:00"

    def test_invalid(self):
        from database import validate_datetime
        assert validate_datetime("2025-12-06") is None
        assert validate_datetime("bad") is None
        assert validate_datetime("") is None
        assert validate_datetime(None) is None

    def test_datetime_object(self):
        from database import validate_datetime
        dt = datetime(2025, 12, 6, 15, 30, 45)
        assert validate_datetime(dt) == "2025-12-06 15:30:45"