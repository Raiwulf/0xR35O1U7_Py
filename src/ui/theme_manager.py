"""Theme management utilities for CustomTkinter.

Provides a central place to control appearance mode and color theme,
with a method for toggling between dark and light modes.
"""

from __future__ import annotations

import customtkinter as ctk


class ThemeManager:
    """Manage CTk appearance and theme across the application."""

    def __init__(self, initial_mode: str = "dark", color_theme: str = "blue") -> None:
        self._mode = initial_mode  # "dark" | "light" | "system"
        self._color_theme = color_theme
        ctk.set_default_color_theme(self._color_theme)
        ctk.set_appearance_mode(self._mode)

    @property
    def mode(self) -> str:
        return self._mode

    def set_mode(self, mode: str) -> None:
        if mode not in {"dark", "light", "system"}:
            raise ValueError("mode must be one of: 'dark', 'light', 'system'")
        self._mode = mode
        ctk.set_appearance_mode(self._mode)

    def toggle_dark_light(self) -> str:
        """Toggle between dark and light; return the new mode."""
        self._mode = "light" if self._mode == "dark" else "dark"
        ctk.set_appearance_mode(self._mode)
        return self._mode


