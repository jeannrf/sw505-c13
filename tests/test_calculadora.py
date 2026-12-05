import pytest

from src.calculadora import division, resta, suma


def test_suma():
    assert suma(2, 3) == 5


def test_resta():
    assert resta(5, 3) == 2
    assert resta(3, 5) == -2


def test_division():
    assert division(10, 4) == 2.5


def test_division_entre_cero():
    with pytest.raises(ValueError):
        division(1, 0)
