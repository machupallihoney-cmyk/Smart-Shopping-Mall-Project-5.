import unittest
from app import calculate_bill


class TestBillingRules(unittest.TestCase):
    def test_amount_above_limit_gets_15_percent_discount(self):
        result = calculate_bill(15000)
        self.assertEqual(result["discount"], 2250)
        self.assertEqual(result["payable"], 12750)

    def test_amount_equal_to_limit_gets_no_discount(self):
        result = calculate_bill(10000)
        self.assertEqual(result["discount"], 0)
        self.assertEqual(result["payable"], 10000)

    def test_amount_below_limit_gets_no_discount(self):
        result = calculate_bill(8000)
        self.assertEqual(result["discount"], 0)
        self.assertEqual(result["payable"], 8000)


if __name__ == "__main__":
    unittest.main()
