import pytest
from src.services.f1_team_service import F1TeamService
from src.models.f1_team import F1Team


def test_service_creation():
    team = F1Team("Mercedes")
    service = F1TeamService(team)

    assert service.team == team


def test_add_driver():
    team = F1Team("Mercedes")
    service = F1TeamService(team)

    driver = service.add_driver("Lewis Hamilton", 44)

    assert driver.name == "Lewis Hamilton"
    assert len(team.drivers) == 1


def test_add_car():
    team = F1Team("Mercedes")
    service = F1TeamService(team)

    car = service.add_car("Mercedes W16")

    assert car.model == "Mercedes W16"
    assert len(team.cars) == 1


def test_get_team():
    team = F1Team("Mercedes")
    service = F1TeamService(team)

    result = service.get_team()

    assert result["name"] == "Mercedes"


def test_invalid_team():
    with pytest.raises(TypeError):
        F1TeamService("Mercedes")
