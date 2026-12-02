from typing import ClassVar

from playwright.sync_api import Page

TEST_ID_ATTRIBUTE = "data-test"


class BasePage:
    PATH: ClassVar[str]

    def __init__(self, page: Page) -> None:
        self.page = page

    def open(self) -> None:
        self.page.goto(self.PATH)
