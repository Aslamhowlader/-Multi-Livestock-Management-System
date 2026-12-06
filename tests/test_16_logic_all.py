"""Tests for all *_logic.py modules — 100% coverage."""

import pytest
from datetime import date, datetime


# ---------- Health ----------
class TestHealthLogic:
    def test_ok(self):
        from modules.health_logic import validate_health_input
        d = validate_health_input(1, "Mastitis", "Bacterial",
                                  "Antibiotics", "Dr. R", "2025-12-01")
        assert d["animal_id"] == 1
        assert d["visit_date"] == "2025-12-01"

    def test_missing_animal(self):
        from modules.health_logic import validate_health_input
        with pytest.raises(ValueError, match="Animal ID"):
            validate_health_input("", None, None, None, None, None)

    def test_bad_animal_id(self):
        from modules.health_logic import validate_health_input
        with pytest.raises(ValueError, match="must be a number"):
            validate_health_input("abc", None, None, None, None, None)

    def test_bad_date(self):
        from modules.health_logic import validate_health_input
        with pytest.raises(ValueError, match="Visit date"):
            validate_health_input(1, None, None, None, None, "12/06/2025")

    def test_empty_optional(self):
        from modules.health_logic import validate_health_input
        d = validate_health_input(5, "", "", "", "", "")
        assert d["disease"] is None
        assert d["visit_date"] is None


# ---------- Vaccination ----------
class TestVaccinationLogic:
    def test_ok(self):
        from modules.vaccination_logic import validate_vaccination_input
        d = validate_vaccination_input(1, "FMD", "2025-06-15",
                                        "2025-12-15", "Bi-annual")
        assert d["animal_id"] == 1
        assert d["vaccine_date"] == "2025-06-15"

    def test_bad_animal_id(self):
        from modules.vaccination_logic import validate_vaccination_input
        with pytest.raises(ValueError, match="must be a number"):
            validate_vaccination_input("abc", "FMD", None, None, None)

    def test_bad_due_date(self):
        from modules.vaccination_logic import validate_vaccination_input
        with pytest.raises(ValueError, match="Due date"):
            validate_vaccination_input(1, "FMD", None, "bad-date", None)

    def test_bad_vaccine_date(self):
        from modules.vaccination_logic import validate_vaccination_input
        with pytest.raises(ValueError, match="Vaccine date"):
            validate_vaccination_input(1, "FMD", "bad", None, None)

    def test_empty_dates(self):
        from modules.vaccination_logic import validate_vaccination_input
        d = validate_vaccination_input(1, "FMD", "", "", "")
        assert d["vaccine_date"] is None
        assert d["due_date"] is None

    def test_classify_overdue(self):
        from modules.vaccination_logic import classify_due
        assert classify_due(date(2025, 1, 1), date(2025, 12, 1)) == "overdue"

    def test_classify_due_soon(self):
        from modules.vaccination_logic import classify_due
        assert classify_due(date(2025, 12, 15), date(2025, 12, 1)) == "due_soon"

    def test_classify_upcoming(self):
        from modules.vaccination_logic import classify_due
        assert classify_due(date(2026, 6, 1), date(2025, 12, 1)) == "upcoming"

    def test_classify_none(self):
        from modules.vaccination_logic import classify_due
        assert classify_due(None, date.today()) == "normal"


# ---------- Feeding ----------
class TestFeedingLogic:
    def test_ok(self):
        from modules.feeding_logic import validate_feeding_input
        d = validate_feeding_input(1, "Grass", "25", "kg", "2025-12-01")
        assert d["quantity"] == 25.0

    def test_bad_animal_id(self):
        from modules.feeding_logic import validate_feeding_input
        with pytest.raises(ValueError, match="must be a number"):
            validate_feeding_input("abc", "Grass", 1, "kg", None)

    def test_default_unit(self):
        from modules.feeding_logic import validate_feeding_input
        d = validate_feeding_input(1, "Grass", 10, "", None)
        assert d["unit"] == "kg"

    def test_bad_date(self):
        from modules.feeding_logic import validate_feeding_input
        with pytest.raises(ValueError, match="Feed date"):
            validate_feeding_input(1, "Grass", 1, "kg", "bad-date")

    def test_bad_qty(self):
        from modules.feeding_logic import validate_feeding_input
        with pytest.raises(ValueError, match="Quantity"):
            validate_feeding_input(1, "Grass", "abc", "kg", None)

    def test_negative_qty(self):
        from modules.feeding_logic import validate_feeding_input
        with pytest.raises(ValueError):
            validate_feeding_input(1, "Grass", "-5", "kg", None)

    def test_empty_feed_name(self):
        from modules.feeding_logic import validate_feeding_input
        d = validate_feeding_input(1, "", 10, "kg", None)
        assert d["feed_name"] is None

    def test_empty_date_branch(self):
        from modules.feeding_logic import validate_feeding_input
        d = validate_feeding_input(1, "Grass", 10, "kg", "")
        assert d["feed_date"] is None


# ---------- Breeding ----------
class TestBreedingLogic:
    def test_ok(self):
        from modules.breeding_logic import validate_breeding_input
        d = validate_breeding_input(1, 2, "2025-08-20", "Pregnant",
                                    "2026-05-20", None, None)
        assert d["female_id"] == 1
        assert d["male_id"] == 2

    def test_no_male(self):
        from modules.breeding_logic import validate_breeding_input
        d = validate_breeding_input(1, "", None, "Mated", None, None, None)
        assert d["male_id"] is None

    def test_bad_female_id(self):
        from modules.breeding_logic import validate_breeding_input
        with pytest.raises(ValueError, match="must be a number"):
            validate_breeding_input("abc", None, None, "Mated", None, None, None)

    def test_bad_male_id(self):
        from modules.breeding_logic import validate_breeding_input
        with pytest.raises(ValueError, match="must be a number"):
            validate_breeding_input(1, "abc", None, "Mated", None, None, None)

    def test_bad_status(self):
        from modules.breeding_logic import validate_breeding_input
        with pytest.raises(ValueError, match="Status"):
            validate_breeding_input(1, None, None, "Unknown", None, None, None)

    def test_missing_female(self):
        from modules.breeding_logic import validate_breeding_input
        with pytest.raises(ValueError, match="Female ID"):
            validate_breeding_input("", None, None, "Mated", None, None, None)

    def test_bad_mating_date(self):
        from modules.breeding_logic import validate_breeding_input
        with pytest.raises(ValueError, match="Mating date"):
            validate_breeding_input(1, None, "bad", "Mated", None, None, None)

    def test_bad_expected_delivery(self):
        from modules.breeding_logic import validate_breeding_input
        with pytest.raises(ValueError, match="Expected delivery"):
            validate_breeding_input(1, None, None, "Pregnant", "bad", None, None)

    def test_bad_delivery_date(self):
        from modules.breeding_logic import validate_breeding_input
        with pytest.raises(ValueError, match="Delivery date"):
            validate_breeding_input(1, None, None, "Delivered",
                                    "2026-05-20", "bad", None)


# ---------- Production ----------
class TestProductionLogic:
    def test_milk(self):
        from modules.production_logic import validate_production_input
        d = validate_production_input(1, "Milk", "18.5", "", "2025-12-01")
        assert d["unit"] == "L"

    def test_egg_default_unit(self):
        from modules.production_logic import validate_production_input
        d = validate_production_input(1, "Egg", 10, "", None)
        assert d["unit"] == "pc"

    def test_weight_default_unit(self):
        from modules.production_logic import validate_production_input
        d = validate_production_input(1, "Weight", 50, "", None)
        assert d["unit"] == "kg"

    def test_bad_animal_id(self):
        from modules.production_logic import validate_production_input
        with pytest.raises(ValueError, match="must be a number"):
            validate_production_input("abc", "Milk", 1, "L", None)

    def test_bad_type(self):
        from modules.production_logic import validate_production_input
        with pytest.raises(ValueError, match="Product type"):
            validate_production_input(1, "Ice", "1", "L", None)

    def test_bad_qty(self):
        from modules.production_logic import validate_production_input
        with pytest.raises(ValueError):
            validate_production_input(1, "Milk", "abc", "L", None)

    def test_negative_qty(self):
        from modules.production_logic import validate_production_input
        with pytest.raises(ValueError, match="non-negative"):
            validate_production_input(1, "Milk", "-5", "L", None)

    def test_empty_date_branch(self):
        from modules.production_logic import validate_production_input
        d = validate_production_input(1, "Milk", 10, "L", "")
        assert d["record_date"] is None


# ---------- Inventory ----------
class TestInventoryLogic:
    def test_ok(self):
        from modules.inventory_logic import validate_inventory_input
        d = validate_inventory_input("Grass", "Feed", "100", "kg", "5")
        assert d["quantity"] == 100.0

    def test_bad_category(self):
        from modules.inventory_logic import validate_inventory_input
        with pytest.raises(ValueError, match="Category"):
            validate_inventory_input("Grass", "Food", 10, "kg", 5)

    def test_low_stock(self):
        from modules.inventory_logic import is_low_stock
        assert is_low_stock(3) is True
        assert is_low_stock(10) is False

    def test_default_unit(self):
        from modules.inventory_logic import validate_inventory_input
        d = validate_inventory_input("X", "Feed", 1, "", 0)
        assert d["unit"] == "-"

    def test_empty_qty_price(self):
        from modules.inventory_logic import validate_inventory_input
        d = validate_inventory_input("X", "Feed", "", "-", "")
        assert d["quantity"] == 0.0
        assert d["unit_price"] == 0.0

    def test_bad_qty(self):
        from modules.inventory_logic import validate_inventory_input
        with pytest.raises(ValueError, match="Quantity must be numeric"):
            validate_inventory_input("X", "Feed", "abc", "kg", "5")

    def test_bad_price(self):
        from modules.inventory_logic import validate_inventory_input
        with pytest.raises(ValueError, match="Unit price must be numeric"):
            validate_inventory_input("X", "Feed", "10", "kg", "abc")

    def test_negative_price(self):
        from modules.inventory_logic import validate_inventory_input
        with pytest.raises(ValueError, match="non-negative"):
            validate_inventory_input("X", "Feed", "10", "kg", "-5")

    def test_negative_qty(self):
        from modules.inventory_logic import validate_inventory_input
        with pytest.raises(ValueError, match="non-negative"):
            validate_inventory_input("X", "Feed", "-1", "kg", "5")

    def test_empty_name(self):
        from modules.inventory_logic import validate_inventory_input
        with pytest.raises(ValueError, match="Item name"):
            validate_inventory_input("", "Feed", 1, "kg", 5)


# ---------- Sales ----------
class TestSalesLogic:
    def test_ok(self):
        from modules.sales_logic import validate_sale_input
        d = validate_sale_input(None, "Milk", "50", "70",
                                "2025-11-15", "Local")
        assert d["total"] == 3500.0

    def test_bad_animal_id(self):
        from modules.sales_logic import validate_sale_input
        with pytest.raises(ValueError, match="must be a number"):
            validate_sale_input("abc", "Milk", 1, 1, None, None)

    def test_zero_qty(self):
        from modules.sales_logic import validate_sale_input
        with pytest.raises(ValueError, match="positive"):
            validate_sale_input(None, "Milk", "0", "70", None, None)

    def test_missing_item(self):
        from modules.sales_logic import validate_sale_input
        with pytest.raises(ValueError, match="Item name"):
            validate_sale_input(None, "", "1", "1", None, None)

    def test_bad_qty(self):
        from modules.sales_logic import validate_sale_input
        with pytest.raises(ValueError, match="Quantity must be numeric"):
            validate_sale_input(None, "Milk", "abc", "1", None, None)

    def test_bad_price(self):
        from modules.sales_logic import validate_sale_input
        with pytest.raises(ValueError, match="Unit price must be numeric"):
            validate_sale_input(None, "Milk", "1", "abc", None, None)

    def test_negative_price(self):
        from modules.sales_logic import validate_sale_input
        with pytest.raises(ValueError, match="non-negative"):
            validate_sale_input(None, "Milk", "1", "-5", None, None)

    def test_bad_date(self):
        from modules.sales_logic import validate_sale_input
        with pytest.raises(ValueError, match="Sale date"):
            validate_sale_input(None, "Milk", "1", "1", "bad", None)

    def test_empty_animal_id(self):
        from modules.sales_logic import validate_sale_input
        d = validate_sale_input("", "Milk", 1, 1, None, None)
        assert d["animal_id"] is None


# ---------- Purchase ----------
class TestPurchaseLogic:
    def test_ok(self):
        from modules.purchase_logic import validate_purchase_input
        d = validate_purchase_input(None, "Feed", "100", "32",
                                    "2025-11-10", "Feed Co.")
        assert d["total"] == 3200.0

    def test_bad_animal_id(self):
        from modules.purchase_logic import validate_purchase_input
        with pytest.raises(ValueError, match="must be a number"):
            validate_purchase_input("abc", "Feed", 1, 1, None, None)

    def test_bad_qty(self):
        from modules.purchase_logic import validate_purchase_input
        with pytest.raises(ValueError, match="Quantity must be numeric"):
            validate_purchase_input(None, "Feed", "abc", "1", None, None)

    def test_bad_price(self):
        from modules.purchase_logic import validate_purchase_input
        with pytest.raises(ValueError, match="Unit price must be numeric"):
            validate_purchase_input(None, "Feed", "1", "abc", None, None)

    def test_negative_price(self):
        from modules.purchase_logic import validate_purchase_input
        with pytest.raises(ValueError, match="non-negative"):
            validate_purchase_input(None, "Feed", "1", "-5", None, None)

    def test_bad_date(self):
        from modules.purchase_logic import validate_purchase_input
        with pytest.raises(ValueError, match="Purchase date"):
            validate_purchase_input(None, "Feed", 1, 1, "bad", None)

    def test_empty_animal_id(self):
        from modules.purchase_logic import validate_purchase_input
        d = validate_purchase_input("", "Feed", 1, 1, None, None)
        assert d["animal_id"] is None

    def test_missing_item(self):
        from modules.purchase_logic import validate_purchase_input
        with pytest.raises(ValueError, match="Item name"):
            validate_purchase_input(None, "", "1", "1", None, None)

    def test_empty_date_branch(self):
        from modules.purchase_logic import validate_purchase_input
        d = validate_purchase_input(None, "Feed", 10, 5, "", None)
        assert d["purchase_date"] is None


# ---------- Finance ----------
class TestFinanceLogic:
    def test_ok(self):
        from modules.finance_logic import validate_finance_input
        d = validate_finance_input("Income", "Sale", "5000",
                                    "Milk", "2025-12-01")
        assert d["amount"] == 5000.0

    def test_bad_type(self):
        from modules.finance_logic import validate_finance_input
        with pytest.raises(ValueError, match="Type"):
            validate_finance_input("Unknown", None, "100", None, None)

    def test_bad_amount(self):
        from modules.finance_logic import validate_finance_input
        with pytest.raises(ValueError, match="Amount"):
            validate_finance_input("Income", None, "abc", None, None)

    def test_negative_amount(self):
        from modules.finance_logic import validate_finance_input
        with pytest.raises(ValueError, match="non-negative"):
            validate_finance_input("Income", None, "-100", None, None)

    def test_empty_optional(self):
        from modules.finance_logic import validate_finance_input
        d = validate_finance_input("Income", "", "100", "", "")
        assert d["category"] is None

    def test_empty_date_branch(self):
        from modules.finance_logic import validate_finance_input
        d = validate_finance_input("Income", "Sale", "100", "X", "")
        assert d["entry_date"] is None

    def test_compute_profit(self):
        from modules.finance_logic import compute_profit
        assert compute_profit(5000, 2000) == 3000.0
        assert compute_profit(1000, 3000) == -2000.0


# ---------- Dashboard ----------
class TestDashboardLogic:
    def test_normalize_date_object(self):
        from modules.dashboard_logic import normalize_to_date
        assert normalize_to_date(date(2025, 12, 6)) == date(2025, 12, 6)

    def test_normalize_datetime(self):
        from modules.dashboard_logic import normalize_to_date
        assert normalize_to_date(datetime(2025, 12, 6, 10, 30)) == \
            date(2025, 12, 6)

    def test_normalize_str(self):
        from modules.dashboard_logic import normalize_to_date
        assert normalize_to_date("2025-12-06") == date(2025, 12, 6)

    def test_normalize_none(self):
        from modules.dashboard_logic import normalize_to_date
        assert normalize_to_date(None) is None

    def test_normalize_invalid_str(self):
        from modules.dashboard_logic import normalize_to_date
        assert normalize_to_date("not-a-date") is None

    def test_sort_events(self):
        from modules.dashboard_logic import sort_events
        events = [
            (date(2025, 12, 1), "a"),
            (date(2025, 12, 5), "b"),
            (None, "c"),
            (date(2025, 11, 1), "d"),
        ]
        result = sort_events(events)
        assert len(result) == 3
        assert result[0][1] == "b"


# ---------- Reports ----------
class TestReportsLogic:
    def test_period_format(self):
        from modules.reports_logic import period_format
        assert period_format("Daily") == "%Y-%m-%d"
        assert period_format("Unknown") == "%Y-%m"

    def test_report_filename(self):
        from modules.reports_logic import report_filename
        name = report_filename("Monthly")
        assert name.startswith("report_monthly_")
        assert name.endswith(".csv")
# ---------- Final 6-line coverage ----------
class TestFinalCoverage:
    def test_feeding_empty_date_branch(self):
        from modules.feeding_logic import validate_feeding_input
        d = validate_feeding_input(1, "Grass", 10, "kg", "")
        assert d["feed_date"] is None

    def test_finance_empty_date_branch(self):
        from modules.finance_logic import validate_finance_input
        d = validate_finance_input("Income", "Sale", "100", "X", "")
        assert d["entry_date"] is None

    def test_production_empty_date_branch(self):
        from modules.production_logic import validate_production_input
        d = validate_production_input(1, "Milk", 10, "L", "")
        assert d["record_date"] is None

    def test_production_no_unit_branch(self):
        from modules.production_logic import validate_production_input
        d = validate_production_input(1, "Weight", 50, "", None)
        assert d["unit"] == "kg"

    def test_purchase_empty_date_branch(self):
        from modules.purchase_logic import validate_purchase_input
        d = validate_purchase_input(None, "Feed", 10, 5, "", None)
        assert d["purchase_date"] is None

    def test_vaccination_empty_vaccine_date_branch(self):
        from modules.vaccination_logic import validate_vaccination_input
        d = validate_vaccination_input(1, "FMD", "", "2025-12-01", None)
        assert d["vaccine_date"] is None