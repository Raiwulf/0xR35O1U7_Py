from __future__ import annotations

import customtkinter as ctk

from i18n.manager import I18n
from ui.font_manager import make_font


class DashboardPage(ctk.CTkFrame):
    def __init__(self, parent: ctk.CTkBaseClass, i18n: I18n) -> None:
        super().__init__(parent)
        label = ctk.CTkLabel(
            self, text=i18n.t("content.dashboard"), font=make_font(size=18, weight="bold")
        )
        label.pack(padx=16, pady=16)


