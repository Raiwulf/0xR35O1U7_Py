from __future__ import annotations

import os
import sys
from pathlib import Path

import pytest


# Ensure local src has priority
repo_src = Path(__file__).resolve().parents[1] / "src"
if str(repo_src) not in sys.path:
    sys.path.insert(0, str(repo_src))


def test_i18n_fallback_and_switch() -> None:
    from i18n.manager import I18n

    i18n = I18n(default_locale="en")
    assert i18n.t("app.title") == "0xR35O1U7_Py"
    # Unknown key falls back to key
    assert i18n.t("unknown.key") == "unknown.key"
    # Switching to unsupported raises
    with pytest.raises(ValueError):
        i18n.set_locale("xx")


def test_theme_toggle_switch() -> None:
    from ui.theme_manager import ThemeManager

    tm = ThemeManager(initial_mode="dark")
    assert tm.mode == "dark"
    new_mode = tm.toggle_dark_light()
    assert new_mode == "light"
    tm.set_mode("dark")
    assert tm.mode == "dark"


@pytest.mark.skipif(
    sys.platform.startswith("linux") and not os.environ.get("DISPLAY"),
    reason="No display",
)
def test_content_area_register_and_show() -> None:
    import customtkinter as ctk
    from ui.content_area import ContentArea
    from i18n.manager import I18n

    root = ctk.CTk()
    area = ContentArea(root, i18n=I18n())
    area.register_page("p1", lambda parent: ctk.CTkFrame(parent))
    area.register_page("p2", lambda parent: ctk.CTkFrame(parent))
    area.show("p1")
    # If no exception, basic switching works; assert geometry manager state
    assert "p1" in area._pages
    assert "p2" in area._pages
    root.destroy()


