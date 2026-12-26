"""Unit tests for the account management system."""

import unittest

from account import Account, get_share_price


class TestGetSharePrice(unittest.TestCase):
    def test_aapl_price(self):
        self.assertEqual(get_share_price("AAPL"), 150.0)

    def test_tsla_price(self):
        self.assertEqual(get_share_price("TSLA"), 250.0)

    def test_googl_price(self):
        self.assertEqual(get_share_price("GOOGL"), 3000.0)

    def test_unknown_symbol(self):
        with self.assertRaises(KeyError):
            get_share_price("MSFT")


class TestAccount(unittest.TestCase):
    def test_create_account_with_initial_deposit(self):
        acc = Account("a1", "Alice", 1000.0)
        self.assertEqual(acc.balance, 1000.0)
        self.assertEqual(acc.initial_deposit, 1000.0)

    def test_create_account_zero_deposit(self):
        acc = Account("a2", "Bob")
        self.assertEqual(acc.balance, 0.0)

    def test_deposit_positive_amount(self):
        acc = Account("a3", "C", 0.0)
        res = acc.deposit(500.0)
        self.assertEqual(res["status"], "success")
        self.assertEqual(res["new_balance"], 500.0)

    def test_deposit_negative_amount_raises(self):
        acc = Account("a4", "D")
        with self.assertRaises(ValueError):
            acc.deposit(-5.0)

    def test_deposit_zero_raises(self):
        acc = Account("a5", "E")
        with self.assertRaises(ValueError):
            acc.deposit(0.0)

    def test_withdraw_sufficient_funds(self):
        acc = Account("a6", "F", 1000.0)
        res = acc.withdraw(400.0)
        self.assertEqual(res["status"], "success")
        self.assertEqual(res["new_balance"], 600.0)

    def test_withdraw_insufficient_funds_raises(self):
        acc = Account("a7", "G", 100.0)
        with self.assertRaises(ValueError):
            acc.withdraw(200.0)

    def test_withdraw_negative_amount_raises(self):
        acc = Account("a8", "H")
        with self.assertRaises(ValueError):
            acc.withdraw(-1.0)

    def test_withdraw_zero_raises(self):
        acc = Account("a9", "I")
        with self.assertRaises(ValueError):
            acc.withdraw(0.0)

    def test_buy_shares_sufficient_funds(self):
        acc = Account("b1", "J", 1000.0)
        res = acc.buy_shares("AAPL", 2)
        self.assertEqual(res["status"], "success")
        self.assertEqual(res["cost"], 300.0)
        self.assertEqual(res["new_balance"], 700.0)
        self.assertEqual(acc.get_holdings(), {"AAPL": 2})

    def test_buy_shares_insufficient_funds_raises(self):
        acc = Account("b2", "K", 100.0)
        with self.assertRaises(ValueError):
            acc.buy_shares("AAPL", 2)

    def test_buy_shares_unknown_symbol_raises(self):
        acc = Account("b3", "L", 1000.0)
        with self.assertRaises(KeyError):
            acc.buy_shares("MSFT", 1)

    def test_buy_shares_negative_quantity_raises(self):
        acc = Account("b4", "M", 1000.0)
        with self.assertRaises(ValueError):
            acc.buy_shares("AAPL", -1)

    def test_buy_shares_zero_quantity_raises(self):
        acc = Account("b5", "N", 1000.0)
        with self.assertRaises(ValueError):
            acc.buy_shares("AAPL", 0)

    def test_sell_shares_sufficient_holdings(self):
        acc = Account("c1", "O", 1000.0)
        acc.buy_shares("AAPL", 2)
        res = acc.sell_shares("AAPL", 1)
        self.assertEqual(res["status"], "success")
        self.assertEqual(res["proceeds"], 150.0)
        self.assertEqual(acc.get_holdings(), {"AAPL": 1})

    def test_sell_shares_insufficient_holdings_raises(self):
        acc = Account("c2", "P", 1000.0)
        with self.assertRaises(ValueError):
            acc.sell_shares("AAPL", 1)

    def test_sell_shares_unknown_symbol_raises(self):
        acc = Account("c3", "Q", 1000.0)
        with self.assertRaises(KeyError):
            acc.sell_shares("MSFT", 1)

    def test_sell_shares_negative_quantity_raises(self):
        acc = Account("c4", "R", 1000.0)
        with self.assertRaises(ValueError):
            acc.sell_shares("AAPL", -1)

    def test_sell_shares_zero_quantity_raises(self):
        acc = Account("c5", "S", 1000.0)
        with self.assertRaises(ValueError):
            acc.sell_shares("AAPL", 0)

    def test_get_portfolio_value_after_buy(self):
        acc = Account("d1", "T", 1000.0)
        acc.buy_shares("AAPL", 1)
        # balance 850 + 1 share worth 150 = 1000
        self.assertLess(abs(acc.get_portfolio_value() - 1000.0), 1e-9)

    def test_get_portfolio_value_after_sell(self):
        acc = Account("d2", "U", 1000.0)
        acc.buy_shares("AAPL", 1)
        acc.sell_shares("AAPL", 1)
        self.assertLess(abs(acc.get_portfolio_value() - 1000.0), 1e-9)

    def test_get_profit_loss_positive(self):
        acc = Account("d3", "V", 100.0)
        acc.deposit(900.0)
        acc.buy_shares("AAPL", 1)
        # portfolio value = 850 + 150 = 1000; initial 100 -> pl = 900
        self.assertLess(abs(acc.get_profit_loss() - 900.0), 1e-9)

    def test_get_profit_loss_negative(self):
        acc2 = Account("d4b", "W2", 1000.0)
        acc2.buy_shares("AAPL", 1)
        acc2.withdraw(500.0)
        # portfolio = 350 + 150 = 500, initial 1000 -> -500
        self.assertLess(abs(acc2.get_profit_loss() - (-500.0)), 1e-9)

    def test_get_profit_loss_zero(self):
        acc = Account("d5", "X", 1000.0)
        self.assertLess(abs(acc.get_profit_loss() - 0.0), 1e-9)

    def test_get_holdings_after_buy(self):
        acc = Account("e1", "Y", 1000.0)
        acc.buy_shares("AAPL", 3)
        acc.buy_shares("TSLA", 1)
        self.assertEqual(acc.get_holdings(), {"AAPL": 3, "TSLA": 1})

    def test_get_holdings_after_sell_all(self):
        acc = Account("e2", "Z", 1000.0)
        acc.buy_shares("AAPL", 2)
        acc.sell_shares("AAPL", 2)
        self.assertEqual(acc.get_holdings(), {})

    def test_get_holdings_empty(self):
        acc = Account("e3", "Z2")
        self.assertEqual(acc.get_holdings(), {})

    def test_get_transactions_chronological_order(self):
        acc = Account("f1", "A1", 1000.0)
        acc.deposit(500.0)
        acc.buy_shares("AAPL", 1)
        acc.sell_shares("AAPL", 1)
        txns = acc.get_transactions()
        self.assertEqual(len(txns), 3)
        types = [t["type"] for t in txns]
        self.assertEqual(types, ["deposit", "buy", "sell"])

    def test_get_transactions_includes_all_types(self):
        acc = Account("f2", "A2", 1000.0)
        acc.deposit(500.0)
        acc.withdraw(100.0)
        acc.buy_shares("AAPL", 1)
        acc.sell_shares("AAPL", 1)
        txns = acc.get_transactions()
        types = {t["type"] for t in txns}
        self.assertEqual(types, {"deposit", "withdraw", "buy", "sell"})

    def test_get_account_summary(self):
        acc = Account("g1", "A3", 1000.0)
        acc.deposit(500.0)
        s = acc.get_account_summary()
        self.assertEqual(s["account_id"], "g1")
        self.assertEqual(s["owner_name"], "A3")
        self.assertEqual(s["balance"], 1500.0)
        self.assertEqual(s["initial_deposit"], 1000.0)
        self.assertEqual(s["holdings"], {})
        self.assertEqual(s["portfolio_value"], 1500.0)
        self.assertLess(abs(s["profit_loss"] - 500.0), 1e-9)


if __name__ == "__main__":
    unittest.main()
