"""Animals CRUD and validation."""
import pytest


class TestAddAnimal:
    def test_minimal(self, db, cow_type_id):
        aid = db(
            "INSERT INTO animals (tag_no, animal_type_id) VALUES (%s,%s)",
            ("C-001", cow_type_id)
        )
        assert aid > 0
        row = db("SELECT * FROM animals WHERE id=%s", (aid,), fetch=True)[0]
        assert row["tag_no"] == "C-001"
        assert row["status"] == "Active"
        assert row["gender"] == "Female"

    def test_full(self, db, cow_type_id):
        aid = db(
            "INSERT INTO animals (tag_no, animal_type_id, breed, gender, "
            "birth_date, weight, status, notes) VALUES (%s,%s,%s,%s,%s,%s,%s,%s)",
            ("C-002", cow_type_id, "Jersey", "Male", "2023-05-15", 400.5,
             "Active", "Test note")
        )
        row = db("SELECT * FROM animals WHERE id=%s", (aid,), fetch=True)[0]
        assert row["breed"] == "Jersey"
        assert row["gender"] == "Male"
        assert float(row["weight"]) == 400.5

    def test_duplicate_tag_fails(self, db, cow_type_id, seed_animal):
        with pytest.raises(RuntimeError):
            db("INSERT INTO animals (tag_no, animal_type_id) VALUES (%s,%s)",
               ("TEST-001", cow_type_id))


class TestUpdateAnimal:
    def test_update_weight(self, db, seed_animal):
        db("UPDATE animals SET weight=%s WHERE id=%s", (500.0, seed_animal))
        row = db("SELECT weight FROM animals WHERE id=%s",
                 (seed_animal,), fetch=True)[0]
        assert float(row["weight"]) == 500.0

    def test_update_status(self, db, seed_animal):
        db("UPDATE animals SET status=%s WHERE id=%s", ("Sold", seed_animal))
        row = db("SELECT status FROM animals WHERE id=%s",
                 (seed_animal,), fetch=True)[0]
        assert row["status"] == "Sold"


class TestDeleteAnimal:
    def test_delete_cascades(self, db, seed_animal):
        db("INSERT INTO health_records (animal_id, disease) VALUES (%s,%s)",
           (seed_animal, "Mastitis"))
        db("INSERT INTO vaccinations (animal_id, vaccine_name) VALUES (%s,%s)",
           (seed_animal, "FMD"))
        db("INSERT INTO feeding (animal_id, feed_name) VALUES (%s,%s)",
           (seed_animal, "Grass"))

        db("DELETE FROM animals WHERE id=%s", (seed_animal,))

        assert db("SELECT COUNT(*) AS c FROM health_records",
                  fetch=True)[0]["c"] == 0
        assert db("SELECT COUNT(*) AS c FROM vaccinations",
                  fetch=True)[0]["c"] == 0
        assert db("SELECT COUNT(*) AS c FROM feeding",
                  fetch=True)[0]["c"] == 0


class TestSearchFilter:
    def test_search_by_tag(self, db, seed_animal):
        rows = db("SELECT tag_no FROM animals WHERE tag_no LIKE %s",
                  ("%TEST%",), fetch=True)
        assert len(rows) == 1
        assert rows[0]["tag_no"] == "TEST-001"

    def test_filter_by_status(self, db, seed_animal, cow_type_id):
        db("INSERT INTO animals (tag_no, animal_type_id, status) "
           "VALUES (%s,%s,%s)", ("C-100", cow_type_id, "Sold"))

        rows = db("SELECT tag_no FROM animals WHERE status=%s",
                  ("Active",), fetch=True)
        assert len(rows) == 1
        assert rows[0]["tag_no"] == "TEST-001"

    def test_filter_by_type(self, db, seed_animal, cow_type_id):
        goat_id = db("SELECT id FROM animal_types WHERE name='Goat'",
                     fetch=True)[0]["id"]
        db("INSERT INTO animals (tag_no, animal_type_id) VALUES (%s,%s)",
           ("G-001", goat_id))

        rows = db(
            "SELECT a.tag_no FROM animals a "
            "JOIN animal_types at ON a.animal_type_id=at.id "
            "WHERE at.name=%s", ("Cow",), fetch=True
        )
        assert len(rows) == 1
        assert rows[0]["tag_no"] == "TEST-001"