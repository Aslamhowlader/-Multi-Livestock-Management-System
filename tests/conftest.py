"""
pytest fixtures for the livestock system.

- Sets up a dedicated test database (livestock_db_test).
- Truncates all tables before every test.
- Patches `database.DB_CONFIG` so all modules use the test DB.
"""
import os
import re
import sys
import pytest
import mysql.connector
from mysql.connector import Error

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, ROOT)

TEST_DB = "livestock_db_test"

DB_CONFIG = {
    "host": "127.0.0.1",
    "port": 3306,
    "user": "root",
    "password": "",
    "database": TEST_DB,
    "charset": "utf8mb4",
    "use_unicode": True,
    "autocommit": False,
}

TABLES = [
    "finance", "purchases", "sales", "inventory", "production",
    "breeding", "feeding", "vaccinations", "health_records",
    "animals", "animal_types", "users",
]


# ---------- Session: create test DB ----------
@pytest.fixture(scope="session", autouse=True)
def setup_test_db():
    conn = mysql.connector.connect(host="127.0.0.1", user="root", password="")
    cur = conn.cursor()
    cur.execute(f"CREATE DATABASE IF NOT EXISTS {TEST_DB} "
                f"CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci")
    cur.execute(f"USE {TEST_DB}")

    with open(os.path.join(ROOT, "schema.sql"), "r", encoding="utf-8") as f:
        sql = f.read()

    clean = re.sub(r"(CREATE\s+DATABASE[^;]*;|USE\s+\w+\s*;)",
                   "", sql, flags=re.IGNORECASE)
    for stmt in [s.strip() for s in clean.split(";") if s.strip()]:
        try:
            cur.execute(stmt)
        except Error:
            pass

    conn.commit()
    cur.close()
    conn.close()
    yield


# ---------- Per-test: truncate + reseed ----------
@pytest.fixture(autouse=True)
def clean_tables():
    conn = mysql.connector.connect(**DB_CONFIG)
    cur = conn.cursor()
    cur.execute("SET FOREIGN_KEY_CHECKS = 0")
    for t in TABLES:
        cur.execute(f"TRUNCATE TABLE {t}")
    cur.execute("SET FOREIGN_KEY_CHECKS = 1")
    cur.execute(
        "INSERT INTO animal_types (name) VALUES "
        "('Cow'),('Goat'),('Sheep'),('Buffalo'),('Poultry'),('Duck'),('Other')"
    )
    conn.commit()
    cur.close()
    conn.close()
    yield


# ---------- Patch database.DB_CONFIG ----------
@pytest.fixture
def db(monkeypatch):
    import database
    monkeypatch.setattr(database, "DB_CONFIG", DB_CONFIG)
    database._pool = None
    return database.execute


@pytest.fixture
def db_mod(monkeypatch):
    """Return the patched database module (for transaction tests)."""
    import database
    monkeypatch.setattr(database, "DB_CONFIG", DB_CONFIG)
    database._pool = None
    return database


# ---------- Sample data fixtures ----------
@pytest.fixture
def cow_type_id(db):
    return db("SELECT id FROM animal_types WHERE name='Cow'", fetch=True)[0]["id"]


@pytest.fixture
def seed_animal(db, cow_type_id):
    return db(
        "INSERT INTO animals (tag_no, animal_type_id, breed, gender, weight) "
        "VALUES (%s,%s,%s,%s,%s)",
        ("TEST-001", cow_type_id, "Holstein", "Female", 420.0)
    )


@pytest.fixture
def seed_male(db, cow_type_id):
    return db(
        "INSERT INTO animals (tag_no, animal_type_id, breed, gender, weight) "
        "VALUES (%s,%s,%s,%s,%s)",
        ("BULL-001", cow_type_id, "Friesian", "Male", 500.0)
    )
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