import pytest

from framework.core.secret_masking import MASK, mask_secrets

pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    "key", ["password", "accessToken", "refresh_token", "Authorization", "set-cookie"]
)
def test_sensitive_key_is_masked(key: str) -> None:
    assert mask_secrets({key: "secret"}) == {key: MASK}


def test_nested_secrets_are_masked_and_other_values_kept() -> None:
    payload = {"user": {"username": "emilys", "password": "x"}, "items": [{"token": "y", "id": 1}]}

    assert mask_secrets(payload) == {
        "user": {"username": "emilys", "password": MASK},
        "items": [{"token": MASK, "id": 1}],
    }


def test_original_payload_is_not_modified() -> None:
    payload = {"password": "secret"}

    mask_secrets(payload)

    assert payload == {"password": "secret"}
