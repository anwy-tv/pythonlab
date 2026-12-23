# общие элементы двух списков - пересечение (unittest)
import unittest

def find_common_elements(first, second):
    result = []
    for item in first:
        if item in second and item not in result:
            result.append(item)
    return result

class TestFindCommonElements(unittest.TestCase):
    def test_common(self):
        self.assertEqual(find_common_elements([7, 6, 3, 4], [4, 3, 10]), [3, 4])

    def test_different(self):
        self.assertEqual(find_common_elements([5, 15], [3, 4]), [])

    def test_empty(self):
        self.assertEqual(find_common_elements([], [1, 2]), [])
        self.assertEqual(find_common_elements([7, 9], []), [])

    def test_duplicates(self):
        self.assertEqual(find_common_elements([1, 2, 2, 3, 1], [2, 1, 1]), [1, 2])

if __name__ == "__main__":
    unittest.main()