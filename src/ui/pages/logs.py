from __future__ import annotations

import logging

import customtkinter as ctk

from app.infrastructure.logging import DATE_FORMAT, LINE_FORMAT
from i18n.manager import I18n


class _TextboxLogHandler(logging.Handler):
    def __init__(
        self,
        textbox: ctk.CTkTextbox,
        errors_only_var: ctk.BooleanVar,
        buffer: list[tuple[int, str]],
    ) -> None:
        super().__init__()
        self._textbox = textbox
        # Fixed format: [LogType] [DateTime] : message
        self._formatter = logging.Formatter(LINE_FORMAT, DATE_FORMAT)
        self._errors_only_var = errors_only_var
        self._buffer = buffer

    def emit(self, record: logging.LogRecord) -> None:
        try:
            message = self._formatter.format(record) + "\n"
        except Exception:  # pragma: no cover - guard formatter failures
            message = f"[{record.levelname}] [--] : {record.getMessage()}\n"
        # Ensure UI update happens on Tk main loop and keep a buffer of all logs
        self._textbox.after(0, self._append_message, record.levelno, message)

    def _append_text(self, message: str) -> None:
        try:
            self._textbox.configure(state="normal")
            self._textbox.insert("end", message)
            self._textbox.see("end")
        finally:
            self._textbox.configure(state="disabled")

    def _append_message(self, levelno: int, message: str) -> None:
        # Always buffer everything (verbose history)
        self._buffer.append((levelno, message))
        # Conditionally show based on toggle state
        if self._errors_only_var.get() and levelno < logging.ERROR:
            return
        self._append_text(message)


class LogsPage(ctk.CTkFrame):
    def __init__(self, parent: ctk.CTkBaseClass, i18n: I18n) -> None:
        super().__init__(parent)

        controls = ctk.CTkFrame(self, fg_color="transparent")
        controls.pack(fill="x", padx=16, pady=(8, 8))

        self._errors_only = ctk.BooleanVar(value=False)
        self._buffer: list[tuple[int, str]] = []

        errors_toggle = ctk.CTkCheckBox(
            controls,
            text=i18n.t("logs.errors_only"),
            variable=self._errors_only,
            command=self._refresh_display,
        )
        errors_toggle.pack(side="left")

        self._textbox = ctk.CTkTextbox(self, wrap="word")
        self._textbox.pack(fill="both", expand=True, padx=16, pady=(0, 16))
        self._textbox.configure(state="disabled")

        # Attach logging handler to root logger
        self._handler = _TextboxLogHandler(self._textbox, self._errors_only, self._buffer)
        self._handler.setLevel(logging.INFO)
        root_logger = logging.getLogger()
        root_logger.addHandler(self._handler)
        if root_logger.level > logging.INFO:
            root_logger.setLevel(logging.INFO)

        # Initial log line to show the page is active
        logging.getLogger(__name__).info(i18n.t("log.logs_page.initialized"))

    def _clear(self) -> None:
        try:
            self._textbox.configure(state="normal")
            self._textbox.delete("1.0", "end")
        finally:
            self._textbox.configure(state="disabled")

    def destroy(self) -> None:
        # Detach handler when page is destroyed
        logger = logging.getLogger()
        if self._handler in logger.handlers:
            logger.removeHandler(self._handler)
        super().destroy()

    def _refresh_display(self) -> None:
        # Re-render from buffer based on toggle
        self._clear()
        show_errors_only = self._errors_only.get()
        for levelno, message in self._buffer:
            if show_errors_only and levelno < logging.ERROR:
                continue
            self._append_text(message)

    def _append_text(self, message: str) -> None:
        try:
            self._textbox.configure(state="normal")
            self._textbox.insert("end", message)
            self._textbox.see("end")
        finally:
            self._textbox.configure(state="disabled")
