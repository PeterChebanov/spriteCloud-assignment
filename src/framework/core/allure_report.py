import json
from contextlib import AbstractContextManager
from enum import StrEnum
from typing import cast

import allure

ACTOR_ROLE_LABEL = "role"


def report_step(title: str) -> AbstractContextManager[None]:
    # allure.step is declared through overloads that editors' type checkers resolve
    # inconsistently; one explicit signature here keeps every caller type-safe.
    return cast(AbstractContextManager[None], allure.step(title))


def attach_json(name: str, payload: object) -> None:
    body = json.dumps(payload, indent=2, ensure_ascii=False, default=str)
    allure.attach(body, name=name, attachment_type=allure.attachment_type.JSON)


def attach_text(name: str, text: str) -> None:
    allure.attach(text, name=name, attachment_type=allure.attachment_type.TEXT)


def attach_png(name: str, image: bytes) -> None:
    allure.attach(image, name=name, attachment_type=allure.attachment_type.PNG)


def record_actor(role: StrEnum, username: str, email: str | None = None) -> None:
    allure.dynamic.label(ACTOR_ROLE_LABEL, role.value)
    allure.dynamic.parameter("Role", role.value, excluded=True)
    allure.dynamic.parameter("Username", username, excluded=True)
    if email is not None:
        allure.dynamic.parameter("Email", email, excluded=True)
