from __future__ import annotations

import runpy
import sys
from pathlib import Path

from watchfiles import run_process


def _run_app() -> None:
    # Execute the application module as a script

    # Ensure src is on sys.path when invoked as a module
    root = Path(__file__).resolve().parent
    if str(root) not in sys.path:
        sys.path.insert(0, str(root))

    runpy.run_module("app", run_name="__main__")


if __name__ == "__main__":
    # Watch the src directory for any changes
    src_dir = Path(__file__).resolve().parent
    run_process(str(src_dir), target=_run_app)
