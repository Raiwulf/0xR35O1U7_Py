"""Navigation sidebar component with collapse/expand and icon/text buttons."""

from __future__ import annotations

from collections.abc import Callable, Iterable

import customtkinter as ctk

from i18n.manager import I18n

NavItem = tuple[str, str, str]  # (nav text key, content key, icon)


class NavBar(ctk.CTkFrame):
    """Sidebar with collapse/expand and navigation buttons."""

    def __init__(
        self,
        parent: ctk.CTkBaseClass,
        i18n: I18n,
        nav_items: Iterable[NavItem],
        on_navigate: Callable[[str], None],
    ) -> None:
        super().__init__(
            parent,
            width=112,
            corner_radius=8,
            border_width=2,
            border_color=("#5b5b5b", "#2b2b2b"),
            fg_color=("gray88", "gray15"),
        )
        self._i18n = i18n
        self._on_navigate = on_navigate
        self._nav_items = list(nav_items)
        self._collapsed = False

        # Make the root row stretch so the navbar fills from appbar to footer
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)
        # Colors for active state
        self._active_border = ("#3b8ed0", "#1f6aa5")

        # Build expanded and collapsed containers
        self._expanded = ctk.CTkFrame(self)
        self._expanded.grid(row=0, column=0, sticky="nsew")
        self._expanded.grid_columnconfigure(0, weight=1)
        self._expanded.grid_rowconfigure(1, weight=0)  # nav group
        self._expanded.grid_rowconfigure(2, weight=0)  # collapse button
        self._expanded.grid_rowconfigure(98, weight=1)  # spacer before bottom section

        self._collapsed_bar = ctk.CTkFrame(self, width=48)
        self._collapsed_bar.grid_rowconfigure(0, weight=0)
        self._collapsed_bar.grid_rowconfigure(99, weight=1)
        self._collapsed_bar.grid_columnconfigure(0, weight=1)
        # Collapsed nav group (icons + expand button at top)
        self._collapsed_group = ctk.CTkFrame(self._collapsed_bar, fg_color="transparent")
        self._collapsed_group.grid(row=0, column=0, sticky="nw")
        self._collapsed_bar.grid_remove()

        # Collapsed bar expand button (positioned after nav icons; created later)
        self._expand_btn = None

        # Nav group (all except settings)
        self._nav_group = ctk.CTkFrame(self._expanded, fg_color="transparent")
        self._nav_group.grid(row=0, column=0, sticky="ew")

        # Nav buttons
        self._expanded_buttons: list[ctk.CTkButton] = []
        self._collapsed_buttons: list[ctk.CTkButton] = []
        self._expanded_by_key: dict[str, ctk.CTkButton] = {}
        self._collapsed_by_key: dict[str, ctk.CTkButton] = {}
        self._current_key: str | None = None

        # All except settings at the top
        top_items = [(k, c, i) for (k, c, i) in self._nav_items if k != "nav.settings"]
        bottom_item = next(
            ((k, c, i) for (k, c, i) in self._nav_items if k == "nav.settings"), None
        )

        exp_row = 0
        col_row = 1  # keep 0 for expand button so it stays visible
        for exp_row, (nav_key, content_key, icon) in enumerate(top_items):
            b1 = ctk.CTkButton(
                self._nav_group,
                text=f"{icon}  {self._i18n.t(nav_key)}",
                width=98,
                height=36,
                anchor="w",
                command=lambda ck=content_key: self._handle_nav(ck),
            )
            b1.grid(row=exp_row, column=0, sticky="ew", padx=8, pady=4)
            self._expanded_buttons.append(b1)
            self._expanded_by_key[content_key] = b1

            b2 = ctk.CTkButton(
                self._collapsed_group,
                text=icon,
                width=36,
                height=36,
                command=lambda ck=content_key: self._handle_nav(ck),
            )
            b2.grid(row=col_row, column=0, sticky="w", padx=8, pady=4)
            self._collapsed_buttons.append(b2)
            self._collapsed_by_key[content_key] = b2
            col_row += 1

        # Now place the expand button directly after the collapsed icons
        self._expand_btn = ctk.CTkButton(
            self._collapsed_group, text=">", width=28, height=28, command=self.toggle
        )
        self._expand_btn.grid(row=col_row, column=0, sticky="w", padx=8, pady=(8, 12))

        # Collapse button sits right after the nav group
        self._collapse_btn = ctk.CTkButton(
            self._expanded, text="<", width=28, height=28, command=self.toggle
        )
        self._collapse_btn.grid(row=1, column=0, sticky="w", padx=8, pady=(8, 12))

        # Spacer pushes settings to bottom in expanded view
        spacer = ctk.CTkLabel(self._expanded, text="")
        spacer.grid(row=98, column=0, sticky="ns")

        # Settings at bottom
        if bottom_item:
            nav_key, content_key, icon = bottom_item
            b1 = ctk.CTkButton(
                self._expanded,
                text=f"{icon}  {self._i18n.t(nav_key)}",
                width=98,
                height=36,
                anchor="w",
                command=lambda ck=content_key: self._handle_nav(ck),
            )
            b1.grid(row=99, column=0, sticky="ew", padx=8, pady=8)
            self._expanded_buttons.append(b1)
            self._expanded_by_key[content_key] = b1

            b2 = ctk.CTkButton(
                self._collapsed_bar,
                text=icon,
                width=36,
                height=36,
                command=lambda ck=content_key: self._handle_nav(ck),
            )
            b2.grid(row=99, column=0, sticky="s", padx=8, pady=8)
            self._collapsed_buttons.append(b2)
            self._collapsed_by_key[content_key] = b2

    def _handle_nav(self, content_key: str) -> None:
        self.set_active(content_key)
        self._on_navigate(content_key)

    def set_active(self, content_key: str) -> None:
        self._current_key = content_key
        # reset
        for btn in self._expanded_buttons:
            btn.configure(border_width=0)
        for btn in self._collapsed_buttons:
            btn.configure(border_width=0)
        # highlight active
        if content_key in self._expanded_by_key:
            self._expanded_by_key[content_key].configure(
                border_width=2, border_color=self._active_border
            )
        if content_key in self._collapsed_by_key:
            self._collapsed_by_key[content_key].configure(
                border_width=2, border_color=self._active_border
            )

    def toggle(self) -> None:
        if self._collapsed:
            self._collapsed_bar.grid_remove()
            self._expanded.grid(row=0, column=0, sticky="nsew")
            self._collapsed = False
        else:
            self._expanded.grid_remove()
            self._collapsed_bar.grid(row=0, column=0, sticky="nsew")
            self._collapsed = True


