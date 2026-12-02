from playwright.sync_api import Page

from framework.core import report_step
from framework.domain import Customer
from framework.ui.pages.base_page import BasePage


class CheckoutInformationPage(BasePage):
    PATH = "/checkout-step-one.html"

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.error_message = page.get_by_test_id("error")
        self._first_name_input = page.get_by_test_id("firstName")
        self._last_name_input = page.get_by_test_id("lastName")
        self._postal_code_input = page.get_by_test_id("postalCode")
        self._continue_button = page.get_by_test_id("continue")

    def submit(self, customer: Customer) -> None:
        with report_step("Submit customer information"):
            self._first_name_input.fill(customer.first_name)
            self._last_name_input.fill(customer.last_name)
            self._postal_code_input.fill(customer.postal_code)
            self._continue_button.click()
