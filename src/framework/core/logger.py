import logging

from framework.config.settings import LogLevel

FRAMEWORK_LOGGER = "framework"

# Third-party loggers that duplicate what our HttpClient already logs in a cleaner form.
# Their DEBUG records contain raw headers (tokens in Set-Cookie), so only warnings pass.
NOISY_LOGGERS = ("httpx", "httpcore")


def configure_logging(level: LogLevel) -> None:
    logging.getLogger(FRAMEWORK_LOGGER).setLevel(level)
    for name in NOISY_LOGGERS:
        # A level is inherited by child loggers (httpcore.http11); "disabled" is not.
        logging.getLogger(name).setLevel(logging.WARNING)
