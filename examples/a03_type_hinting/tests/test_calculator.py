import unittest
from examples.a03_type_hinting.calculator import add

class TestCalculator(unittest.TestCase):

    def test_add_positive_numbers(self):
        self.assertEqual(add(5, 10), 15)

    def test_add_negative_numbers(self):
        self.assertEqual(add(-5, -10), -15)

    def test_add_mixed_numbers(self):
        self.assertEqual(add(5, -10), -5)
        
    def test_add_with_zero(self):
        self.assertEqual(add(5, 0), 5)

    def test_type_error(self):
        with self.assertRaises(TypeError):
            add("5", 10)
        with self.assertRaises(TypeError):
            add(5, "10")

if __name__ == '__main__':
    unittest.main()