# Частота слов (pytest)
import string
import pytest

PUNCTUATION = string.punctuation + "«»—–…“”„"

def word_frequency(text):
    result = {}
    for raw_word in text.lower().split():
        word = raw_word.strip(PUNCTUATION)
        if word:
            result[word] = result.get(word, 0) + 1
    return result

@pytest.fixture
def case_text():
    return "Soup soup SOUP tea"

@pytest.fixture
def punctuation_text():
    return "Привет, мир! «Мир» — прекрасен..."

def test_case(case_text):
    assert word_frequency(case_text) == {"soup": 3, "tea": 1}

def test_punctuation(punctuation_text):
    assert word_frequency(punctuation_text) == {
        "привет": 1, "мир": 2, "прекрасен": 1
    }

def test_empty():
    assert word_frequency("") == {}