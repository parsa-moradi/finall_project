"""تست‌های منوی خط فرمان با ورودی/خروجی جعلی."""

import unittest

from bank import BankAccount
from bank.cli import BankCLI, create_account
from bank.console import Console


def make_console(inputs):
    """کنسول جعلی: ورودی از فهرست می‌آید و خروجی ذخیره می‌شود."""
    feed = iter(inputs)
    output = []
    console = Console(
        input_fn=lambda prompt: next(feed),
        output_fn=output.append,
    )
    return console, output


class CliTests(unittest.TestCase):
    def test_full_session(self):
        console, output = make_console(["1", "2000", "2", "1000", "3", "0"])
        account = BankAccount("Ali", 5000)
        BankCLI(account, console).run()
        self.assertEqual(account.balance, 6000)
        self.assertIn("Goodbye!", output)

    def test_errors_do_not_crash_menu(self):
        console, output = make_console(["2", "999", "1", "-5", "9", "0"])
        account = BankAccount("Ali", 100)
        BankCLI(account, console).run()
        self.assertEqual(account.balance, 100)
        self.assertIn("Error: Insufficient funds", output)
        self.assertIn("Error: Deposit amount must be positive", output)
        self.assertIn("Error: Invalid option", output)

    def test_non_numeric_amount_is_asked_again(self):
        console, _ = make_console(["1", "abc", "50", "0"])
        account = BankAccount("Ali", 100)
        BankCLI(account, console).run()
        self.assertEqual(account.balance, 150)

    def test_nan_and_inf_input_are_asked_again(self):
        console, _ = make_console(["1", "nan", "inf", "-inf", "50", "0"])
        account = BankAccount("Ali", 100)
        BankCLI(account, console).run()
        self.assertEqual(account.balance, 150)

    def test_empty_owner_is_asked_again(self):
        console, output = make_console(["", "   ", "Sara", "100"])
        account = create_account(console)
        self.assertEqual(account.owner, "Sara")
        self.assertIn("Error: Owner name cannot be empty", output)

    def test_create_account_retries_on_bad_balance(self):
        console, _ = make_console(["Sara", "-100", "abc", "300"])
        account = create_account(console)
        self.assertEqual(account.owner, "Sara")
        self.assertEqual(account.balance, 300)


if __name__ == "__main__":
    unittest.main()
