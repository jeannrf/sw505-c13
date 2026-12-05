def suma(a: float, b: float) -> float:
    return a + b


def resta(a: int, b: int) -> int:
    return a - b


def division(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("El divisor no puede ser cero.")
    return a / b


def calcular(x: float) -> float:
    if x <= 0:
        return 0
    if x > 10:
        return x * 2
    return x + 1
