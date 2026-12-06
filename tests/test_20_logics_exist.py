"""Verify all *_logic.py modules exist with expected exports."""
import os
import importlib

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
MODULES = os.path.join(ROOT, "modules")

LOGIC_EXPORTS = {
    "animals_logic":     ["validate_animal_input"],
    "health_logic":      ["validate_health_input"],
    "vaccination_logic": ["validate_vaccination_input", "classify_due"],
    "feeding_logic":     ["validate_feeding_input"],
    "breeding_logic":    ["validate_breeding_input"],
    "production_logic":  ["validate_production_input"],
    "inventory_logic":   ["validate_inventory_input", "is_low_stock"],
    "sales_logic":       ["validate_sale_input"],
    "purchase_logic":    ["validate_purchase_input"],
    "finance_logic":     ["validate_finance_input", "compute_profit"],
    "dashboard_logic":   ["normalize_to_date", "sort_events"],
    "reports_logic":     ["period_format", "report_filename"],
}


class TestLogicModules:
    def test_all_files_present(self):
        for name in LOGIC_EXPORTS:
            path = os.path.join(MODULES, f"{name}.py")
            assert os.path.exists(path), f"Missing: {name}.py"

    def test_all_exports(self):
        for name, funcs in LOGIC_EXPORTS.items():
            mod = importlib.import_module(f"modules.{name}")
            for fn in funcs:
                assert hasattr(mod, fn), f"{name}.{fn} missing"