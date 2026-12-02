"""One client per API resource. Clients only map methods to endpoints: they send models
and return raw responses, so tests can assert both happy and negative paths."""

from framework.api.clients.auth_client import AuthClient
from framework.api.clients.carts_client import CartsClient
from framework.api.clients.products_client import ProductsClient

__all__ = ["AuthClient", "CartsClient", "ProductsClient"]
