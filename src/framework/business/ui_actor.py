from framework.config import Account
from framework.core import record_actor
from framework.domain import UiRole
from framework.ui.pages import InventoryPage, LoginPage


class UiActor:
    def __init__(
        self, role: UiRole, account: Account, login_page: LoginPage, inventory_page: InventoryPage
    ) -> None:
        self._role = role
        self._account = account
        self._login_page = login_page
        self._inventory_page = inventory_page

    def log_in(self) -> None:
        self._login_page.open()
        self._login_page.log_in(self._account.username, self._account.password)
        self._inventory_page.wait_until_loaded()
        record_actor(self._role, self._account.username)
