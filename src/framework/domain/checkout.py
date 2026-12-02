from collections.abc import Iterable
from dataclasses import dataclass
from decimal import Decimal
from typing import Self

from framework.domain.money import round_to_cents

# saucedemo rule: tax is 8% of the item total, rounded to cents.
TAX_RATE = Decimal("0.08")


@dataclass(frozen=True)
class Customer:
    first_name: str
    last_name: str
    postal_code: str


@dataclass(frozen=True)
class OrderSummary:
    subtotal: Decimal
    tax: Decimal
    total: Decimal

    @classmethod
    def for_prices(cls, prices: Iterable[Decimal]) -> Self:
        subtotal = sum(prices, Decimal(0))
        tax = round_to_cents(subtotal * TAX_RATE)
        return cls(subtotal=subtotal, tax=tax, total=subtotal + tax)
