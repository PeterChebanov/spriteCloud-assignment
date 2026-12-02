"""Typed, environment-aware configuration.

Precedence (highest first): environment variables > .env file > profile TOML.
The profile is chosen by the TEST_ENV variable: environments/<TEST_ENV>.toml.

One profile per test environment (dev, qa, staging, ...). Adding an environment means
adding a TOML file, no code changes:  TEST_ENV=staging uv run pytest
"""

import os
from functools import lru_cache
from pathlib import Path
from typing import Literal

from dotenv import dotenv_values
from pydantic import BaseModel, ConfigDict, HttpUrl, PositiveFloat, PositiveInt, SecretStr
from pydantic_settings import (
    BaseSettings,
    PydanticBaseSettingsSource,
    SettingsConfigDict,
    TomlConfigSettingsSource,
)

from framework.domain import ApiRole, UiRole

PROJECT_ROOT = Path(__file__).resolve().parents[3]
ENV_FILE = PROJECT_ROOT / ".env"
ENVIRONMENTS_DIR = PROJECT_ROOT / "environments"
ENVIRONMENT_VARIABLE = "TEST_ENV"  # env var that picks the profile file
DEFAULT_ENVIRONMENT = "default"  # used when TEST_ENV is not set anywhere

LogLevel = Literal["DEBUG", "INFO", "WARNING", "ERROR"]


class _FrozenModel(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")


class Account(_FrozenModel):
    """Credentials of one persona in the current environment. Password is masked in reprs."""

    username: str
    password: SecretStr


class UiSettings(_FrozenModel):
    base_url: HttpUrl
    action_timeout_ms: PositiveInt  # clicks, fills, auto-waiting assertions
    navigation_timeout_ms: PositiveInt
    accounts: dict[UiRole, Account]


class ApiSettings(_FrozenModel):
    base_url: HttpUrl
    request_timeout_s: PositiveFloat
    accounts: dict[ApiRole, Account]


class LoggingSettings(_FrozenModel):
    level: LogLevel


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=ENV_FILE,
        env_nested_delimiter="__",
        extra="ignore",
        frozen=True,
    )

    environment: str
    ui: UiSettings
    api: ApiSettings
    logging: LoggingSettings

    # Hook called by pydantic-settings on Settings(); we never call it ourselves.
    # It receives the built-in value sources and returns the ones to use.
    # Order of the returned tuple = priority: for each field the first source that has
    # a value wins. Nested values are merged (e.g. username from TOML + password from env).
    # classmethod: it runs before the instance exists, it decides how to build it.
    @classmethod
    def settings_customise_sources(
        cls,
        settings_cls: type[BaseSettings],
        init_settings: PydanticBaseSettingsSource,  # Settings(field=...) arguments
        env_settings: PydanticBaseSettingsSource,  # process environment variables
        dotenv_settings: PydanticBaseSettingsSource,  # the .env file
        # Docker-style secret files: not used, but the parent signature requires the argument.
        file_secret_settings: PydanticBaseSettingsSource,  # noqa: ARG003 - unused source
    ) -> tuple[PydanticBaseSettingsSource, ...]:
        # Extra source with the lowest priority: non-secret defaults of the chosen environment.
        profile = TomlConfigSettingsSource(settings_cls, toml_file=_resolve_profile())
        return init_settings, env_settings, dotenv_settings, profile


def _resolve_profile() -> Path:
    """Return environments/<TEST_ENV>.toml, failing fast on an unknown name."""
    # Same precedence as for every other value: real env var first, then .env.
    name = (
        os.getenv(ENVIRONMENT_VARIABLE)
        or dotenv_values(ENV_FILE).get(ENVIRONMENT_VARIABLE)
        or DEFAULT_ENVIRONMENT
    )
    profile = ENVIRONMENTS_DIR / f"{name}.toml"
    if not profile.is_file():
        available = sorted(path.stem for path in ENVIRONMENTS_DIR.glob("*.toml"))
        msg = f"Unknown {ENVIRONMENT_VARIABLE}={name!r}. Available profiles: {available}"
        raise FileNotFoundError(msg)
    return profile


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Load settings once per process (each xdist worker loads its own copy)."""
    return Settings()
