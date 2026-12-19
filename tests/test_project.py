import pytest
from app_model.records import check_column
from app_model.records import (
    get_all_records,
    add_record,
    update_record,
    delete_record
)
import app_model.db as db
from app_model.schema import create_tables
from app_model.users import register_user, login_user


def test_register_and_login(tmp_path, monkeypatch):
    # Use a temporary database for this test
    test_db = tmp_path / "test.db"
    monkeypatch.setattr(db, "DB_PATH", test_db)

    # Create the database tables
    create_tables()

    # Register a new user
    success, message = register_user("testuser", "Password123")

    assert success is True
    assert message == "Registration successful"

    # Check that the user can log in
    success, message = login_user("testuser", "Password123")

    assert success is True
    assert message == "Login successful"

def test_duplicate_username(tmp_path, monkeypatch):
    # Use a temporary database
    test_db = tmp_path / "duplicate_test.db"
    monkeypatch.setattr(db, "DB_PATH", test_db)

    # Create database tables
    create_tables()

    # Register the first user
    success, message = register_user("student", "Password123")
    assert success is True

    # Try registering the same username again
    success, message = register_user("student", "AnotherPassword123")

    assert success is False
    assert message == "Username already taken"

def test_records_crud(tmp_path, monkeypatch):
    # Use a temporary database
    test_db = tmp_path / "records_test.db"
    monkeypatch.setattr(db, "DB_PATH", test_db)

    # Create database tables
    create_tables()

    # Check the database starts empty
    assert len(get_all_records()) == 0

    # Add a test record
    add_record("Test Country", "Asia", 1000000, 500, 10)

    records = get_all_records()
    assert len(records) == 1

    record_id = records[0]["id"]

    # Update the record
    update_record(record_id, 700, 15)

    updated_record = get_all_records()[0]
    assert updated_record["cases"] == 700
    assert updated_record["deaths"] == 15

    # Delete the record
    delete_record(record_id)

    assert len(get_all_records()) == 0

def test_invalid_column_name(tmp_path, monkeypatch):
    # Use a temporary database
    test_db = tmp_path / "column_test.db"
    monkeypatch.setattr(db, "DB_PATH", test_db)

    # Create database tables
    create_tables()

    # Check a valid column
    assert check_column("cases") == "cases"

    # Check that an invalid column raises an error
    with pytest.raises(ValueError):
        check_column("oops")
