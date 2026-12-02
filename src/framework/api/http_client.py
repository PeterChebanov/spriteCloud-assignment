import logging
import time
from collections.abc import Mapping
from http import HTTPMethod
from types import TracebackType
from typing import Self

import allure
import httpx

from framework.core import attach_json, attach_text, mask_secrets

logger = logging.getLogger(__name__)

JsonBody = Mapping[str, object] | list[object]
QueryParams = Mapping[str, str | int]


class HttpClient:
    def __init__(
        self, base_url: str, timeout_s: float, transport: httpx.BaseTransport | None = None
    ) -> None:
        self._client = httpx.Client(base_url=base_url, timeout=timeout_s, transport=transport)

    def get(
        self,
        path: str,
        *,
        params: QueryParams | None = None,
        headers: Mapping[str, str] | None = None,
    ) -> httpx.Response:
        return self.request(HTTPMethod.GET, path, params=params, headers=headers)

    def post(
        self, path: str, *, json: JsonBody | None = None, headers: Mapping[str, str] | None = None
    ) -> httpx.Response:
        return self.request(HTTPMethod.POST, path, json=json, headers=headers)

    def delete(self, path: str, *, headers: Mapping[str, str] | None = None) -> httpx.Response:
        return self.request(HTTPMethod.DELETE, path, headers=headers)

    def request(
        self,
        method: HTTPMethod,
        path: str,
        *,
        json: JsonBody | None = None,
        params: QueryParams | None = None,
        headers: Mapping[str, str] | None = None,
    ) -> httpx.Response:
        with allure.step(f"{method} {path}"):
            request = self._client.build_request(
                method, path, json=json, params=params, headers=headers
            )
            _attach_request(request, json)
            started = time.perf_counter()
            response = self._client.send(request)
            duration_ms = (time.perf_counter() - started) * 1000
            self._client.cookies.clear()
            _attach_response(response)
            logger.info(
                "%s %s -> %s in %.0f ms", method, request.url, response.status_code, duration_ms
            )
            return response

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_value: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        self._client.close()


def _attach_request(request: httpx.Request, body: JsonBody | None) -> None:
    attach_json(
        "Request",
        {
            "method": request.method,
            "url": str(request.url),
            "headers": mask_secrets(dict(request.headers)),
            "body": mask_secrets(body),
        },
    )


def _attach_response(response: httpx.Response) -> None:
    try:
        body: object = response.json()
    except ValueError:
        attach_text("Response body", response.text)
        body = "<non-JSON body, see 'Response body'>"
    attach_json(
        "Response",
        {
            "status": response.status_code,
            "headers": mask_secrets(dict(response.headers)),
            "body": mask_secrets(body),
        },
    )
