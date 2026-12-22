# Подсчёт гласных (unittest)
import unittest

VOWELS = set("aeiouаеёиоуыэюя")

def count_vowels(text):
    return sum(1 for char in text.lower() if char in VOWELS)

class TestCountVowels(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(count_vowels(""), 0)

    def test_no_vowels(self):
        self.assertEqual(count_vowels("bcdfg"), 0)

    def test_mixed_case(self):
        self.assertEqual(count_vowels("AeIoU"), 5)

    def test_russian(self):
        self.assertEqual(count_vowels("Программирование"), 7)

    def test_digits_and_punctuation(self):
        self.assertEqual(count_vowels("a1, e2!?"), 2)

if __name__ == "__main__":
    unittest.main()