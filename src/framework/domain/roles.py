"""Personas that tests act as. Environment-independent: credentials live in config."""

from enum import StrEnum


class UiRole(StrEnum):
    """Personas available on saucedemo.com."""

    STANDARD = "standard"
    LOCKED_OUT = "locked_out"


class ApiRole(StrEnum):
    """Personas available on dummyjson.com."""

    CUSTOMER = "customer"
