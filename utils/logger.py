"""
Centralized logging setup for the framework.

Every test run writes to its own timestamped log file under /logs,
and also echoes to the console. Import get_logger(__name__) in any
module that needs to log something.
"""

import logging
import os
from datetime import datetime

LOG_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "logs")
os.makedirs(LOG_DIR, exist_ok=True)

_RUN_TIMESTAMP = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
_LOG_FILE = os.path.join(LOG_DIR, f"test_run_{_RUN_TIMESTAMP}.log")

_FORMAT = "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s"
_DATEFMT = "%Y-%m-%d %H:%M:%S"

_configured = False


def _configure_root_logger():
    global _configured
    if _configured:
        return
    root = logging.getLogger()
    root.setLevel(logging.DEBUG)

    file_handler = logging.FileHandler(_LOG_FILE, encoding="utf-8")
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(logging.Formatter(_FORMAT, _DATEFMT))

    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(logging.Formatter(_FORMAT, _DATEFMT))

    root.addHandler(file_handler)
    root.addHandler(console_handler)
    _configured = True

    logging.getLogger(__name__).info(f"Logging configured. Log file: {_LOG_FILE}")


def get_logger(name: str) -> logging.Logger:
    """Return a module-level logger that writes to the shared run log file."""
    _configure_root_logger()
    return logging.getLogger(name)


def current_log_file() -> str:
    """Path to the log file for this test run (useful for attaching to Allure)."""
    return _LOG_FILE
