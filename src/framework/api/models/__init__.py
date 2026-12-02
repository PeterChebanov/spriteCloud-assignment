"""Request and response models of dummyjson.com, grouped by API resource."""

from framework.api.models.auth import LoginRequest, LoginResponse, UserResponse
from framework.api.models.cart import (
    CartItemRequest,
    CartProductResponse,
    CartResponse,
    CreateCartRequest,
    DeletedCartResponse,
)
from framework.api.models.error import ErrorResponse
from framework.api.models.product import AvailabilityStatus, ProductResponse

__all__ = [
    "AvailabilityStatus",
    "CartItemRequest",
    "CartProductResponse",
    "CartResponse",
    "CreateCartRequest",
    "DeletedCartResponse",
    "ErrorResponse",
    "LoginRequest",
    "LoginResponse",
    "ProductResponse",
    "UserResponse",
]
