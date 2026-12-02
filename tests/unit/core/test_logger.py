import logging

import pytest

from framework.core.logger import NOISY_LOGGERS, configure_logging

pytestmark = pytest.mark.unit


@pytest.mark.parametrize("name", [*NOISY_LOGGERS, "httpcore.http11", "httpcore.connection"])
def test_http_library_debug_logs_are_silenced(name: str) -> None:
    configure_logging("DEBUG")

    assert not logging.getLogger(name).isEnabledFor(logging.DEBUG)
    assert logging.getLogger(name).isEnabledFor(logging.WARNING)
