import json
from enum import StrEnum

import allure

ACTOR_ROLE_LABEL = "role"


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
