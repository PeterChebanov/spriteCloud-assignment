import re
from http import HTTPStatus

import pytest
from pydantic import SecretStr

from framework.api.clients import AuthClient
from framework.api.models import ErrorResponse, LoginRequest, LoginResponse, UserResponse
from framework.business import ApiActor
from framework.config import Account

pytestmark = pytest.mark.api

# Three base64url parts: header.payload.signature
JWT_PATTERN = re.compile(r"[\w-]+\.[\w-]+\.[\w-]+")
WRONG_PASSWORD = SecretStr("wrong-password")
INVALID_CREDENTIALS = "Invalid credentials"
ACCESS_TOKEN_REQUIRED = "Access Token is required"


def test_login_returns_tokens_for_the_account(
    auth_client: AuthClient, customer_account: Account
) -> None:
    response = auth_client.log_in(
        LoginRequest(username=customer_account.username, password=customer_account.password)
    )

    assert response.status_code == HTTPStatus.OK
    user = LoginResponse.model_validate(response.json())
    assert user.username == customer_account.username
    assert JWT_PATTERN.fullmatch(user.access_token.get_secret_value())
    assert JWT_PATTERN.fullmatch(user.refresh_token.get_secret_value())
    assert user.access_token != user.refresh_token


def test_access_token_identifies_the_logged_in_user(
    api_actor: ApiActor, auth_client: AuthClient
) -> None:
    logged_in_user = api_actor.log_in()

    response = auth_client.get_current_user(logged_in_user.access_token)

    assert response.status_code == HTTPStatus.OK
    current_user = UserResponse.model_validate(response.json())
    assert current_user.model_dump() == logged_in_user.model_dump(
        include=set(UserResponse.model_fields)
    )


@pytest.mark.negative
def test_login_with_wrong_password_is_rejected(
    auth_client: AuthClient, customer_account: Account
) -> None:
    response = auth_client.log_in(
        LoginRequest(username=customer_account.username, password=WRONG_PASSWORD)
    )

    assert response.status_code == HTTPStatus.BAD_REQUEST
    assert response.json() == ErrorResponse(message=INVALID_CREDENTIALS).to_payload()


@pytest.mark.negative
def test_current_user_requires_access_token(auth_client: AuthClient) -> None:
    response = auth_client.get_current_user(None)

    assert response.status_code == HTTPStatus.UNAUTHORIZED
    assert response.json() == ErrorResponse(message=ACCESS_TOKEN_REQUIRED).to_payload()
