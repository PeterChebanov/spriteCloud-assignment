from decimal import Decimal

import pytest

from framework.ui.price_text import parse_price

pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    ("text", "expected"),
    [("$29.99", "29.99"), ("Item total: $39.98", "39.98"), ("Tax: $3.20", "3.20")],
)
def test_price_is_read_from_label(text: str, expected: str) -> None:
    assert parse_price(text) == Decimal(expected)


def test_text_without_price_is_rejected() -> None:
    with pytest.raises(ValueError, match="No price"):
        parse_price("Free Pony Express Delivery!")
