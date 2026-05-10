"""Phone gate screen shown before profile unlock."""

from __future__ import annotations

from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QFrame,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QWidget,
)


class PhoneGateWidget(QWidget):
    scan_requested = Signal(str)

    WAITING_LINES = [
        "[LOCAL] Network disabled",
        "[SAFE] No external lookup",
        "[MODE] Khonsu",
        "[WAITING] Insert test number",
    ]

    def __init__(self) -> None:
        super().__init__()
        self._build_ui()
        self.set_status_lines(self.WAITING_LINES)

    def _build_ui(self) -> None:
        root = QVBoxLayout(self)
        root.setContentsMargins(60, 40, 60, 40)
        root.setSpacing(18)

        title = QLabel("ZAZOUIM OSINT")
        title.setObjectName("gateTitle")

        subtitle = QLabel("Neon Moon Terminal")
        subtitle.setObjectName("gateSubtitle")

        label = QLabel("Enter Target Number")
        label.setObjectName("gateLabel")

        self.input = QLineEdit()
        self.input.setPlaceholderText("628xxxxxxxxxx")
        self.input.returnPressed.connect(self._emit_scan)

        self.scan_btn = QPushButton("SCAN")
        self.scan_btn.clicked.connect(self._emit_scan)

        row = QHBoxLayout()
        row.addWidget(self.input, 1)
        row.addWidget(self.scan_btn)

        warning = QLabel("You can't hide from the moonlight")
        warning.setObjectName("gateWarning")

        terminal = QFrame()
        terminal.setObjectName("terminalFrame")
        term_layout = QVBoxLayout(terminal)
        term_layout.setContentsMargins(12, 12, 12, 12)
        self.status = QLabel()
        self.status.setObjectName("terminalText")
        self.status.setTextInteractionFlags(Qt.TextSelectableByMouse)
        self.status.setWordWrap(True)
        term_layout.addWidget(self.status)

        root.addStretch(1)
        root.addWidget(title)
        root.addWidget(subtitle)
        root.addSpacing(10)
        root.addWidget(label)
        root.addLayout(row)
        root.addWidget(warning)
        root.addWidget(terminal)
        root.addStretch(1)

    def _emit_scan(self) -> None:
        self.scan_requested.emit(self.input.text().strip())

    def set_status_lines(self, lines: list[str]) -> None:
        self.status.setText("\n".join(lines))

    def reset(self) -> None:
        self.input.clear()
        self.set_status_lines(self.WAITING_LINES)
