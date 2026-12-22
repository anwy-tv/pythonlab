# Панграмма (pytest)
import pytest

ENGLISH = set("abcdefghijklmnopqrstuvwxyz")
RUSSIAN = set("абвгдеёжзийклмнопрстуфхцчшщъыьэюя")

def is_pangram(text):
    letters = set(text.lower())
    return ENGLISH <= letters or RUSSIAN <= letters

@pytest.mark.parametrize("text", [
    "The quick brown fox jumps over the lazy dog",
    "Съешь же ещё этих мягких французских булок, да выпей чаю",
    "The!! quick@ brown# fox$ jumps 123 over the lazy dog???",
])
def test_pangram(text):
    assert is_pangram(text) is True

@pytest.mark.parametrize("text", [
    "The quick brown fox jumps over the lazy do",   # нет g
    "The quick brown fox jumps over the lazy cat",  # нет d и g
    "Съешь же еще этих мягких французских булок, да выпей чаю",  # нет ё
    "",
    "!@#$%^&* 12345",
])
def test_not_pangram(text):
    assert is_pangram(text) is False