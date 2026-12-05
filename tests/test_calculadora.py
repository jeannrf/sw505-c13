import pytest

from src.calculadora import calcular, division, multiplica, resta, suma


def test_suma():
    assert suma(2, 3) == 5


def test_resta():
    assert resta(5, 3) == 2
    assert resta(3, 5) == -2


def test_multiplica():
    assert multiplica(4, 3) == 12
    assert multiplica(7, 0) == 0


def test_division():
    assert division(10, 4) == 2.5


def test_division_entre_cero():
    with pytest.raises(ValueError):
        division(1, 0)


@pytest.mark.parametrize("x, esperado", [(-5, 0), (0, 0), (5, 6), (10, 11), (11, 22)])
def test_calcular(x, esperado):
    assert calcular(x) == esperado
