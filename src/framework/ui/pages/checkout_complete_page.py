from playwright.sync_api import Page

from framework.ui.components import Header
from framework.ui.pages.base_page import BasePage


class CheckoutCompletePage(BasePage):
    PATH = "/checkout-complete.html"

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.header = Header(page)
        self.confirmation_header = page.get_by_test_id("complete-header")
