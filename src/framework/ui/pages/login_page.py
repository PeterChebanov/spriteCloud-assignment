from playwright.sync_api import Page
from pydantic import SecretStr

from framework.core import report_step
from framework.ui.pages.base_page import BasePage


class LoginPage(BasePage):
    PATH = "/"

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.username_input = page.get_by_test_id("username")
        self.password_input = page.get_by_test_id("password")
        self.error_message = page.get_by_test_id("error")
        self._login_button = page.get_by_test_id("login-button")

    def log_in(self, username: str, password: SecretStr) -> None:
        with report_step(f"Log in as {username}"):
            self.username_input.fill(username)
            self.password_input.fill(password.get_secret_value())
            self._login_button.click()
