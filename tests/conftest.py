import pytest

from framework.config import get_settings
from framework.core import configure_logging


def pytest_configure(config: pytest.Config) -> None:  # noqa: ARG001 - pytest hook signature
    configure_logging(get_settings().logging.level)
