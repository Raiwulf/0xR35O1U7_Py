"""Application header/AppBar component.

Contains the app title and a dark/light `CTkSwitch`.
The parent provides a callback to handle theme changes.
"""

from __future__ import annotations

from collections.abc import Callable
from importlib.resources import files

import customtkinter as ctk
from PIL import Image

from i18n.manager import I18n
from ui.font_manager import make_font
from ui.theme_manager import ThemeManager


class AppBar(ctk.CTkFrame):
    """Header with title and theme switch."""

    def __init__(
        self,
        parent: ctk.CTkBaseClass,
        i18n: I18n,
        theme_manager: ThemeManager,
        on_theme_change: Callable[[str], None],
    ) -> None:
        super().__init__(parent)
        self._i18n = i18n
        self._theme_manager = theme_manager
        self._on_theme_change = on_theme_change

        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=0)

        self._title = ctk.CTkLabel(
            self,
            text=self._i18n.t("app.title"),
            font=make_font(size=20, weight="bold"),
        )
        self._title.grid(row=0, column=0, sticky="w", padx=8, pady=8)

        # Wrap theme icons in a pill container
        self._switch_container = ctk.CTkFrame(
            self,
            corner_radius=16,
            fg_color=("#e6e6e6", "#1e1e1e"),
        )
        self._switch_container.grid(row=0, column=1, sticky="e", padx=(0, 8), pady=6)
        self._switch_container.grid_columnconfigure(0, weight=0)

        # Mode icon to the right of the switch
        icon_size = 18
        icons_pkg = "app.assets.res.icons"
        # Placeholders in case packaged icons are unavailable (e.g., during dev/tests)
        light_img = Image.new("RGBA", (icon_size, icon_size), (240, 240, 240, 255))
        dark_img = Image.new("RGBA", (icon_size, icon_size), (40, 40, 40, 255))
        try:
            with files(icons_pkg).joinpath("light.png").open("rb") as fp:
                light_img = Image.open(fp).copy()
        except Exception:
            pass
        try:
            with files(icons_pkg).joinpath("dark.png").open("rb") as fp:
                dark_img = Image.open(fp).copy()
        except Exception:
            pass
        self._icon_light = ctk.CTkImage(
            light_image=light_img,
            dark_image=light_img,
            size=(icon_size, icon_size),
        )
        self._icon_dark = ctk.CTkImage(
            light_image=dark_img,
            dark_image=dark_img,
            size=(icon_size, icon_size),
        )
        # Single icon button toggling theme on click; image reflects current theme
        self._btn_theme = ctk.CTkButton(
            self._switch_container,
            text="",
            width=28,
            height=28,
            image=self._current_icon(),
            command=self._on_icon_toggle,
        )
        self._btn_theme.grid(row=0, column=0, sticky="e", padx=(10, 10), pady=6)

    def _mode_label_text(self) -> str:
        return "🌙" if self._theme_manager.mode == "dark" else "🔆"

    def _on_icon_toggle(self) -> None:
        mode = "light" if self._theme_manager.mode == "dark" else "dark"
        self._on_theme_change(mode)
        self._btn_theme.configure(image=self._current_icon())

    def set_mode(self, mode: str) -> None:
        """Sync switch state/label with provided mode."""
        self._btn_theme.configure(image=self._current_icon())

    def _current_icon(self) -> ctk.CTkImage:
        return self._icon_dark if self._theme_manager.mode == "dark" else self._icon_light


