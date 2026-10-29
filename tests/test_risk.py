import unittest

from heldnav.risk import evaluate_borrow


class BorrowingLimitServiceTest(unittest.TestCase):
    def test_allows_borrow_below_limit(self):
        result = evaluate_borrow(1000, 500, 200, 7500)
        self.assertTrue(result.allowed)
        self.assertEqual(750, result.max_debt)
        self.assertEqual(700, result.total_debt)

    def test_rejects_borrow_above_limit(self):
        result = evaluate_borrow(1000, 500, 300, 7500)
        self.assertFalse(result.allowed)
        self.assertEqual(800, result.total_debt)

    def test_allows_borrow_exactly_at_limit(self):
        result = evaluate_borrow(1000, 500, 250, 7500)
        self.assertTrue(result.allowed)
        self.assertEqual(750, result.total_debt)

    def test_rejects_ltv_above_ten_thousand_basis_points(self):
        with self.assertRaises(ValueError):
            evaluate_borrow(1000, 0, 100, 10001)


if __name__ == "__main__":
    unittest.main()
