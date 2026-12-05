"""Calculadora básica: operaciones aritméticas sobre números.

Módulo del laboratorio SW505 – Herramientas de Construcción de Software.
"""


def suma(a: float, b: float) -> float:
    """
    Devuelve la suma de dos números.

    Args:
        a: Primer sumando.
        b: Segundo sumando.

    Returns:
        Resultado de la suma.
    """
    return a + b


def resta(a: int, b: int) -> int:
    """
    Devuelve la resta de dos enteros.

    Args:
        a: Minuendo.
        b: Sustraendo.

    Returns:
        Resultado de la resta.
    """
    return a - b


def multiplica(a: float, b: float) -> float:
    """
    Devuelve el producto de dos números.

    Args:
        a: Primer factor.
        b: Segundo factor.

    Returns:
        Resultado de la multiplicación.
    """
    return a * b


def division(a: float, b: float) -> float:
    """
    Devuelve el cociente de dos números.

    Args:
        a: Dividendo.
        b: Divisor. No puede ser cero.

    Returns:
        Resultado de la división.

    Raises:
        ValueError: Si el divisor ``b`` es cero.
    """
    if b == 0:
        raise ValueError("El divisor no puede ser cero.")
    return a / b


def calcular(x: float) -> float:
    """
    Transforma un número según su rango.

    Args:
        x: Número de entrada.

    Returns:
        0 si ``x`` es menor o igual a 0; ``x * 2`` si es mayor que 10;
        ``x + 1`` en los demás casos.
    """
    if x <= 0:
        return 0
    if x > 10:
        return x * 2
    return x + 1
