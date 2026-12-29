"""منطق اصلی (دامنه) حساب بانکی؛ بدون هیچ وابستگی به ورودی و خروجی."""

import math

from .exceptions import (
    InsufficientFundsError,
    InvalidAmountError,
    NegativeBalanceError,
)


def _ensure_valid_number(value: object) -> None:
    """بررسی می‌کند مقدار یک عدد واقعی و متناهی باشد (نه رشته، nan یا inf).

    Raises:
        InvalidAmountError: اگر مقدار عدد معتبر نباشد.
    """
    # bool زیرمجموعهٔ int است، پس جداگانه رد می‌شود
    is_number = isinstance(value, (int, float)) and not isinstance(value, bool)
    if not is_number or not math.isfinite(value):
        raise InvalidAmountError("Value must be a valid number")


class BankAccount:
    """حساب بانکی با نام صاحب حساب و موجودی اعتبارسنجی‌شده."""

    def __init__(self, owner: str, balance: float) -> None:
        """ساخت حساب جدید.

        Args:
            owner: نام صاحب حساب (ویژگی عمومی).
            balance: موجودی اولیه.

        Raises:
            BankError: اگر موجودی اولیه منفی یا نامعتبر باشد.
        """
        self.owner = owner  # طبق صورت پروژه عمومی است
        self.balance = balance  # از طریق setter اعتبارسنجی می‌شود

    @property
    def balance(self) -> float:
        """موجودی فعلی حساب."""
        return self._balance

    @balance.setter
    def balance(self, value: float) -> None:
        _ensure_valid_number(value)
        if value < 0:
            raise NegativeBalanceError()
        self._balance = value

    def deposit(self, amount: float) -> None:
        """مبلغ مثبت را به موجودی اضافه می‌کند.

        Raises:
            InvalidAmountError: اگر مبلغ صفر، منفی یا نامعتبر باشد.
        """
        _ensure_valid_number(amount)
        if amount <= 0:
            raise InvalidAmountError("Deposit amount must be positive")
        self.balance += amount

    def withdraw(self, amount: float) -> None:
        """مبلغ مثبت را از موجودی کم می‌کند.

        Raises:
            InvalidAmountError: اگر مبلغ صفر، منفی یا نامعتبر باشد.
            InsufficientFundsError: اگر موجودی کافی نباشد.
        """
        _ensure_valid_number(amount)
        if amount <= 0:
            raise InvalidAmountError("Withdrawal amount must be positive")
        # اول بررسی می‌کنیم تا موجودی هرگز منفی نشود
        if amount > self.balance:
            raise InsufficientFundsError()
        self.balance -= amount
