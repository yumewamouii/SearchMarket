from __future__ import annotations

import logging
import socket
from pathlib import Path
from typing import Optional

LOG_FILE = Path(__file__).resolve().parents[2] / "logs" / "searchmarket.log"


class _ContextFilter(logging.Filter):
    def __init__(self, app_name: str) -> None:
        super().__init__()
        self._app_name = app_name
        self._host = socket.gethostname()

    def filter(self, record: logging.LogRecord) -> bool:  # pragma: no cover - logging internals
        record.app_name = self._app_name
        record.host = self._host
        return True


def configure_logger(app_name: str, level: int = logging.INFO) -> logging.Logger:
    logger = logging.getLogger(app_name)
    if logger.handlers:
        return logger
    LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
    formatter = logging.Formatter("%(asctime)s | %(levelname)s | %(app_name)s | %(host)s | %(message)s")
    file_handler = logging.FileHandler(LOG_FILE, encoding="utf-8")
    stream_handler = logging.StreamHandler()
    for handler in (file_handler, stream_handler):
        handler.setFormatter(formatter)
        handler.addFilter(_ContextFilter(app_name))
    logger.setLevel(level)
    logger.addHandler(file_handler)
    logger.addHandler(stream_handler)
    logger.propagate = False
    return logger


__all__ = ("configure_logger", "LOG_FILE")
