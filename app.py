"""Головне меню навчального набору Python-утиліт."""

import math

from calculator import calculate
from converter import convert_kilometers_to_miles
from password_generator import generate_password


def main() -> None:
    """Запускає консольне меню утиліт."""
    while True:
        print("\nНабір корисних утиліт")
        print("1. Калькулятор")
        print("2. Кілометри в милі")
        print("3. Генератор паролів")
        print("0. Вихід")
        choice = input("Оберіть дію: ").strip()

        if choice == "1":
            _run_calculator()
        elif choice == "2":
            _run_converter()
        elif choice == "3":
            _run_password_generator()
        elif choice == "0":
            print("До побачення!")
            return
        else:
            print("Невідомий пункт меню. Спробуйте ще раз.")


def _run_calculator() -> None:
    try:
        first = _read_finite_float("Перше число: ")
        operation = input("Операція (+, -, *, /): ").strip()
        second = _read_finite_float("Друге число: ")
        print(f"Результат: {calculate(first, operation, second):g}")
    except (ValueError, ZeroDivisionError) as error:
        print(f"Помилка: {error}")


def _run_converter() -> None:
    try:
        kilometers = _read_finite_float("Відстань у кілометрах: ")
        miles = convert_kilometers_to_miles(kilometers)
        print(f"{kilometers:g} км = {miles:.2f} миль")
    except ValueError as error:
        print(f"Помилка: {error}")


def _read_finite_float(prompt: str) -> float:
    """Зчитує скінченне число, відхиляючи NaN та нескінченність."""
    value = float(input(prompt))
    if not math.isfinite(value):
        raise ValueError("введіть скінченне число")
    return value


def _run_password_generator() -> None:
    try:
        length = int(input("Довжина пароля (від 8 до 64): "))
        print(f"Згенерований пароль: {generate_password(length)}")
    except ValueError as error:
        print(f"Помилка: {error}")


if __name__ == "__main__":
    main()
