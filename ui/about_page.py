"""About page with scope and ethics statement."""

from __future__ import annotations

from PySide6.QtWidgets import QLabel, QVBoxLayout, QWidget


class AboutPage(QWidget):
    def __init__(self) -> None:
        super().__init__()
        self._build_ui()

    def _build_ui(self) -> None:
        layout = QVBoxLayout(self)
        layout.setContentsMargins(12, 12, 12, 12)

        title = QLabel("About Zazouim OSINT")
        title.setObjectName("sectionTitle")

        text = QLabel(
            "This tool is for educational, defensive, and consent-based local dataset analysis only. "
            "Do not use it for harassment, stalking, doxxing, illegal data processing, exposing private individuals, "
            "or unauthorized investigation. The app does not perform external lookup, scraping, or data enrichment."
        )
        text.setWordWrap(True)

        layout.addWidget(title)
        layout.addWidget(text)
        layout.addStretch(1)
