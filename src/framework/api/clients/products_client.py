import httpx

from framework.api.http_client import HttpClient

PRODUCT_PATH = "/products/{product_id}"


class ProductsClient:
    def __init__(self, http: HttpClient) -> None:
        self._http = http

    def get_product(self, product_id: int) -> httpx.Response:
        return self._http.get(PRODUCT_PATH.format(product_id=product_id))
