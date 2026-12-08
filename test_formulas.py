from decimal import Decimal
from unittest import TestCase
from formulas import break_even_units, floor_price, hourly_rate, reorder_point, weighted_split


class FormulaTests(TestCase):
    def test_discount(self):
        self.assertEqual(floor_price(70, 10), Decimal("77.78"))
        self.assertEqual(floor_price(70, 10, 10), Decimal("88.89"))

    def test_split(self):
        self.assertEqual(weighted_split(500, [1] * 8 + [".5"] * 4), [50] * 8 + [25] * 4)
        self.assertEqual(weighted_split(1, [1, 1, 1, 0]),
                         [Decimal(".34"), Decimal(".33"), Decimal(".33"), Decimal("0")])

    def test_hourly_rate(self):
        self.assertEqual(hourly_rate(3600, 400, 120), Decimal("33.34"))
        self.assertEqual(hourly_rate(3600, 400, 100), 40)

    def test_reorder(self):
        self.assertEqual(reorder_point(8, 6, 12), 60)
        self.assertEqual(reorder_point("2.1", 1, 0), 3)

    def test_break_even(self):
        self.assertEqual(break_even_units(600, 30, 14), 38)

    def test_bad_inputs(self):
        for f, args in [(floor_price, (70, 100)), (weighted_split, (10, [0, 0])),
                        (weighted_split, (".001", [1])), (hourly_rate, (100, 20, 0)),
                        (reorder_point, (-1, 1, 1)), (break_even_units, (100, 5, 5))]:
            with self.subTest(f=f.__name__), self.assertRaises(ValueError):
                f(*args)
