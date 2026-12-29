"""رابط خط فرمان (منو) برای کار با حساب بانکی."""

from .account import BankAccount
from .console import Console
from .exceptions import BankError

MENU_TEXT = """
===== Bank Account Menu =====
1) Deposit
2) Withdraw
3) Show balance
0) Exit"""


def create_account(console: Console) -> BankAccount:
    """نام و موجودی اولیه را می‌گیرد و یک حساب می‌سازد."""
    # تا وقتی نام خالی است دوباره می‌پرسیم
    owner = ""
    while not owner:
        owner = console.ask("Account owner name: ")
        if not owner:
            console.say("Error: Owner name cannot be empty")

    while True:
        balance = console.ask_number("Initial balance: ")
        try:
            return BankAccount(owner, balance)
        except BankError as error:
            console.say(f"Error: {error}")


class BankCLI:
    """حلقهٔ منوی اصلی که روی یک حساب کار می‌کند."""

    def __init__(self, account: BankAccount, console: Console) -> None:
        self._account = account
        self._console = console
        # نگاشت گزینهٔ منو به تابع مربوطه؛ افزودن گزینه‌ی جدید آسان است
        self._actions = {
            "1": self._deposit,
            "2": self._withdraw,
            "3": self._show_balance,
        }

    def run(self) -> None:
        """منو را نشان می‌دهد تا کاربر گزینهٔ خروج را بزند."""
        while True:
            self._console.say(MENU_TEXT)
            choice = self._console.ask("Choose an option: ")

            if choice == "0":
                self._console.say("Goodbye!")
                return

            action = self._actions.get(choice)
            if action is None:
                self._console.say("Error: Invalid option")
            else:
                action()

    def _deposit(self) -> None:
        amount = self._console.ask_number("Deposit amount: ")
        try:
            self._account.deposit(amount)
        except BankError as error:
            self._console.say(f"Error: {error}")
        else:
            self._console.say(
                f"Deposit successful. Balance: {self._account.balance}"
            )

    def _withdraw(self) -> None:
        amount = self._console.ask_number("Withdrawal amount: ")
        try:
            self._account.withdraw(amount)
        except BankError as error:
            self._console.say(f"Error: {error}")
        else:
            self._console.say(
                f"Withdrawal successful. Balance: {self._account.balance}"
            )

    def _show_balance(self) -> None:
        self._console.say(
            f"{self._account.owner}'s balance: {self._account.balance}"
        )
