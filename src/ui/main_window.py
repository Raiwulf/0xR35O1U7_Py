"""Main window for the 0xR35O1U7_Py application."""

from __future__ import annotations

import customtkinter as ctk

from app.config import load_window_geometry, save_window_geometry
from i18n.manager import I18n
from ui.appbar import AppBar
from ui.content_area import ContentArea
from ui.footer import Footer
from ui.navbar import NavBar
from ui.pages.contact import ContactPage
from ui.pages.dashboard import DashboardPage
from ui.pages.features import FeaturesPage
from ui.pages.logs import LogsPage
from ui.pages.settings import SettingsPage
from ui.theme_manager import ThemeManager


class MainWindow:
    """Top-level CTk window with header, collapsible sidebar, content, and footer."""

    def __init__(self, i18n: I18n, theme_manager: ThemeManager) -> None:
        self._i18n = i18n
        self._theme_manager = theme_manager
        self._sidebar_collapsed = False

        self._root = ctk.CTk()
        self._root.title(self._i18n.t("app.title"))
        # Apply stored geometry if available, else default
        geom = load_window_geometry()
        if geom:
            self._root.geometry(f"{geom['width']}x{geom['height']}+{geom['x']}+{geom['y']}")
        else:
            self._root.geometry("1000x700")
        self._root.minsize(800, 550)

        # Main container uses grid: rows = header, body, footer; body columns = sidebar, content
        self._main = ctk.CTkFrame(self._root)
        self._main.pack(fill="both", expand=True, padx=16, pady=16)

        self._main.grid_rowconfigure(0, weight=0)  # header
        self._main.grid_rowconfigure(1, weight=1)  # body
        self._main.grid_rowconfigure(2, weight=0)  # footer
        self._main.grid_columnconfigure(0, weight=1)

        # Header AppBar
        self._header = AppBar(
            self._main,
            i18n=self._i18n,
            theme_manager=self._theme_manager,
            on_theme_change=self._on_theme_change,
        )
        self._header.grid(row=0, column=0, sticky="nsew", padx=4, pady=(4, 8))

        # Body (sidebar + content)
        self._body = ctk.CTkFrame(self._main)
        self._body.grid(row=1, column=0, sticky="nsew", padx=4, pady=4)
        self._body.grid_rowconfigure(0, weight=1)
        self._body.grid_columnconfigure(0, weight=0)  # sidebar
        self._body.grid_columnconfigure(1, weight=1)  # content

        # Define navigation items: (nav text key, content key, icon)
        self._nav_items = [
            ("nav.dashboard", "content.dashboard", "📊"),
            ("nav.features", "content.features", "✨"),
            ("nav.contact", "content.contact", "✉"),
            ("nav.logs", "content.logs", "🧾"),
            ("nav.settings", "content.settings", "⚙"),
        ]

        # Sidebar NavBar component
        self._navbar = NavBar(
            self._body,
            i18n=self._i18n,
            nav_items=self._nav_items,
            on_navigate=self._show_content,
        )
        self._navbar.grid(row=0, column=0, sticky="nsew", padx=(0, 8), pady=0)

        # Content Area component
        self._content = ContentArea(self._body, i18n=self._i18n)
        self._content.grid(row=0, column=1, sticky="nsew")

        # Register pages (plugin-like)
        self._content.register_page(
            "content.dashboard", lambda parent: DashboardPage(parent, self._i18n)
        )
        self._content.register_page(
            "content.features", lambda parent: FeaturesPage(parent, self._i18n)
        )
        self._content.register_page(
            "content.contact", lambda parent: ContactPage(parent, self._i18n)
        )
        self._content.register_page("content.logs", lambda parent: LogsPage(parent, self._i18n))
        self._content.register_page(
            "content.settings", lambda parent: SettingsPage(parent, self._i18n)
        )
        self._content.show("content.dashboard")
        self._navbar.set_active("content.dashboard")

        # Footer component
        self._footer = Footer(self._main, i18n=self._i18n, theme_manager=self._theme_manager)
        self._footer.grid(row=2, column=0, sticky="nsew", padx=4, pady=(8, 4))

        # Center only when no stored position
        if not geom:
            self._center_window()

        # Save position/size on close
        self._root.protocol("WM_DELETE_WINDOW", self._on_close)

    def _on_theme_change(self, mode: str) -> None:
        self._theme_manager.set_mode(mode)
        self._header.set_mode(mode)
        self._footer.refresh()

    def _on_toggle_sidebar(self) -> None:
        self._navbar.toggle()
        self._sidebar_collapsed = not self._sidebar_collapsed

    def _show_content(self, content_key: str) -> None:
        """Show the requested content frame and hide the rest."""
        self._content.show(content_key)

    # The NavBar builds its own UI; no builders needed here

    def _center_window(self) -> None:
        self._root.update_idletasks()
        width = self._root.winfo_width()
        height = self._root.winfo_height()
        x = (self._root.winfo_screenwidth() // 2) - (width // 2)
        y = (self._root.winfo_screenheight() // 2) - (height // 2)
        self._root.geometry(f"{width}x{height}+{x}+{y}")

    def run(self) -> None:
        self._root.mainloop()

    def _on_close(self) -> None:
        try:
            self._root.update_idletasks()
            width = self._root.winfo_width()
            height = self._root.winfo_height()
            x = self._root.winfo_x()
            y = self._root.winfo_y()
            save_window_geometry(width, height, x, y)
        finally:
            self._root.destroy()


