import re

import pytest
from playwright.sync_api import expect
from pydantic import SecretStr

from framework.config import Account
from framework.domain import UiRole
from framework.ui.pages import LoginPage

pytestmark = pytest.mark.ui

WRONG_PASSWORD = SecretStr("wrong-password")
LOCKED_OUT_ERROR = "Epic sadface: Sorry, this user has been locked out."
CREDENTIALS_MISMATCH_ERROR = (
    "Epic sadface: Username and password do not match any user in this service"
)
# The inputs always carry "input_error"; a failed attempt adds the separate class "error".
INPUT_IN_ERROR_STATE = re.compile(r"(^|\s)error(\s|$)")


@pytest.mark.negative
def test_locked_out_user_cannot_log_in(
    login_page: LoginPage, ui_accounts: dict[UiRole, Account]
) -> None:
    account = ui_accounts[UiRole.LOCKED_OUT]
    login_page.open()

    login_page.log_in(account.username, account.password)

    expect(login_page.error_message).to_have_text(LOCKED_OUT_ERROR)
    expect(login_page.username_input).to_have_class(INPUT_IN_ERROR_STATE)
    expect(login_page.password_input).to_have_class(INPUT_IN_ERROR_STATE)
    expect(login_page.page).to_have_url(re.compile(f"{re.escape(LoginPage.PATH)}$"))


@pytest.mark.negative
def test_login_with_wrong_password_is_rejected(
    login_page: LoginPage, ui_accounts: dict[UiRole, Account]
) -> None:
    account = ui_accounts[UiRole.STANDARD]
    login_page.open()

    login_page.log_in(account.username, WRONG_PASSWORD)

    expect(login_page.error_message).to_have_text(CREDENTIALS_MISMATCH_ERROR)
    expect(login_page.username_input).to_have_class(INPUT_IN_ERROR_STATE)
    expect(login_page.password_input).to_have_class(INPUT_IN_ERROR_STATE)
    expect(login_page.page).to_have_url(re.compile(f"{re.escape(LoginPage.PATH)}$"))
