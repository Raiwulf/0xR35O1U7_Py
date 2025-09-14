## 0xR35O1U7_Py

A clean, modern CustomTkinter starter with a modular UI, i18n, and sensible tooling.

### Features
- App shell with header, collapsible sidebar, content area, and footer
- Theme manager (light/dark) and global font application
- i18n manager with string keys
- Logging to files (errors and verbose)
- PDM scripts for dev, lint, and type-check

### Requirements
- Python 3.10–3.13
- PDM (optional) or pip

### Quick start
```bash
# Using PDM
pdm install
pdm run start

# Or using Python directly
python -m app
```

On Windows, a GUI shortcut is provided when installed as a package:
```bash
0xr35o1u7
```

### Development
```bash
pdm run dev       # auto-reload
pdm run lint      # Ruff
pdm run typecheck # mypy
pre-commit install  # optional: enable git hooks
```

### Packaging assets
Static assets (fonts/icons) are packaged under `app.assets`. Access them via `importlib.resources`:
```python
from importlib.resources import files
font_path = files("app.assets.fonts").joinpath("Comfortaa-Regular.ttf")
```

### Add a new page
1. Create a file under `ui/pages/your_page.py` implementing a `CTkFrame` subclass, e.g. `YourPage`.
2. Register it in `ui/main_window.py`:
   ```python
   self._content.register_page("content.your_page", lambda p: YourPage(p, self._i18n))
   self._nav_items.append(("nav.your_page", "content.your_page", "🧩"))
   ```
3. Add strings in `i18n/manager.py` for `nav.your_page` and `content.your_page`.
4. Optionally write a smoke test in `tests/` to construct your page without entering the mainloop.

### License
MIT — see LICENSE.


