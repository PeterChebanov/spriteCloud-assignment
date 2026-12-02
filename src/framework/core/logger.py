import logging

from framework.config.settings import LogLevel

FRAMEWORK_LOGGER = "framework"

# Third-party loggers that duplicate what our HttpClient already logs in a cleaner form.
NOISY_LOGGERS = ("httpx", "httpcore")


def configure_logging(level: LogLevel) -> None:
    logging.getLogger(FRAMEWORK_LOGGER).setLevel(level)
    for name in NOISY_LOGGERS:
        logging.getLogger(name).disabled = True
