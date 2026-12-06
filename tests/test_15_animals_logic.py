"""Tests for Animals pure logic (no Tk)."""
import pytest
from modules.animals_logic import validate_animal_input


class TestValidateAnimalInput:
    def test_minimal(self):
        d = validate_animal_input("C-001", None, "Female", None, None)
        assert d["tag"] == "C-001"
        assert d["breed"] is None
        assert d["gender"] == "Female"
        assert d["birth"] is None
        assert d["weight"] is None

    def test_full(self):
        d = validate_animal_input(
            "C-002", "Jersey", "Male", "2023-05-15", "400.5"
        )
        assert d["tag"] == "C-002"
        assert d["breed"] == "Jersey"
        assert d["gender"] == "Male"
        assert d["birth"] == "2023-05-15"
        assert d["weight"] == 400.5

    def test_tag_strip(self):
        d = validate_animal_input("  C-003  ", None, "Female", None, None)
        assert d["tag"] == "C-003"

    def test_empty_tag_raises(self):
        with pytest.raises(ValueError, match="Tag No is required"):
            validate_animal_input("", None, "Female", None, None)
        with pytest.raises(ValueError, match="Tag No is required"):
            validate_animal_input("   ", None, "Female", None, None)

    def test_bad_birth_date(self):
        with pytest.raises(ValueError, match="Birth date"):
            validate_animal_input("C-1", None, "Female", "12/06/2025", None)
        with pytest.raises(ValueError, match="Birth date"):
            validate_animal_input("C-1", None, "Female", "2025-13-01", None)

    def test_birth_object(self):
        from datetime import date
        d = validate_animal_input("C-1", None, "Female", date(2025, 12, 6), None)
        assert d["birth"] == "2025-12-06"

    def test_weight_ok(self):
        assert validate_animal_input("C-1", None, "Female", None, "350")["weight"] == 350.0
        assert validate_animal_input("C-1", None, "Female", None, 350)["weight"] == 350.0

    def test_weight_zero(self):
        # 0 kg should be valid (newborn)
        assert validate_animal_input("C-1", None, "Female", None, "0")["weight"] == 0.0

    def test_weight_negative(self):
        with pytest.raises(ValueError, match="Weight must be"):
            validate_animal_input("C-1", None, "Female", None, "-5")

    def test_weight_non_numeric(self):
        with pytest.raises(ValueError, match="Weight must be"):
            validate_animal_input("C-1", None, "Female", None, "abc")
        with pytest.raises(ValueError, match="Weight must be"):
            validate_animal_input("C-1", None, "Female", None, "12x")

    def test_weight_empty_string(self):
        assert validate_animal_input("C-1", None, "Female", None, "")["weight"] is None

    def test_bad_gender(self):
        with pytest.raises(ValueError, match="Gender"):
            validate_animal_input("C-1", None, "Unknown", None, None)

    def test_breed_blank(self):
        d = validate_animal_input("C-1", "   ", "Female", None, None)
        assert d["breed"] is None