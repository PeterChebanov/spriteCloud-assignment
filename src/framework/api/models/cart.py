from datetime import datetime
from decimal import Decimal

from pydantic import Field, HttpUrl, PositiveInt

from framework.api.models.base import ApiModel


class CartItemRequest(ApiModel):
    id: PositiveInt
    quantity: PositiveInt


class CreateCartRequest(ApiModel):
    user_id: PositiveInt
    products: list[CartItemRequest] = Field(min_length=1)


class CartProductResponse(ApiModel):
    id: PositiveInt
    title: str
    price: Decimal = Field(gt=0)
    quantity: PositiveInt
    total: Decimal = Field(gt=0)
    discount_percentage: Decimal = Field(ge=0)
    thumbnail: HttpUrl
    # The API names this field differently per endpoint: "discountedPrice" in POST /carts/add,
    # "discountedTotal" in GET and DELETE /carts/{id}. Both are mapped, exactly one is present.
    discounted_price: Decimal | None = None
    discounted_total: Decimal | None = None


class CartResponse(ApiModel):
    id: PositiveInt
    user_id: PositiveInt
    products: list[CartProductResponse]
    total: Decimal
    discounted_total: Decimal
    total_products: PositiveInt
    total_quantity: PositiveInt


class DeletedCartResponse(CartResponse):
    is_deleted: bool
    deleted_on: datetime
