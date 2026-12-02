from playwright.sync_api import Page

from framework.core import report_step
from framework.domain import OrderSummary
from framework.ui.components import CartList
from framework.ui.pages.base_page import BasePage
from framework.ui.price_text import parse_price


class CheckoutOverviewPage(BasePage):
    PATH = "/checkout-step-two.html"

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.cart_list = CartList(page)
        self._subtotal_label = page.get_by_test_id("subtotal-label")
        self._tax_label = page.get_by_test_id("tax-label")
        self._total_label = page.get_by_test_id("total-label")
        self._finish_button = page.get_by_test_id("finish")

    def order_summary(self) -> OrderSummary:
        return OrderSummary(
            subtotal=parse_price(self._subtotal_label.inner_text()),
            tax=parse_price(self._tax_label.inner_text()),
            total=parse_price(self._total_label.inner_text()),
        )

    def finish(self) -> None:
        with report_step("Finish the order"):
            self._finish_button.click()
