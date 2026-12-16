import pytest
from src.models.driver import Driver


def test_driver_creation():
    driver = Driver("Lewis Hamilton", 44)

    assert driver.name == "Lewis Hamilton"
    assert driver.number == 44
    assert driver.points == 0


def test_update_points():
    driver = Driver("Lewis Hamilton", 44)

    driver.update_points(25)

    assert driver.points == 25


def test_negative_points():
    driver = Driver("Lewis Hamilton", 44)

    with pytest.raises(ValueError):
        driver.update_points(-5)
