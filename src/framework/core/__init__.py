"""Core layer: cross-cutting infrastructure shared by API and UI (logging, secrets, reporting)."""

from framework.core.allure_report import (
    attach_json,
    attach_png,
    attach_text,
    record_actor,
    report_step,
)
from framework.core.logger import configure_logging
from framework.core.secret_masking import mask_secrets

__all__ = [
    "attach_json",
    "attach_png",
    "attach_text",
    "configure_logging",
    "mask_secrets",
    "record_actor",
    "report_step",
]
