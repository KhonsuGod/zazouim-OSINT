"""Privacy page controls and masked preview."""

from __future__ import annotations

from PySide6.QtCore import Signal
from PySide6.QtWidgets import (
    QCheckBox,
    QFrame,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)


class PrivacyPage(QWidget):
    privacy_toggled = Signal(bool)
    export_json_requested = Signal()
    export_txt_requested = Signal()
    copy_requested = Signal()

    def __init__(self) -> None:
        super().__init__()
        self._build_ui()

    def _build_ui(self) -> None:
        root = QVBoxLayout(self)
        root.setContentsMargins(12, 12, 12, 12)
        root.setSpacing(12)

        card = QFrame()
        card.setObjectName("contentCard")
        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(12, 12, 12, 12)
        card_layout.setSpacing(10)

        self.privacy_toggle = QCheckBox("Privacy Mode")
        self.privacy_toggle.setChecked(True)
        self.privacy_toggle.toggled.connect(self.privacy_toggled.emit)

        actions = QGridLayout()
        actions.setHorizontalSpacing(8)
        actions.setVerticalSpacing(8)

        btn_json = QPushButton("Export Masked JSON")
        btn_txt = QPushButton("Export Masked TXT Report")
        btn_copy = QPushButton("Copy Masked Profile Text")

        btn_json.setMinimumWidth(190)
        btn_txt.setMinimumWidth(190)
        btn_copy.setMinimumWidth(190)

        btn_json.clicked.connect(self.export_json_requested.emit)
        btn_txt.clicked.connect(self.export_txt_requested.emit)
        btn_copy.clicked.connect(self.copy_requested.emit)

        actions.addWidget(btn_json, 0, 0)
        actions.addWidget(btn_txt, 0, 1)
        actions.addWidget(btn_copy, 1, 0, 1, 2)

        warning = QLabel(
            "Privacy warning: Masked export is default. Keep consent and ethics first. "
            "This app is local-only and does not open network connections."
        )
        warning.setObjectName("warningText")
        warning.setWordWrap(True)

        self.preview = QTextEdit()
        self.preview.setReadOnly(True)
        self.preview.setObjectName("terminalEditor")

        card_layout.addWidget(self.privacy_toggle)
        card_layout.addLayout(actions)
        card_layout.addWidget(warning)
        card_layout.addWidget(QLabel("Masked Preview"))
        card_layout.addWidget(self.preview)

        root.addWidget(card, 1)

    def set_privacy_state(self, value: bool) -> None:
        self.privacy_toggle.blockSignals(True)
        self.privacy_toggle.setChecked(value)
        self.privacy_toggle.blockSignals(False)

    def update_preview(self, text: str) -> None:
        self.preview.setPlainText(text)
