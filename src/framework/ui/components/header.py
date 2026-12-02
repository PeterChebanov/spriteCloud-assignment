import allure
from playwright.sync_api import Page


class Header:
    def __init__(self, page: Page) -> None:
        self.cart_badge = page.get_by_test_id("shopping-cart-badge")
        self._cart_link = page.get_by_test_id("shopping-cart-link")

    def open_cart(self) -> None:
        with allure.step("Open the cart"):
            self._cart_link.click()
