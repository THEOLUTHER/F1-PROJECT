
import pytest
from src.database.database import Database


@pytest.fixture
def db(tmp_path):
    database = Database()
    database.connection.close()

    database.connection = __import__("sqlite3").connect(
        tmp_path / "test.db"
    )
    database.connection.row_factory = __import__("sqlite3").Row
    database.connection.execute("PRAGMA foreign_keys = ON")
    database.create_tables()

    yield database

    database.close()


def test_add_team(db):
    team_id = db.add_team("Mercedes")
    assert team_id > 0
    assert db.get_teams()[0]["name"] == "Mercedes"


def test_add_driver(db):
    team_id = db.add_team("Mercedes")
    db.add_driver(team_id, "Lewis Hamilton", 44)

    drivers = db.get_drivers(team_id)

    assert drivers[0]["name"] == "Lewis Hamilton"
    assert drivers[0]["number"] == 44


def test_add_car(db):
    team_id = db.add_team("Mercedes")
    db.add_car(team_id, "Mercedes W16")

    cars = db.get_cars(team_id)

    assert cars[0]["model"] == "Mercedes W16"


def test_add_component(db):
    team_id = db.add_team("Mercedes")
    car_id = db.add_car(team_id, "Mercedes W16")
    db.add_component(car_id, "Engine", "Good")

    components = db.get_components(car_id)

    assert components[0]["name"] == "Engine"
    assert components[0]["condition"] == "Good"


def test_update_driver_points(db):
    team_id = db.add_team("Mercedes")
    driver_id = db.add_driver(team_id, "Lewis Hamilton", 44)

    db.update_driver_points(driver_id, 25)

    assert db.get_drivers(team_id)[0]["points"] == 25


def test_update_component_condition(db):
    team_id = db.add_team("Mercedes")
    car_id = db.add_car(team_id, "Mercedes W16")
    component_id = db.add_component(car_id, "Tyres", "Good")

    db.update_component_condition(component_id, "Damaged")

    assert db.get_components(car_id)[0]["condition"] == "Damaged"


def test_negative_points(db):
    with pytest.raises(ValueError):
        db.update_driver_points(1, -5)

