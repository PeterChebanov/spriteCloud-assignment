from playwright.sync_api import Locator

from framework.domain import Product
from framework.ui.price_text import parse_price


class InventoryItem:
    def __init__(self, root: Locator) -> None:
        self._name = root.get_by_test_id("inventory-item-name")
        self._price = root.get_by_test_id("inventory-item-price")
        self._add_to_cart_button = root.get_by_role("button", name="Add to cart")

    def product(self) -> Product:
        return Product(name=self._name.inner_text(), price=parse_price(self._price.inner_text()))

    def add_to_cart(self) -> None:
        self._add_to_cart_button.click()
