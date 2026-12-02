from playwright.sync_api import Page

from framework.core import report_step
from framework.ui.components import CartList
from framework.ui.pages.base_page import BasePage


class CartPage(BasePage):
    PATH = "/cart.html"

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.cart_list = CartList(page)
        self._checkout_button = page.get_by_test_id("checkout")

    def check_out(self) -> None:
        with report_step("Proceed to checkout"):
            self._checkout_button.click()
