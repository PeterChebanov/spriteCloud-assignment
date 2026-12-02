from enum import StrEnum

from playwright.sync_api import Page

from framework.core import report_step
from framework.ui.components import Header, InventoryItem
from framework.ui.pages.base_page import BasePage


class SortOrder(StrEnum):
    """Values of the sort dropdown options."""

    NAME_ASC = "az"
    NAME_DESC = "za"
    PRICE_ASC = "lohi"
    PRICE_DESC = "hilo"


class InventoryPage(BasePage):
    PATH = "/inventory.html"

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.header = Header(page)
        self.product_names = page.get_by_test_id("inventory-item-name")
        self.active_sort_option = page.get_by_test_id("active-option")
        self._list = page.get_by_test_id("inventory-list")
        self._items = page.get_by_test_id("inventory-item")
        self._sort_select = page.get_by_test_id("product-sort-container")

    def wait_until_loaded(self) -> None:
        self._list.wait_for()

    def item(self, name: str) -> InventoryItem:
        name_label = self.page.get_by_test_id("inventory-item-name").get_by_text(name, exact=True)
        return InventoryItem(self._items.filter(has=name_label))

    def add_to_cart(self, name: str) -> None:
        with report_step(f"Add '{name}' to the cart"):
            self.item(name).add_to_cart()

    def sort_by(self, order: SortOrder) -> None:
        with report_step(f"Sort products by {order.value}"):
            self._sort_select.select_option(order.value)
