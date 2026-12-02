from http import HTTPStatus

import pytest

from framework.api.clients import ProductsClient
from framework.api.models import AvailabilityStatus, ErrorResponse, ProductResponse

pytestmark = pytest.mark.api

PRODUCT_ID = 1
EXPECTED_TITLE = "Essence Mascara Lash Princess"
EXPECTED_CATEGORY = "beauty"
EXPECTED_BRAND = "Essence"
UNKNOWN_PRODUCT_ID = 0


def test_product_details_match_the_catalog_entry(products_client: ProductsClient) -> None:
    response = products_client.get_product(PRODUCT_ID)

    assert response.status_code == HTTPStatus.OK
    product = ProductResponse.model_validate(response.json())
    assert product.id == PRODUCT_ID
    assert (product.title, product.category, product.brand) == (
        EXPECTED_TITLE,
        EXPECTED_CATEGORY,
        EXPECTED_BRAND,
    )
    assert (product.stock == 0) == (product.availability_status is AvailabilityStatus.OUT_OF_STOCK)
    assert product.meta.updated_at >= product.meta.created_at


@pytest.mark.negative
def test_unknown_product_is_not_found(products_client: ProductsClient) -> None:
    response = products_client.get_product(UNKNOWN_PRODUCT_ID)

    assert response.status_code == HTTPStatus.NOT_FOUND
    assert (
        response.json()
        == ErrorResponse(message=f"Product with id '{UNKNOWN_PRODUCT_ID}' not found").to_payload()
    )
