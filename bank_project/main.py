"""نقطهٔ ورود برنامه: ``python main.py``."""

from bank.cli import BankCLI, create_account
from bank.console import Console


def main() -> None:
    console = Console()
    try:
        account = create_account(console)
        console.say(
            f"Account for {account.owner} created "
            f"with balance {account.balance}."
        )
        BankCLI(account, console).run()
    except (KeyboardInterrupt, EOFError):
        # Ctrl+C یا Ctrl+D: بدون traceback خارج می‌شویم
        console.say("\nProgram stopped by user. Goodbye!")


if __name__ == "__main__":
    main()
