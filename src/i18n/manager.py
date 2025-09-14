"""Simple localization manager.

MVP: English-only strings, but structured to support multiple locales later.
"""

from __future__ import annotations

from dataclasses import dataclass

Strings = dict[str, str]


@dataclass
class I18n:
    """Minimal i18n manager for mapping message keys to strings."""

    default_locale: str = "en"

    def __post_init__(self) -> None:
        self._bundles: dict[str, Strings] = {
            "en": {
                "app.title": "0xR35O1U7_Py",
                "app.subtitle": "CustomTkinter UI template",
                "app.welcome": "Welcome!",
                "action.toggle_theme": "Toggle Theme",
                "action.quit": "Quit",
                "status.mode.dark": "Dark Mode",
                "status.mode.light": "Light Mode",
                "sidebar.toggle.show": "Show Sidebar",
                "sidebar.toggle.hide": "Hide Sidebar",
                "sidebar.nav": "Navigation",
                "sidebar.filters": "Filters",
                "nav.dashboard": "Dashboard",
                "nav.features": "Features",
                "nav.contact": "Contact",
                "nav.settings": "Settings",
                "nav.logs": "Logs",
                "content.dashboard": "Dashboard",
                "content.features": "Features",
                "content.contact": "Contact",
                "content.settings": "Settings",
                "content.logs": "Logs",
                "logs.clear": "Clear",
                "logs.errors_only": "Errors only",
                "log.app.starting": "Application starting",
                "log.logs_page.initialized": "Logs page initialized",
            }
        }
        self._locale = self.default_locale

    @property
    def locale(self) -> str:
        return self._locale

    def set_locale(self, locale: str) -> None:
        if locale not in self._bundles:
            raise ValueError(f"Unsupported locale: {locale}")
        self._locale = locale

    def t(self, key: str) -> str:
        bundle = self._bundles.get(self._locale, {})
        if key in bundle:
            return bundle[key]
        # Fallback to English
        return self._bundles["en"].get(key, key)


