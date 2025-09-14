from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import TypedDict

from platformdirs import user_config_dir


@dataclass(frozen=True)
class ThemeConfig:
    initial_mode: str = "dark"
    color_theme: str = "blue"


@dataclass(frozen=True)
class AppConfig:
    theme: ThemeConfig = ThemeConfig()
    default_locale: str = "en"


class WindowGeometry(TypedDict):
    width: int
    height: int
    x: int
    y: int


def _config_dir() -> Path:
    return Path(user_config_dir("0xR35O1U7_Py", "Cigi"))


def _config_file() -> Path:
    return _config_dir() / "window.json"


def load_window_geometry() -> WindowGeometry | None:
    try:
        path = _config_file()
        if not path.exists():
            return None
        data = json.loads(path.read_text(encoding="utf-8"))
        w = int(data.get("width", 0))
        h = int(data.get("height", 0))
        x = int(data.get("x", 0))
        y = int(data.get("y", 0))
        if w > 0 and h > 0:
            return {"width": w, "height": h, "x": x, "y": y}
    except Exception:
        return None
    return None


def save_window_geometry(width: int, height: int, x: int, y: int) -> None:
    try:
        _config_dir().mkdir(parents=True, exist_ok=True)
        payload: WindowGeometry = {"width": width, "height": height, "x": x, "y": y}
        content = json.dumps(payload, ensure_ascii=False, indent=2)
        _config_file().write_text(content, encoding="utf-8")
    except Exception:
        # Best-effort; ignore persistence errors
        return
