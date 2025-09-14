from __future__ import annotations

# Expose package version if available
try:
    from importlib.metadata import PackageNotFoundError, version

    try:
        __version__ = version("0xR35O1U7_Py")
    except PackageNotFoundError:
        __version__ = "0.0.0"
except Exception:  # pragma: no cover - optional
    __version__ = "0.0.0"

# Application package marker
