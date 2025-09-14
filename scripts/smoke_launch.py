from __future__ import annotations

import sys
from pathlib import Path


def main() -> None:
    # Ensure local source is on path
    repo_root = Path(__file__).resolve().parents[1]
    src_path = repo_root / "src"
    if str(src_path) not in sys.path:
        sys.path.insert(0, str(src_path))

    import customtkinter as ctk  # noqa: F401 - triggers Tk loading
    from app.config import AppConfig
    from i18n.manager import I18n
    from ui.font_manager import apply_global_font
    from ui.main_window import MainWindow
    from ui.theme_manager import ThemeManager

    cfg = AppConfig()
    theme_manager = ThemeManager(
        initial_mode=cfg.theme.initial_mode, color_theme=cfg.theme.color_theme
    )
    i18n = I18n(default_locale=cfg.default_locale)

    window = MainWindow(i18n=i18n, theme_manager=theme_manager)
    apply_global_font(window._root)
    window._root.after(3000, window._root.destroy)
    window.run()
    print("SMOKE_OK")


if __name__ == "__main__":
    main()


