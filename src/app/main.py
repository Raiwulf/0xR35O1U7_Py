from __future__ import annotations

from app.config import AppConfig
from app.infrastructure.logging import configure_logging
from i18n.manager import I18n
from ui.font_manager import apply_global_font
from ui.main_window import MainWindow
from ui.theme_manager import ThemeManager


def main() -> None:
    configure_logging()

    cfg = AppConfig()
    theme_manager = ThemeManager(
        initial_mode=cfg.theme.initial_mode, color_theme=cfg.theme.color_theme
    )
    i18n = I18n(default_locale=cfg.default_locale)

    window = MainWindow(i18n=i18n, theme_manager=theme_manager)
    apply_global_font(window._root)
    window.run()


if __name__ == "__main__":
    main()
