from collections.abc import Iterator

import pytest

from framework.api.clients import AuthClient, CartsClient, ProductsClient
from framework.api.http_client import HttpClient
from framework.business import ApiActor
from framework.config import Account, get_settings
from framework.domain import ApiRole


@pytest.fixture(scope="session")
def http_client() -> Iterator[HttpClient]:
    settings = get_settings().api
    with HttpClient(str(settings.base_url), settings.request_timeout_s) as client:
        yield client


@pytest.fixture(scope="session")
def auth_client(http_client: HttpClient) -> AuthClient:
    return AuthClient(http_client)


@pytest.fixture(scope="session")
def products_client(http_client: HttpClient) -> ProductsClient:
    return ProductsClient(http_client)


@pytest.fixture(scope="session")
def carts_client(http_client: HttpClient) -> CartsClient:
    return CartsClient(http_client)


@pytest.fixture
def customer_account() -> Account:
    return get_settings().api.accounts[ApiRole.CUSTOMER]


@pytest.fixture
def api_actor(auth_client: AuthClient, customer_account: Account) -> ApiActor:
    return ApiActor(ApiRole.CUSTOMER, customer_account, auth_client)
