"""Генератор паролів на основі криптографічно стійкого вибору."""

import secrets
import string


def generate_password(length: int) -> str:
    """Створює пароль із літер, цифр і спеціальних символів."""
    if not 8 <= length <= 64:
        raise ValueError("довжина пароля має бути від 8 до 64 символів")

    alphabet = string.ascii_letters + string.digits + "!@#$%&*?"
    return "".join(secrets.choice(alphabet) for _ in range(length))
