"""Endpoints of the /carts resource."""

import httpx

from framework.api.http_client import HttpClient
from framework.api.models import CreateCartRequest

ADD_CART_PATH = "/carts/add"
CART_PATH = "/carts/{cart_id}"


class CartsClient:
    def __init__(self, http: HttpClient) -> None:
        self._http = http

    def add_cart(self, request: CreateCartRequest) -> httpx.Response:
        return self._http.post(ADD_CART_PATH, json=request.to_payload())

    def get_cart(self, cart_id: int) -> httpx.Response:
        return self._http.get(CART_PATH.format(cart_id=cart_id))

    def delete_cart(self, cart_id: int) -> httpx.Response:
        return self._http.delete(CART_PATH.format(cart_id=cart_id))
