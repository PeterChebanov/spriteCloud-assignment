import httpx
from pydantic import SecretStr

from framework.api.http_client import HttpClient
from framework.api.models import LoginRequest

LOGIN_PATH = "/auth/login"
CURRENT_USER_PATH = "/auth/me"


class AuthClient:
    def __init__(self, http: HttpClient) -> None:
        self._http = http

    def log_in(self, request: LoginRequest) -> httpx.Response:
        return self._http.post(LOGIN_PATH, json=request.to_payload())

    def get_current_user(self, access_token: SecretStr | None) -> httpx.Response:
        headers = (
            {"Authorization": f"Bearer {access_token.get_secret_value()}"}
            if access_token is not None
            else None
        )
        return self._http.get(CURRENT_USER_PATH, headers=headers)
