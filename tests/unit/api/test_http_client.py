"""HttpClient contract: returns every response as is and never logs secrets."""

import logging
from http import HTTPStatus

import httpx
import pytest

from framework.api.http_client import HttpClient

pytestmark = pytest.mark.unit

BASE_URL = "https://api.example.test"
SECRET = "s3cr3t"


def _client_returning(status: HTTPStatus, body: dict[str, object]) -> HttpClient:
    transport = httpx.MockTransport(lambda _request: httpx.Response(status, json=body))
    return HttpClient(BASE_URL, timeout_s=1, transport=transport)


def test_error_status_is_returned_not_raised() -> None:
    with _client_returning(HTTPStatus.NOT_FOUND, {"message": "not_found"}) as client:
        response = client.get("/product/0")

    assert response.status_code == HTTPStatus.NOT_FOUND


def test_request_is_logged_without_secrets(caplog: pytest.LogCaptureFixture) -> None:
    caplog.set_level(logging.INFO, logger="framework")

    with _client_returning(HTTPStatus.OK, {"accessToken": SECRET}) as client:
        client.post("/auth/login", json={"password": SECRET})

    assert f"POST {BASE_URL}/auth/login -> 200" in caplog.text
    assert SECRET not in caplog.text


def test_cookies_are_not_carried_to_next_request() -> None:
    def set_cookie_then_echo(request: httpx.Request) -> httpx.Response:
        return httpx.Response(
            HTTPStatus.OK,
            headers={"Set-Cookie": "accessToken=abc; Path=/"},
            json={"cookie": request.headers.get("cookie")},
        )

    transport = httpx.MockTransport(set_cookie_then_echo)
    with HttpClient(BASE_URL, timeout_s=1, transport=transport) as client:
        client.post("/auth/login")
        response = client.get("/auth/me")

    assert response.json() == {"cookie": None}
