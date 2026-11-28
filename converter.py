"""Конвертація одиниць відстані."""


def convert_kilometers_to_miles(kilometers: float) -> float:
    """Перетворює кілометри на милі."""
    if kilometers < 0:
        raise ValueError("відстань не може бути від'ємною")
    return kilometers * 0.621371
