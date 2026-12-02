import pytest
from pydantic import SecretStr

from framework.api.models import CartItemRequest, CreateCartRequest, LoginRequest

PASSWORD = "s3cr3t"

pytestmark = pytest.mark.unit


def test_payload_uses_api_field_names_and_omits_unset_fields() -> None:
    request = CreateCartRequest(user_id=1, products=[CartItemRequest(id=2, quantity=3)])

    assert request.to_payload() == {"userId": 1, "products": [{"id": 2, "quantity": 3}]}


def test_password_is_sent_in_payload_but_hidden_in_repr() -> None:
    request = LoginRequest(username="emilys", password=SecretStr(PASSWORD))

    assert request.to_payload() == {"username": "emilys", "password": PASSWORD}
    assert PASSWORD not in repr(request)
