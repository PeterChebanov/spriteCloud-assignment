from datetime import UTC, datetime, timedelta
from decimal import Decimal
from http import HTTPStatus

import pytest

from framework.api.clients import CartsClient, ProductsClient
from framework.api.models import (
    CartItemRequest,
    CartResponse,
    CreateCartRequest,
    DeletedCartResponse,
    ErrorResponse,
    ProductResponse,
)
from framework.business import ApiActor
from framework.domain import round_to_cents

pytestmark = pytest.mark.api

CART_ITEMS = (
    CartItemRequest(id=1, quantity=2),
    CartItemRequest(id=5, quantity=1),
    CartItemRequest(id=6, quantity=3),
)
# Writes are simulated by dummyjson: a new cart is not stored, so DELETE targets a seeded one.
EXISTING_CART_ID = 1
UNKNOWN_USER_ID = 99_999
# deletedOn comes from the server clock; the runner's clock may drift a little.
DELETED_ON_TOLERANCE = timedelta(minutes=5)


def test_cart_is_created_for_the_logged_in_user(
    api_actor: ApiActor, carts_client: CartsClient, products_client: ProductsClient
) -> None:
    user = api_actor.log_in()

    response = carts_client.add_cart(CreateCartRequest(user_id=user.id, products=list(CART_ITEMS)))

    assert response.status_code == HTTPStatus.CREATED
    cart = CartResponse.model_validate(response.json())
    assert cart.user_id == user.id
    assert cart.total_products == len(CART_ITEMS)
    assert cart.total_quantity == sum(item.quantity for item in CART_ITEMS)
    assert [(line.id, line.quantity) for line in cart.products] == [
        (item.id, item.quantity) for item in CART_ITEMS
    ]

    for line in cart.products:
        catalog_product = ProductResponse.model_validate(
            products_client.get_product(line.id).raise_for_status().json()
        )
        assert (line.title, line.price, line.discount_percentage) == (
            catalog_product.title,
            catalog_product.price,
            catalog_product.discount_percentage,
        )
        assert round_to_cents(line.total) == round_to_cents(line.price * line.quantity)

    assert round_to_cents(cart.total) == round_to_cents(
        sum((line.total for line in cart.products), Decimal(0))
    )
    discounted_prices = [line.discounted_price for line in cart.products]
    assert None not in discounted_prices
    assert round_to_cents(cart.discounted_total) == round_to_cents(
        sum((price for price in discounted_prices if price is not None), Decimal(0))
    )


def test_deleted_cart_is_returned_marked_as_deleted(carts_client: CartsClient) -> None:
    cart_before = CartResponse.model_validate(
        carts_client.get_cart(EXISTING_CART_ID).raise_for_status().json()
    )

    response = carts_client.delete_cart(EXISTING_CART_ID)

    assert response.status_code == HTTPStatus.OK
    deleted_cart = DeletedCartResponse.model_validate(response.json())
    assert deleted_cart.is_deleted
    assert abs(datetime.now(UTC) - deleted_cart.deleted_on) < DELETED_ON_TOLERANCE
    assert deleted_cart.model_dump(exclude={"is_deleted", "deleted_on"}) == cart_before.model_dump()


@pytest.mark.negative
def test_cart_for_unknown_user_is_rejected(carts_client: CartsClient) -> None:
    response = carts_client.add_cart(
        CreateCartRequest(user_id=UNKNOWN_USER_ID, products=list(CART_ITEMS))
    )

    assert response.status_code == HTTPStatus.NOT_FOUND
    assert (
        response.json()
        == ErrorResponse(message=f"User with id '{UNKNOWN_USER_ID}' not found").to_payload()
    )
