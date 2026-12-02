import re
from decimal import Decimal

# The amount in labels such as "$29.99" or "Item total: $39.98".
PRICE_PATTERN = re.compile(r"\$(\d+\.\d{2})")


def parse_price(text: str) -> Decimal:
    match = PRICE_PATTERN.search(text)
    if match is None:
        msg = f"No price in {text!r}"
        raise ValueError(msg)
    return Decimal(match.group(1))
