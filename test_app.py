from unittest import TestCase
from app import budget, date, Decimal as D


class Plan(TestCase):
    def run_plan(self, used, day):
        return budget(D(30), D(used), date(2026,1,1), date(2026,1,day), date(2026,1,11))

    def test_forecast(self):
        self.assertEqual(self.run_plan(10, 5), (20, D("3.33"), 25))

    def test_first_day(self):
        self.assertIsNone(self.run_plan(0, 1)[2])

    def test_overage(self):
        self.assertEqual(self.run_plan(35, 10)[:2], (0, 0))

    def test_invalid(self):
        for value, day in [(-1, 3), ("NaN", 2), (0, 11)]:
            with self.assertRaises(ValueError):
                self.run_plan(value, day)
