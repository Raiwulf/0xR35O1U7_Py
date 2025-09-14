"""UI package exports for 0xR35O1U7_Py."""

from ui.appbar import AppBar
from ui.content_area import ContentArea
from ui.font_manager import apply_global_font, make_font
from ui.footer import Footer
from ui.main_window import MainWindow
from ui.navbar import NavBar
from ui.pages.contact import ContactPage
from ui.pages.dashboard import DashboardPage
from ui.pages.features import FeaturesPage
from ui.pages.settings import SettingsPage
from ui.theme_manager import ThemeManager

__all__ = [
    "AppBar",
    "ContactPage",
    "ContentArea",
    "DashboardPage",
    "FeaturesPage",
    "Footer",
    "MainWindow",
    "NavBar",
    "SettingsPage",
    "ThemeManager",
    "apply_global_font",
    "make_font",
]


