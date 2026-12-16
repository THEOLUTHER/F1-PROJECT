import pytest
from src.models.component import Component


def test_component_creation():
    engine = Component("Engine", "Good")

    assert engine.name == "Engine"
    assert engine.condition == "Good"


def test_check_condition():
    tyres = Component("Tyres", "Damaged")

    assert tyres.check_condition() is False


def test_replace_component():
    tyres = Component("Tyres", "Damaged")

    tyres.replace()

    assert tyres.condition == "Good"
    assert tyres.check_condition() is True


def test_invalid_condition():
    with pytest.raises(ValueError):
        Component("Engine", "Broken")


def test_empty_name():
    with pytest.raises(ValueError):
        Component("", "Good")
