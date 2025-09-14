from __future__ import annotations

import logging
from datetime import datetime
from logging.handlers import TimedRotatingFileHandler
from pathlib import Path

DATE_FORMAT = "%Y-%m-%d_%H-%M-%S"
LINE_FORMAT = "[%(levelname)s] [%(asctime)s] : %(message)s"

__all__ = ["DATE_FORMAT", "LINE_FORMAT", "configure_logging"]


def configure_logging(
    logs_dir: Path | str | None = None,
    log_time: datetime | None = None,
    when: str = "midnight",
    interval: int = 1,
    backup_count: int = 14,
) -> tuple[Path, Path]:
    """Configure root logging with dual timed-rotating file handlers.

    Returns (verbose_current_path, errors_current_path).
    Rotates at given interval and keeps backup_count files.
    """
    base_dir = Path(logs_dir) if logs_dir is not None else (Path.cwd() / "logs")
    base_dir.mkdir(parents=True, exist_ok=True)

    # Use stable filenames; rotation will manage suffixes (e.g., .YYYY-MM-DD)
    timestamp = (log_time or datetime.now()).strftime(DATE_FORMAT)
    # Keep initial names for return/UX but handlers will write to stable names
    verbose_path = base_dir / f"{timestamp}_Verbose.log"
    errors_path = base_dir / f"{timestamp}_Errors.log"
    verbose_current = base_dir / "Verbose.log"
    errors_current = base_dir / "Errors.log"

    formatter = logging.Formatter(LINE_FORMAT, DATE_FORMAT)

    root = logging.getLogger()

    # Remove prior file handlers to avoid duplication on reloads
    for handler in list(root.handlers):
        if isinstance(handler, logging.FileHandler):
            root.removeHandler(handler)

    if root.level > logging.INFO:
        root.setLevel(logging.INFO)

    file_all = TimedRotatingFileHandler(
        verbose_current, when=when, interval=interval, backupCount=backup_count, encoding="utf-8"
    )
    file_all.setLevel(logging.INFO)
    file_all.setFormatter(formatter)

    file_err = TimedRotatingFileHandler(
        errors_current, when=when, interval=interval, backupCount=backup_count, encoding="utf-8"
    )
    file_err.setLevel(logging.ERROR)
    file_err.setFormatter(formatter)

    root.addHandler(file_all)
    root.addHandler(file_err)

    return verbose_path, errors_path
