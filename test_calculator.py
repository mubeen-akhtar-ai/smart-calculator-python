"""Tests for the Smart Calculator project."""

import unittest

from calculator import calculate, format_number, get_last_calculation, percentage_of, square_root


class TestCalculator(unittest.TestCase):
    def test_addition(self):
        self.assertEqual(calculate(10, "+", 5), 15)

    def test_subtraction(self):
        self.assertEqual(calculate(10, "-", 15), -5)

    def test_multiplication(self):
        self.assertEqual(calculate(8, "*", 3), 24)

    def test_division(self):
        self.assertEqual(calculate(10, "/", 4), 2.5)

    def test_power(self):
        self.assertEqual(calculate(2, "**", 5), 32)

    def test_modulo(self):
        self.assertEqual(calculate(10, "%", 3), 1)

    def test_divide_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            calculate(10, "/", 0)

    def test_invalid_operator(self):
        with self.assertRaises(ValueError):
            calculate(10, "&", 5)
    def test_square_root(self):
        self.assertEqual(square_root(25), 5)
        self.assertEqual(square_root(81), 9)
        self.assertEqual(square_root(0), 0)
        with self.assertRaises(ValueError):
            square_root(-4)

    def test_get_last_calculation(self):
        self.assertIsNone(get_last_calculation([]))
        self.assertEqual(
        get_last_calculation(["10 + 5 = 15", "sqrt(81) = 9"]),
        "sqrt(81) = 9",
    )
    def test_format_number(self):
        self.assertEqual(format_number(15.0), "15")
        self.assertEqual(format_number(2.5), "2.5")
    def test_percentage_of(self) :
        self.assertEqual(percentage_of(200, 10), 20)
        self.assertEqual(percentage_of(80, 50), 40)
        self.assertEqual(percentage_of(500, 0), 0)


if __name__ == "__main__":
    unittest.main()
