import math
import unittest

def is_prime(number):
    if number < 2:
        return False
    if number == 2:
        return True
    if number % 2 == 0:
        return False
    for divisor in range(3, math.isqrt(number) + 1, 2):
        if number % divisor == 0:
            return False
    return True

class TestIsPrime(unittest.TestCase):
    def test_boundaries(self):
        for number in (-7, 0, 1):
            with self.subTest(number=number):
                self.assertFalse(is_prime(number))

    def test_small_primes(self):
        for number in (2, 3, 5, 13):
            with self.subTest(number=number):
                self.assertTrue(is_prime(number))

    def test_composite(self):
        for number in (4, 9, 15, 25, 7917):
            with self.subTest(number=number):
                self.assertFalse(is_prime(number))

    def test_large_primes(self):
        self.assertTrue(is_prime(7919))
        self.assertTrue(is_prime(1_000_000_007))

if __name__ == "__main__":
    unittest.main()