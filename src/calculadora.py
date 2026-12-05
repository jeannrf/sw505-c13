def suma(a: float, b: float) -> float:
    return a + b


def resta(a: int, b: int) -> int:
    return a - b


def division(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("El divisor no puede ser cero.")
    return a / b
