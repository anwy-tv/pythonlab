# Сжатие строки (unittest)
import unittest
from itertools import groupby

def compress_string(text):
    compressed = "".join(
        f"{char}{len(list(group))}" for char, group in groupby(text)
    )
    return compressed if len(compressed) < len(text) else text

class TestCompressString(unittest.TestCase):
    def test_repeats(self):
        self.assertEqual(compress_string("aabcccccaaa"), "a2b1c5a3")
        self.assertEqual(compress_string("a" * 12), "a12")

    def test_no_repeats(self):
        self.assertEqual(compress_string("abc"), "abc")

    def test_same_length_returns_original(self):
        self.assertEqual(compress_string("aa"), "aa")

    def test_one_char(self):
        self.assertEqual(compress_string("a"), "a")

    def test_empty(self):
        self.assertEqual(compress_string(""), "")

if __name__ == "__main__":
    unittest.main()