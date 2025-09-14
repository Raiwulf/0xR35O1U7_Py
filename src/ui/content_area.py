"""Content area that manages page frames and switching."""

from __future__ import annotations

from collections.abc import Callable, Iterable

import customtkinter as ctk

from i18n.manager import I18n
from ui.font_manager import make_font


class ContentArea(ctk.CTkFrame):
    def __init__(
        self, parent: ctk.CTkBaseClass, i18n: I18n, page_keys: Iterable[str] | None = None
    ) -> None:
        super().__init__(parent)
        self._i18n = i18n
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)

        self._pages: dict[str, ctk.CTkFrame] = {}
        if page_keys:
            for key in page_keys:
                def make_builder(k: str) -> Callable[[ctk.CTkBaseClass], ctk.CTkFrame]:
                    return lambda parent: self._default_page(parent, k)
                self.register_page(key, make_builder(key))
            self.show(next(iter(page_keys)))

    def show(self, page_key: str) -> None:
        for key, frame in self._pages.items():
            if key == page_key:
                frame.tkraise()
                frame.grid()
            else:
                frame.grid_remove()

    def register_page(
        self, page_key: str, builder: Callable[[ctk.CTkBaseClass], ctk.CTkFrame]
    ) -> None:
        if page_key in self._pages:
            return
        frame = builder(self)
        frame.grid(row=0, column=0, sticky="nsew")
        self._pages[page_key] = frame

    def _default_page(self, parent: ctk.CTkBaseClass, key: str) -> ctk.CTkFrame:
        frame = ctk.CTkFrame(parent)
        label = ctk.CTkLabel(frame, text=self._i18n.t(key), font=make_font(size=18, weight="bold"))
        label.pack(padx=16, pady=16)
        return frame


