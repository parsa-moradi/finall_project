"""استثناهای اختصاصی پروژهٔ حساب بانکی.

همهٔ این کلاس‌ها از ``ValueError`` ارث می‌برند، پس کدی که
``except ValueError`` می‌نویسد (مطابق صورت پروژه) همچنان کار می‌کند.
"""


class BankError(ValueError):
    """کلاس پایهٔ همهٔ خطاهای دامنهٔ بانکی."""


class NegativeBalanceError(BankError):
    """زمانی که موجودی منفی تنظیم شود."""

    def __init__(self, message: str = "Balance cannot be negative") -> None:
        super().__init__(message)


class InvalidAmountError(BankError):
    """زمانی که مبلغ یا مقدار ورودی معتبر نباشد."""


class InsufficientFundsError(BankError):
    """زمانی که مبلغ برداشت از موجودی بیشتر باشد."""

    def __init__(self, message: str = "Insufficient funds") -> None:
        super().__init__(message)
