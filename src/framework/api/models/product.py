from datetime import datetime
from decimal import Decimal
from enum import StrEnum

from pydantic import Field, HttpUrl, NonNegativeInt, PositiveInt

from framework.api.models.base import ApiModel

MAX_RATING = 5
MAX_PERCENT = 100


class AvailabilityStatus(StrEnum):
    IN_STOCK = "In Stock"
    LOW_STOCK = "Low Stock"
    OUT_OF_STOCK = "Out of Stock"


class Dimensions(ApiModel):
    width: Decimal = Field(gt=0)
    height: Decimal = Field(gt=0)
    depth: Decimal = Field(gt=0)


class Review(ApiModel):
    rating: int = Field(ge=1, le=MAX_RATING)
    comment: str
    date: datetime
    reviewer_name: str
    reviewer_email: str


class ProductMeta(ApiModel):
    created_at: datetime
    updated_at: datetime
    barcode: str
    qr_code: HttpUrl


class ProductResponse(ApiModel):
    id: PositiveInt
    title: str
    description: str
    category: str
    price: Decimal = Field(gt=0)
    discount_percentage: Decimal = Field(ge=0, le=MAX_PERCENT)
    rating: Decimal = Field(ge=0, le=MAX_RATING)
    stock: NonNegativeInt
    tags: list[str]
    brand: str | None = None  # absent for unbranded products
    sku: str
    weight: Decimal = Field(gt=0)
    dimensions: Dimensions
    warranty_information: str
    shipping_information: str
    availability_status: AvailabilityStatus
    reviews: list[Review]
    return_policy: str
    minimum_order_quantity: PositiveInt
    meta: ProductMeta
    images: list[HttpUrl] = Field(min_length=1)
    thumbnail: HttpUrl
