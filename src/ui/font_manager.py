"""Font management helpers.

Applies a global font family across the application. If Comfortaa font files
are present under the packaged resources `app.assets.fonts`, they will be
registered on Windows for the current process; otherwise, the system's
installed fonts are used.
"""

from __future__ import annotations

import ctypes
import sys
import tkinter.font as tkfont
from pathlib import Path
from importlib.resources import as_file, files
from typing import cast

import customtkinter as ctk

DEFAULT_FONT_FAMILY = "Comfortaa"
GLOBAL_FONT_FAMILY = DEFAULT_FONT_FAMILY


def _register_windows_font(ttf_path: Path | str) -> bool:
    try:
        FR_PRIVATE = 0x10
        added = cast(int, ctypes.windll.gdi32.AddFontResourceExW(str(ttf_path), FR_PRIVATE, 0))
        return added > 0
    except Exception:
        return False


def try_register_local_fonts() -> None:
    try:
        font_pkg = "app.assets.fonts"
        traversable = files(font_pkg)
    except Exception:
        return

    for entry in traversable.iterdir():
        try:
            name = entry.name
        except Exception:
            continue
        if not name.lower().endswith(".ttf") or not name.startswith("Comfortaa"):
            continue
        # On Windows, dynamically register the font for the current process.
        if sys.platform.startswith("win"):
            try:
                with as_file(entry) as ttf_path:
                    _register_windows_font(ttf_path)
            except Exception:
                continue
        # On macOS/Linux we skip dynamic registration and rely on system install


def _resolve_font_family(preferred: str) -> str:
    """Resolve a usable font family, falling back to common platform fonts."""
    try:
        # After a root exists, families() is available
        available = set(f.strip() for f in tkfont.families())
    except Exception:
        # If Tk is not fully initialized, just return preferred
        return preferred

    if preferred in available:
        return preferred

    if sys.platform.startswith("win"):
        for cand in ("Segoe UI", "Arial", "Calibri", "Tahoma"):
            if cand in available:
                return cand
    elif sys.platform == "darwin":
        for cand in ("SF Pro Text", "Helvetica Neue", "Helvetica", "Arial"):
            if cand in available:
                return cand
    else:
        for cand in ("DejaVu Sans", "Ubuntu", "Cantarell", "Noto Sans", "Liberation Sans"):
            if cand in available:
                return cand
    # Last resort: first available family
    try:
        return next(iter(available))
    except Exception:
        return preferred


def apply_global_font(root: ctk.CTk, family: str = DEFAULT_FONT_FAMILY) -> None:
    """Apply the given font family to Tk named fonts for a global effect."""
    try_register_local_fonts()

    # Ensure font registry is populated before querying families
    try:
        root.update_idletasks()
    except Exception:
        pass

    chosen_family = _resolve_font_family(family)

    named_fonts = [
        "TkDefaultFont",
        "TkTextFont",
        "TkFixedFont",
        "TkMenuFont",
        "TkHeadingFont",
        "TkCaptionFont",
        "TkSmallCaptionFont",
        "TkIconFont",
        "TkTooltipFont",
    ]
    for name in named_fonts:
        try:
            f = tkfont.nametofont(name)
            f.configure(family=chosen_family)
        except Exception:
            pass

    # Provide a convenience marker for custom widgets
    global GLOBAL_FONT_FAMILY
    GLOBAL_FONT_FAMILY = chosen_family
    root._global_default_font_family = chosen_family


def make_font(size: int = 13, weight: str | None = None) -> ctk.CTkFont:
    """Create a CTkFont using the globally configured family."""
    family = GLOBAL_FONT_FAMILY
    return ctk.CTkFont(family=family, size=size, weight=weight)


