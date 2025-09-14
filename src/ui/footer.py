"""Footer/status bar component."""

from __future__ import annotations

import customtkinter as ctk

from i18n.manager import I18n
from ui.theme_manager import ThemeManager


class Footer(ctk.CTkFrame):
    def __init__(self, parent: ctk.CTkBaseClass, i18n: I18n, theme_manager: ThemeManager) -> None:
        # Fixed slim height so footer is one text-line tall with slight padding
        super().__init__(parent, height=32)
        self.grid_propagate(False)
        self._i18n = i18n
        self._theme_manager = theme_manager

        self.grid_columnconfigure(0, weight=1)

    def refresh(self) -> None:
        pass


