from __future__ import annotations

import os
import sys
from pathlib import Path

import pytest

# Ensure local src has priority over any installed similarly named packages
repo_src = Path(__file__).resolve().parents[1] / "src"
if str(repo_src) not in sys.path:
    sys.path.insert(0, str(repo_src))


@pytest.mark.skipif(
    sys.platform.startswith("linux") and not os.environ.get("DISPLAY"),
    reason="No display",
)
def test_import_and_construct_main_window() -> None:
    # Avoid running mainloop; just ensure construction works
    from i18n.manager import I18n
    from ui.main_window import MainWindow
    from ui.theme_manager import ThemeManager

    i18n = I18n(default_locale="en")
    theme = ThemeManager(initial_mode="dark", color_theme="blue")
    win = MainWindow(i18n=i18n, theme_manager=theme)
    assert hasattr(win, "run")


