import unittest

from heldnav.desk import find_market, find_position, markets, positions


class DeskBookTest(unittest.TestCase):
    def test_finds_eth_market(self):
        market = find_market("eth-usdc")
        self.assertIsNotNone(market)
        self.assertEqual("ETH", market.collateral_symbol)
        self.assertEqual(7500, market.max_ltv_bps)

    def test_lists_sample_book(self):
        self.assertEqual(3, len(markets()))
        self.assertEqual(3, len(positions()))
        self.assertIsNone(find_position("missing"))
        self.assertEqual("bob", find_position("pos-1002").owner)


if __name__ == "__main__":
    unittest.main()
