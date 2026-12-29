"""اجرای «تست کد» صورت پروژه: ``python demo.py``."""

from bank import BankAccount


def main() -> None:
    account = BankAccount("Ali", 5000)
    print(account.balance)  # 5000

    account.deposit(2000)
    print(account.balance)  # 7000

    account.withdraw(1000)
    print(account.balance)  # 6000

    # تلاش برای موجودی منفی باید ValueError بدهد
    try:
        account.balance = -500
    except ValueError as error:
        print("Error:", error)  # Error: Balance cannot be negative


if __name__ == "__main__":
    main()
