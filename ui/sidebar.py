"""Sidebar navigation for unlocked dashboard pages."""

from __future__ import annotations

from PySide6.QtCore import Signal
from PySide6.QtWidgets import QButtonGroup, QPushButton, QVBoxLayout, QWidget


class Sidebar(QWidget):
    page_selected = Signal(str)
    lock_requested = Signal()

    def __init__(self) -> None:
        super().__init__()
        self._buttons: dict[str, QPushButton] = {}
        self._build_ui()

    def _build_ui(self) -> None:
        layout = QVBoxLayout(self)
        layout.setContentsMargins(12, 12, 12, 12)
        layout.setSpacing(8)

        self.group = QButtonGroup(self)
        self.group.setExclusive(True)

        for key in ["Dashboard", "Profile", "Tags", "Privacy", "About"]:
            btn = QPushButton(key)
            btn.setCheckable(True)
            btn.clicked.connect(lambda _=False, k=key: self.page_selected.emit(k.lower()))
            self.group.addButton(btn)
            self._buttons[key.lower()] = btn
            layout.addWidget(btn)

        layout.addStretch(1)

        lock_btn = QPushButton("Lock / New Scan")
        lock_btn.clicked.connect(self.lock_requested.emit)
        self._buttons["lock"] = lock_btn
        layout.addWidget(lock_btn)

        self.select_page("dashboard")

    def select_page(self, key: str) -> None:
        btn = self._buttons.get(key)
        if btn and btn.isCheckable():
            btn.setChecked(True)
