from playwright.sync_api import Page

from framework.domain import Product
from framework.ui.components.inventory_item import InventoryItem


class CartList:
    def __init__(self, page: Page) -> None:
        self._root = page.get_by_test_id("cart-list")
        self._items = self._root.get_by_test_id("inventory-item")
        self.item_quantities = self._items.get_by_test_id("item-quantity")

    def products(self) -> list[Product]:
        self._root.wait_for()
        return [InventoryItem(item).product() for item in self._items.all()]
