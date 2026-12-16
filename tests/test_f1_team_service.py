import pytest
import sqlite3

from src.services.f1_team_service import F1TeamService
from src.models.f1_team import F1Team
from src.database.database import Database


@pytest.fixture
def database(tmp_path):
    db = Database()
    db.close()

    db.connection = sqlite3.connect(tmp_path / "test.db")
    db.connection.row_factory = sqlite3.Row
    db.connection.execute("PRAGMA foreign_keys = ON")
    db.create_tables()

    yield db

    db.close()


def test_service_creation(database):
    team = F1Team("Mercedes")
    service = F1TeamService(team, database)
    assert service.team == team


def test_add_driver(database):
    team = F1Team("Mercedes")
    service = F1TeamService(team, database)

    driver = service.add_driver("Lewis Hamilton", 44)

    assert driver.name == "Lewis Hamilton"
    assert len(team.drivers) == 1
    assert database.get_drivers(service.team_id)[0]["name"] == "Lewis Hamilton"


def test_add_car(database):
    team = F1Team("Mercedes")
    service = F1TeamService(team, database)

    car = service.add_car("Mercedes W16")

    assert car.model == "Mercedes W16"
    assert len(team.cars) == 1
    assert database.get_cars(service.team_id)[0]["model"] == "Mercedes W16"


def test_get_team(database):
    team = F1Team("Mercedes")
    service = F1TeamService(team, database)

    result = service.get_team()

    assert result["name"] == "Mercedes"


def test_invalid_team(database):
    with pytest.raises(TypeError):
        F1TeamService("Mercedes", database)
