from framework.api.clients import AuthClient
from framework.api.models import LoginRequest, LoginResponse
from framework.config import Account
from framework.core import record_actor
from framework.domain import ApiRole


class ApiActor:
    def __init__(self, role: ApiRole, account: Account, auth: AuthClient) -> None:
        self._role = role
        self._account = account
        self._auth = auth

    def log_in(self) -> LoginResponse:
        response = self._auth.log_in(
            LoginRequest(username=self._account.username, password=self._account.password)
        )
        response.raise_for_status()
        user = LoginResponse.model_validate(response.json())
        record_actor(self._role, user.username, user.email)
        return user
