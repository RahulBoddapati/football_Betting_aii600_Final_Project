import unittest

from arbitrage import calculate_arbitrage


class ArbitrageTests(unittest.TestCase):
    def test_stakes_sum_to_budget_and_pay_equally(self):
        result = calculate_arbitrage(2.10, 2.05, 100)
        self.assertIsNotNone(result)
        self.assertAlmostEqual(result.over_stake + result.under_stake, 100)
        self.assertAlmostEqual(result.over_stake * 2.10, result.payout)
        self.assertAlmostEqual(result.under_stake * 2.05, result.payout)
        self.assertAlmostEqual(result.profit, 3.734939759)

    def test_break_even_and_overround_have_no_arbitrage(self):
        for over, under in ((2, 2), (1.9, 1.9)):
            with self.subTest(over=over, under=under):
                self.assertIsNone(calculate_arbitrage(over, under, 100))

    def test_rejects_invalid_prices_and_budget(self):
        for inputs in ((1, 2.05, 100), (2.10, float("nan"), 100), (2.10, 2.05, 0)):
            with self.subTest(inputs=inputs), self.assertRaises(ValueError):
                calculate_arbitrage(*inputs)
