"""Tests for database.py helper functions."""
import pytest
from datetime import date, datetime


class TestValidateDate:
    def test_valid(self):
        from database import validate_date
        assert validate_date("2025-12-06") == "2025-12-06"
        assert validate_date("2024-02-29") == "2024-02-29"

    def test_invalid(self):
        from database import validate_date
        assert validate_date("06-12-2025") is None
        assert validate_date("2025-13-01") is None
        assert validate_date("abcd-ef-gh") is None

    def test_empty(self):
        from database import validate_date
        assert validate_date("") is None
        assert validate_date(None) is None

    def test_date_object(self):
        from database import validate_date
        assert validate_date(date(2025, 12, 6)) == "2025-12-06"

    def test_datetime_object(self):
        from database import validate_date
        assert validate_date(datetime(2025, 12, 6, 15, 30)) == "2025-12-06"


class TestValidateDatetime:
    def test_valid(self):
        from database import validate_datetime
        assert validate_datetime("2025-12-06 15:30:00") == "2025-12-06 15:30:00"

    def test_invalid(self):
        from database import validate_datetime
        assert validate_datetime("2025-12-06") is None


class TestToFloat:
    def test_ok(self):
        from database import to_float
        assert to_float("12.5") == 12.5
        assert to_float(12) == 12.0

    def test_empty(self):
        from database import to_float
        assert to_float("") is None
        assert to_float(None) is None

    def test_invalid(self):
        from database import to_float
        with pytest.raises(ValueError):
            to_float("abc")


class TestToInt:
    def test_ok(self):
        from database import to_int
        assert to_int("42") == 42

    def test_invalid(self):
        from database import to_int
        with pytest.raises(ValueError):
            to_int("4.2")