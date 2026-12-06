"""Verify schema.sql file."""
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SCHEMA = os.path.join(ROOT, "schema.sql")


class TestSchemaFile:
    def test_file_exists(self):
        assert os.path.exists(SCHEMA)

    def test_has_create_database(self):
        with open(SCHEMA, "r", encoding="utf-8") as f:
            content = f.read()
        assert "CREATE DATABASE" in content.upper()
        assert "livestock_db" in content

    def test_has_use_statement(self):
        with open(SCHEMA, "r", encoding="utf-8") as f:
            content = f.read()
        assert re.search(r"USE\s+livestock_db\s*;", content, re.IGNORECASE)

    def test_all_tables(self):
        with open(SCHEMA, "r", encoding="utf-8") as f:
            content = f.read().upper()
        tables = [
            "ANIMAL_TYPES", "ANIMALS", "HEALTH_RECORDS", "VACCINATIONS",
            "FEEDING", "BREEDING", "PRODUCTION", "INVENTORY",
            "SALES", "PURCHASES", "FINANCE",
        ]
        for t in tables:
            assert f"CREATE TABLE IF NOT EXISTS {t}" in content, f"Missing: {t}"

    def test_seeded_animal_types(self):
        with open(SCHEMA, "r", encoding="utf-8") as f:
            content = f.read()
        for animal in ["Cow", "Goat", "Sheep", "Buffalo",
                       "Poultry", "Duck", "Other"]:
            assert animal in content