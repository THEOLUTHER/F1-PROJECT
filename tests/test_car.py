import pytest
from src.models.car import Car
from src.models.component import Component


def test_car_creation():
    car = Car("Mercedes W16")

    assert car.model == "Mercedes W16"
    assert car.components == []


def test_add_component():
    car = Car("Mercedes W16")
    engine = Component("Engine", "Good")

    car.add_component(engine)

    assert len(car.components) == 1
    assert car.components[0].name == "Engine"


def test_duplicate_component():
    car = Car("Mercedes W16")

    engine = Component("Engine", "Good")
    another_engine = Component("Engine", "Damaged")

    car.add_component(engine)

    with pytest.raises(ValueError):
        car.add_component(another_engine)


def test_invalid_component():
    car = Car("Mercedes W16")

    with pytest.raises(TypeError):
        car.add_component("Engine")


def test_check_car():
    car = Car("Mercedes W16")

    engine = Component("Engine", "Good")
    tyres = Component("Tyres", "Good")

    car.add_component(engine)
    car.add_component(tyres)

    assert car.check_car() is True


def test_car_not_ready():
    car = Car("Mercedes W16")

    tyres = Component("Tyres", "Damaged")
    car.add_component(tyres)

    assert car.check_car() is False


def test_car_without_components():
    car = Car("Mercedes W16")

    assert car.check_car() is False


def test_empty_car_model():
    with pytest.raises(ValueError):
        Car("")

