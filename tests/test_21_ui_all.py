"""
UI tests for all frames — smoke + interaction.

Requires a display:
- Windows/macOS: works directly
- Linux CI: run with `xvfb-run -a pytest`

Tests skip automatically if Tk cannot start.
"""
import pytest

pytestmark = pytest.mark.ui


# ============================================================
# Fixtures
# ============================================================
@pytest.fixture
def tk_root():
    """Create a hidden Tk root; skip if no display."""
    try:
        import customtkinter as ctk
        ctk.set_appearance_mode("light")
        root = ctk.CTk()
        root.withdraw()
        yield root
        root.destroy()
    except Exception as e:
        pytest.skip(f"Tk not available: {e}")


@pytest.fixture
def animals_frame(tk_root, db):
    from modules.animals import AnimalsFrame
    f = AnimalsFrame(tk_root)
    yield f
    f.destroy()


@pytest.fixture
def health_frame(tk_root, db):
    from modules.health import HealthFrame
    f = HealthFrame(tk_root)
    yield f
    f.destroy()


@pytest.fixture
def vaccination_frame(tk_root, db):
    from modules.vaccination import VaccinationFrame
    f = VaccinationFrame(tk_root)
    yield f
    f.destroy()


@pytest.fixture
def feeding_frame(tk_root, db):
    from modules.feeding import FeedingFrame
    f = FeedingFrame(tk_root)
    yield f
    f.destroy()


@pytest.fixture
def breeding_frame(tk_root, db):
    from modules.breeding import BreedingFrame
    f = BreedingFrame(tk_root)
    yield f
    f.destroy()


@pytest.fixture
def production_frame(tk_root, db):
    from modules.production import ProductionFrame
    f = ProductionFrame(tk_root)
    yield f
    f.destroy()


@pytest.fixture
def inventory_frame(tk_root, db):
    from modules.inventory import InventoryFrame
    f = InventoryFrame(tk_root)
    yield f
    f.destroy()


@pytest.fixture
def sales_frame(tk_root, db):
    from modules.sales import SalesFrame
    f = SalesFrame(tk_root)
    yield f
    f.destroy()


@pytest.fixture
def purchase_frame(tk_root, db):
    from modules.purchase import PurchaseFrame
    f = PurchaseFrame(tk_root)
    yield f
    f.destroy()


@pytest.fixture
def finance_frame(tk_root, db):
    from modules.finance import FinanceFrame
    f = FinanceFrame(tk_root)
    yield f
    f.destroy()


@pytest.fixture
def reports_frame(tk_root, db):
    from modules.reports import ReportsFrame
    f = ReportsFrame(tk_root)
    yield f
    f.destroy()


@pytest.fixture
def dashboard_frame(tk_root, db):
    from modules.dashboard import DashboardFrame
    f = DashboardFrame(tk_root)
    yield f
    f.destroy()


# ============================================================
# Smoke tests — every frame can be created
# ============================================================
class TestSmoke:
    def test_dashboard(self, dashboard_frame):
        assert dashboard_frame is not None

    def test_animals(self, animals_frame):
        assert animals_frame is not None

    def test_health(self, health_frame):
        assert health_frame is not None

    def test_vaccination(self, vaccination_frame):
        assert vaccination_frame is not None

    def test_feeding(self, feeding_frame):
        assert feeding_frame is not None

    def test_breeding(self, breeding_frame):
        assert breeding_frame is not None

    def test_production(self, production_frame):
        assert production_frame is not None

    def test_inventory(self, inventory_frame):
        assert inventory_frame is not None

    def test_sales(self, sales_frame):
        assert sales_frame is not None

    def test_purchase(self, purchase_frame):
        assert purchase_frame is not None

    def test_finance(self, finance_frame):
        assert finance_frame is not None

    def test_reports(self, reports_frame):
        assert reports_frame is not None


# ============================================================
# Animals
# ============================================================
class TestAnimalsUI:
    def test_collect_empty_tag_raises(self, animals_frame):
        animals_frame.clear()
        with pytest.raises(ValueError, match="Tag No"):
            animals_frame._collect()

    def test_collect_bad_weight_raises(self, animals_frame):
        animals_frame.clear()
        animals_frame.tag.insert(0, "UI-A-001")
        animals_frame.weight.insert(0, "abc")
        with pytest.raises(ValueError, match="Weight"):
            animals_frame._collect()

    def test_collect_ok(self, animals_frame):
        animals_frame.clear()
        animals_frame.tag.insert(0, "UI-A-002")
        animals_frame.weight.insert(0, "420")
        p = animals_frame._collect()
        assert p[0] == "UI-A-002"
        assert p[5] == 420.0

    def test_add_creates_row(self, animals_frame, db):
        animals_frame.clear()
        animals_frame.tag.insert(0, "UI-A-003")
        animals_frame.add()
        rows = db("SELECT tag_no FROM animals WHERE tag_no=%s",
                  ("UI-A-003",), fetch=True)
        assert len(rows) == 1

    def test_clear_resets(self, animals_frame):
        animals_frame.tag.insert(0, "X")
        animals_frame.clear()
        assert animals_frame.tag.get() == ""


# ============================================================
# Health
# ============================================================
class TestHealthUI:
    def test_collect_empty_animal_raises(self, health_frame):
        health_frame.clear()
        with pytest.raises(ValueError, match="Animal ID"):
            health_frame._collect()

    def test_add_record(self, health_frame, seed_animal, db):
        health_frame.clear()
        health_frame.aid.insert(0, str(seed_animal))
        health_frame.dis.insert(0, "Mastitis")
        health_frame.add()
        rows = db("SELECT disease FROM health_records WHERE animal_id=%s",
                  (seed_animal,), fetch=True)
        assert len(rows) == 1


# ============================================================
# Vaccination
# ============================================================
class TestVaccinationUI:
    def test_collect_empty_animal_raises(self, vaccination_frame):
        vaccination_frame.clear()
        with pytest.raises(ValueError, match="Animal ID"):
            vaccination_frame._collect()

    def test_add_record(self, vaccination_frame, seed_animal, db):
        vaccination_frame.clear()
        vaccination_frame.aid.insert(0, str(seed_animal))
        vaccination_frame.vac.insert(0, "FMD")
        vaccination_frame.vdate.insert(0, "2025-06-15")
        vaccination_frame.ddate.insert(0, "2025-12-15")
        vaccination_frame.add()
        rows = db("SELECT vaccine_name FROM vaccinations WHERE animal_id=%s",
                  (seed_animal,), fetch=True)
        assert len(rows) == 1


# ============================================================
# Feeding
# ============================================================
class TestFeedingUI:
    def test_collect_empty_animal_raises(self, feeding_frame):
        feeding_frame.clear()
        with pytest.raises(ValueError, match="Animal ID"):
            feeding_frame._collect()

    def test_add_record(self, feeding_frame, seed_animal, db):
        feeding_frame.clear()
        feeding_frame.aid.insert(0, str(seed_animal))
        feeding_frame.feed.insert(0, "Grass")
        feeding_frame.qty.insert(0, "25")
        feeding_frame.add()
        rows = db("SELECT feed_name FROM feeding WHERE animal_id=%s",
                  (seed_animal,), fetch=True)
        assert len(rows) == 1


# ============================================================
# Breeding
# ============================================================
class TestBreedingUI:
    def test_collect_empty_female_raises(self, breeding_frame):
        breeding_frame.clear()
        with pytest.raises(ValueError, match="Female ID"):
            breeding_frame._collect()

    def test_add_record(self, breeding_frame, seed_animal, seed_male, db):
        breeding_frame.clear()
        breeding_frame.fid.insert(0, str(seed_animal))
        breeding_frame.mid.insert(0, str(seed_male))
        breeding_frame.mdate.insert(0, "2025-08-20")
        breeding_frame.preg.set("Pregnant")
        breeding_frame.add()
        rows = db("SELECT pregnancy_status FROM breeding WHERE female_id=%s",
                  (seed_animal,), fetch=True)
        assert len(rows) == 1


# ============================================================
# Production
# ============================================================
class TestProductionUI:
    def test_collect_empty_animal_raises(self, production_frame):
        production_frame.clear()
        with pytest.raises(ValueError, match="Animal ID"):
            production_frame._collect()

    def test_add_record(self, production_frame, seed_animal, db):
        production_frame.clear()
        production_frame.aid.insert(0, str(seed_animal))
        production_frame.ptype.set("Milk")
        production_frame.qty.insert(0, "18.5")
        production_frame.add()
        rows = db("SELECT product_type FROM production WHERE animal_id=%s",
                  (seed_animal,), fetch=True)
        assert len(rows) == 1


# ============================================================
# Inventory
# ============================================================
class TestInventoryUI:
    def test_collect_empty_name_raises(self, inventory_frame):
        inventory_frame.clear()
        with pytest.raises(ValueError, match="Item name"):
            inventory_frame._collect()

    def test_add_record(self, inventory_frame, db):
        inventory_frame.clear()
        inventory_frame.name.insert(0, "Grass")
        inventory_frame.qty.insert(0, "100")
        inventory_frame.price.insert(0, "5")
        inventory_frame.add()
        rows = db("SELECT item_name FROM inventory WHERE item_name=%s",
                  ("Grass",), fetch=True)
        assert len(rows) == 1


# ============================================================
# Sales
# ============================================================
class TestSalesUI:
    def test_collect_empty_item_raises(self, sales_frame):
        sales_frame.clear()
        with pytest.raises(ValueError, match="Item name"):
            sales_frame._collect()

    def test_add_creates_sale_and_finance(self, sales_frame, db):
        sales_frame.clear()
        sales_frame.item.insert(0, "Milk")
        sales_frame.qty.insert(0, "10")
        sales_frame.price.insert(0, "70")
        sales_frame.add()
        sales = db("SELECT total FROM sales", fetch=True)
        finance = db("SELECT amount FROM finance WHERE category='Sale'",
                     fetch=True)
        assert len(sales) == 1
        assert float(sales[0]["total"]) == 700.0
        assert len(finance) == 1


# ============================================================
# Purchase
# ============================================================
class TestPurchaseUI:
    def test_collect_empty_item_raises(self, purchase_frame):
        purchase_frame.clear()
        with pytest.raises(ValueError, match="Item name"):
            purchase_frame._collect()

    def test_add_creates_purchase_and_finance(self, purchase_frame, db):
        purchase_frame.clear()
        purchase_frame.item.insert(0, "Feed")
        purchase_frame.qty.insert(0, "100")
        purchase_frame.price.insert(0, "32")
        purchase_frame.add()
        purchases = db("SELECT total FROM purchases", fetch=True)
        finance = db("SELECT amount FROM finance WHERE category='Purchase'",
                     fetch=True)
        assert len(purchases) == 1
        assert float(purchases[0]["total"]) == 3200.0
        assert len(finance) == 1


# ============================================================
# Finance
# ============================================================
class TestFinanceUI:
    def test_collect_empty_amount_raises(self, finance_frame):
        finance_frame.clear()
        finance_frame.amount.delete(0, "end")
        with pytest.raises(ValueError, match="Amount"):
            finance_frame._collect()

    def test_add_income(self, finance_frame, db):
        finance_frame.clear()
        finance_frame.type_cb.set("Income")
        finance_frame.category.insert(0, "Sale")
        finance_frame.amount.insert(0, "5000")
        finance_frame.add()
        rows = db("SELECT type FROM finance WHERE type='Income'", fetch=True)
        assert len(rows) == 1

    def test_add_expense(self, finance_frame, db):
        finance_frame.clear()
        finance_frame.type_cb.set("Expense")
        finance_frame.category.insert(0, "Purchase")
        finance_frame.amount.insert(0, "2000")
        finance_frame.add()
        rows = db("SELECT type FROM finance WHERE type='Expense'", fetch=True)
        assert len(rows) == 1


# ============================================================
# Reports
# ============================================================
class TestReportsUI:
    def test_generate_runs(self, reports_frame):
        reports_frame.period.set("Monthly")
        reports_frame.generate()  # Should not raise

    def test_generate_daily(self, reports_frame):
        reports_frame.period.set("Daily")
        reports_frame.generate()

    def test_generate_yearly(self, reports_frame):
        reports_frame.period.set("Yearly")
        reports_frame.generate()


# ============================================================
# Dashboard
# ============================================================
class TestDashboardUI:
    def test_refresh_runs(self, dashboard_frame):
        dashboard_frame.refresh()  # Should not raise

    def test_load_stats(self, dashboard_frame, seed_animal):
        dashboard_frame.load_stats()
        # Stats cards rendered without error

    def test_load_charts(self, dashboard_frame):
        dashboard_frame.load_charts()

    def test_load_activity(self, dashboard_frame, seed_animal):
        dashboard_frame.load_activity()

    def test_load_due_vaccinations(self, dashboard_frame, seed_animal, db):
        db("INSERT INTO vaccinations (animal_id, vaccine_name, due_date) "
           "VALUES (%s, %s, CURDATE() + INTERVAL 10 DAY)",
           (seed_animal, "FMD"))
        dashboard_frame.load_due_vaccinations()