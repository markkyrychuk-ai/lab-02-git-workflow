"""Функції простого калькулятора."""


def calculate(first: float, operation: str, second: float) -> float:
    """Виконує одну з чотирьох арифметичних операцій."""
    if operation == "+":
        return first + second
    if operation == "-":
        return first - second
    if operation == "*":
        return first * second
    if operation == "/":
        if second == 0:
            raise ZeroDivisionError("ділити на нуль не можна")
        return first / second
    raise ValueError("підтримуються операції +, -, * та /")
