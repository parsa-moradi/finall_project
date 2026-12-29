"""لایهٔ ورودی/خروجی کنسول.

ورودی و خروجی از بیرون تزریق می‌شوند تا بتوان در تست‌ها
آن‌ها را با نسخهٔ جعلی جایگزین کرد.
"""

import math
from typing import Callable


class Console:
    """پوشش ساده روی ``input`` و ``print``."""

    def __init__(
        self,
        input_fn: Callable[[str], str] = input,
        output_fn: Callable[..., None] = print,
    ) -> None:
        self._input = input_fn
        self._output = output_fn

    def say(self, message: str = "") -> None:
        """یک پیام چاپ می‌کند."""
        self._output(message)

    def ask(self, prompt: str) -> str:
        """یک رشته می‌گیرد و فاصله‌های ابتدا و انتها را حذف می‌کند."""
        return self._input(prompt).strip()

    def ask_number(self, prompt: str) -> float:
        """یک عدد می‌گیرد؛ تا زمانی که ورودی نامعتبر باشد دوباره می‌پرسد."""
        while True:
            try:
                number = float(self.ask(prompt))
            except ValueError:
                number = math.nan
            # float("nan") و float("inf") معتبر نیستند و رد می‌شوند
            if math.isfinite(number):
                return number
            self.say("Error: Please enter a valid number")
