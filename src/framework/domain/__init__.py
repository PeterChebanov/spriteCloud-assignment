"""Domain layer: test-facing concepts shared by all other layers. Depends on nothing."""

from framework.domain.checkout import Customer, OrderSummary
from framework.domain.money import round_to_cents
from framework.domain.product import Product
from framework.domain.roles import ApiRole, UiRole

__all__ = ["ApiRole", "Customer", "OrderSummary", "Product", "UiRole", "round_to_cents"]
