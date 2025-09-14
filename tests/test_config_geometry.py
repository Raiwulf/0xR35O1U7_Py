from __future__ import annotations

from pathlib import Path


def test_geometry_roundtrip_tmpdir(tmp_path: Path) -> None:
    import builtins
    from app.config import load_window_geometry, save_window_geometry, _config_dir

    # Monkeypatch _config_dir to use tmp
    orig = _config_dir

    def _tmp_config_dir() -> Path:  # type: ignore
        return tmp_path

    import app.config as cfg

    cfg._config_dir = _tmp_config_dir  # type: ignore

    try:
        assert load_window_geometry() is None
        save_window_geometry(800, 600, 10, 20)
        geom = load_window_geometry()
        assert geom is not None
        assert geom["width"] == 800
        assert geom["height"] == 600
        assert geom["x"] == 10
        assert geom["y"] == 20
    finally:
        cfg._config_dir = orig  # type: ignore


