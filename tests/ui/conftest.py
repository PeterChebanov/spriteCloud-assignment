from collections.abc import Generator

import pytest
from playwright.sync_api import BrowserContext, Page, Playwright, expect

from framework.business import UiActor
from framework.config import Account, get_settings
from framework.core import attach_png
from framework.domain import UiRole
from framework.ui.pages import (
    TEST_ID_ATTRIBUTE,
    CartPage,
    CheckoutCompletePage,
    CheckoutInformationPage,
    CheckoutOverviewPage,
    InventoryPage,
    LoginPage,
)


@pytest.fixture(scope="session", autouse=True)
def browser_defaults(playwright: Playwright) -> None:
    playwright.selectors.set_test_id_attribute(TEST_ID_ATTRIBUTE)
    expect.set_options(timeout=get_settings().ui.action_timeout_ms)


# Replaces the --base-url option of pytest-playwright: the URL comes from the environment profile.
@pytest.fixture(scope="session")
def base_url() -> str:
    return str(get_settings().ui.base_url)


@pytest.fixture
def context(context: BrowserContext) -> BrowserContext:
    settings = get_settings().ui
    context.set_default_timeout(settings.action_timeout_ms)
    context.set_default_navigation_timeout(settings.navigation_timeout_ms)
    return context


@pytest.hookimpl(wrapper=True)
def pytest_runtest_makereport(
    item: pytest.Item,
) -> Generator[None, pytest.TestReport, pytest.TestReport]:
    report = yield
    page = getattr(item, "funcargs", {}).get("page")
    if report.when == "call" and report.failed and isinstance(page, Page):
        attach_png("Screenshot on failure", page.screenshot(full_page=True))
    return report


@pytest.fixture
def ui_accounts() -> dict[UiRole, Account]:
    return get_settings().ui.accounts


@pytest.fixture
def login_page(page: Page) -> LoginPage:
    return LoginPage(page)


@pytest.fixture
def inventory_page(page: Page) -> InventoryPage:
    return InventoryPage(page)


@pytest.fixture
def cart_page(page: Page) -> CartPage:
    return CartPage(page)


@pytest.fixture
def checkout_information_page(page: Page) -> CheckoutInformationPage:
    return CheckoutInformationPage(page)


@pytest.fixture
def checkout_overview_page(page: Page) -> CheckoutOverviewPage:
    return CheckoutOverviewPage(page)


@pytest.fixture
def checkout_complete_page(page: Page) -> CheckoutCompletePage:
    return CheckoutCompletePage(page)


@pytest.fixture
def ui_actor(
    ui_accounts: dict[UiRole, Account], login_page: LoginPage, inventory_page: InventoryPage
) -> UiActor:
    return UiActor(UiRole.STANDARD, ui_accounts[UiRole.STANDARD], login_page, inventory_page)
