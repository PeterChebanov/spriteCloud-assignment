from decimal import Decimal

import pytest

from framework.domain import OrderSummary

pytestmark = pytest.mark.unit


def test_order_summary_adds_tax_rounded_to_cents() -> None:
    summary = OrderSummary.for_prices([Decimal("29.99"), Decimal("15.99"), Decimal("7.99")])

    assert summary == OrderSummary(
        subtotal=Decimal("53.97"), tax=Decimal("4.32"), total=Decimal("58.29")
    )


def test_order_summary_of_no_items_is_zero() -> None:
    assert OrderSummary.for_prices([]) == OrderSummary(
        subtotal=Decimal(0), tax=Decimal("0.00"), total=Decimal("0.00")
    )
