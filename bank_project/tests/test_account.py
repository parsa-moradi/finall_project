"""تست‌های واحد برای کلاس BankAccount."""

import unittest

from bank import (
    BankAccount,
    InsufficientFundsError,
    InvalidAmountError,
    NegativeBalanceError,
)


class BankAccountTests(unittest.TestCase):
    def setUp(self):
        # قبل از هر تست یک حساب تازه ساخته می‌شود
        self.account = BankAccount("Ali", 5000)

    def test_initial_state(self):
        self.assertEqual(self.account.owner, "Ali")
        self.assertEqual(self.account.balance, 5000)

    def test_negative_initial_balance_rejected(self):
        with self.assertRaises(NegativeBalanceError):
            BankAccount("Ali", -1)

    def test_setter_rejects_negative(self):
        with self.assertRaises(ValueError) as ctx:
            self.account.balance = -500
        self.assertEqual(str(ctx.exception), "Balance cannot be negative")
        self.assertEqual(self.account.balance, 5000)

    def test_deposit(self):
        self.account.deposit(2000)
        self.assertEqual(self.account.balance, 7000)

    def test_deposit_invalid_amounts(self):
        for amount in (0, -10):
            with self.subTest(amount=amount):
                with self.assertRaises(InvalidAmountError):
                    self.account.deposit(amount)
        self.assertEqual(self.account.balance, 5000)

    def test_withdraw(self):
        self.account.withdraw(1000)
        self.assertEqual(self.account.balance, 4000)

    def test_withdraw_entire_balance(self):
        self.account.withdraw(5000)
        self.assertEqual(self.account.balance, 0)

    def test_withdraw_invalid_amounts(self):
        for amount in (0, -10):
            with self.subTest(amount=amount):
                with self.assertRaises(InvalidAmountError):
                    self.account.withdraw(amount)

    def test_withdraw_insufficient_funds(self):
        with self.assertRaises(InsufficientFundsError) as ctx:
            self.account.withdraw(5001)
        self.assertEqual(str(ctx.exception), "Insufficient funds")
        self.assertEqual(self.account.balance, 5000)

    def test_nan_inf_and_wrong_types_rejected(self):
        bad_values = (float("nan"), float("inf"), float("-inf"), "100", None,
                      True)
        for value in bad_values:
            with self.subTest(value=value):
                with self.assertRaises(InvalidAmountError):
                    BankAccount("Ali", value)
                with self.assertRaises(InvalidAmountError):
                    self.account.deposit(value)
                with self.assertRaises(InvalidAmountError):
                    self.account.withdraw(value)
        self.assertEqual(self.account.balance, 5000)

    def test_errors_are_value_errors(self):
        with self.assertRaises(ValueError):
            self.account.withdraw(10**9)


if __name__ == "__main__":
    unittest.main()
