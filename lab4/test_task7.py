# Валидация пароля (pytest)
import string
import pytest

def is_strong_password(password):
    return all([
        len(password) >= 8,
        any(c.isupper() for c in password),
        any(c.islower() for c in password),
        any(c.isdigit() for c in password),
        any(c in string.punctuation for c in password),
    ])

def test_valid_password():
    assert is_strong_password("Abcdef1!") is True

@pytest.mark.parametrize("password", [
    "Ab1!xyz",   # короткий
    "Abcdefg!",  # нет цифры
    "abcdef1!",  # нет заглавной
    "ABCDEF1!",  # нет строчной
    "Abcdefg1",  # нет спецсимвола
])
def test_weak_password(password):
    assert is_strong_password(password) is False