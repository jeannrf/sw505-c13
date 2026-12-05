from src.calculadora import resta, suma


def test_suma():
    assert suma(2, 3) == 5


def test_resta():
    assert resta(5, 3) == 2
    assert resta(3, 5) == -2
