"""Dashboard page with statistics and terminal log."""

from __future__ import annotations

from PySide6.QtWidgets import (
    QFrame,
    QGridLayout,
    QLabel,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)


class StatCard(QFrame):
    def __init__(self, title: str) -> None:
        super().__init__()
        self.setObjectName("statCard")
        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(4)

        self.title = QLabel(title)
        self.title.setObjectName("statTitle")
        self.value = QLabel("-")
        self.value.setObjectName("statValue")

        layout.addWidget(self.title)
        layout.addWidget(self.value)


class DashboardPage(QWidget):
    def __init__(self) -> None:
        super().__init__()
        self.cards: dict[str, StatCard] = {}
        self._build_ui()

    def _build_ui(self) -> None:
        layout = QVBoxLayout(self)
        layout.setContentsMargins(12, 12, 12, 12)
        layout.setSpacing(12)

        grid = QGridLayout()
        grid.setSpacing(10)

        labels = [
            "Total Records",
            "Total Tags",
            "Unique Tags",
            "Provider",
            "Location",
            "Photo Status",
            "Privacy Mode Status",
            "Match Status",
        ]

        for i, label in enumerate(labels):
            card = StatCard(label)
            key = label.lower().replace(" ", "_")
            self.cards[key] = card
            grid.addWidget(card, i // 4, i % 4)

        terminal_frame = QFrame()
        terminal_frame.setObjectName("terminalFrame")
        terminal_layout = QVBoxLayout(terminal_frame)
        terminal_layout.setContentsMargins(12, 12, 12, 12)

        term_title = QLabel("Dashboard Terminal Log")
        term_title.setObjectName("sectionTitle")
        self.terminal = QTextEdit()
        self.terminal.setReadOnly(True)
        self.terminal.setObjectName("terminalEditor")

        terminal_layout.addWidget(term_title)
        terminal_layout.addWidget(self.terminal)

        lore_frame = QFrame()
        lore_frame.setObjectName("contentCard")
        lore_layout = QVBoxLayout(lore_frame)
        lore_layout.setContentsMargins(12, 12, 12, 12)
        lore_title = QLabel("Zazouim Note")
        lore_title.setObjectName("sectionTitle")
        self.lore_label = QLabel(
            "You can’t run from the neon moon. Under Khonsu’s cold light, "
            "Zazouim does not chase — it only reveals what the local dummy dataset already contains."
        )
        self.lore_label.setWordWrap(True)
        lore_layout.addWidget(lore_title)
        lore_layout.addWidget(self.lore_label)

        layout.addLayout(grid)
        layout.addWidget(terminal_frame, 1)
        layout.addWidget(lore_frame)

    def update_dashboard(
        self,
        profile: dict,
        tags: list[str],
        photo_status: str,
        privacy_on: bool,
        match_ok: bool,
    ) -> None:
        values = {
            "total_records": "1",
            "total_tags": str(len(tags)),
            "unique_tags": str(len(set(tags))),
            "provider": profile.get("provider", "-"),
            "location": profile.get("location", "-"),
            "photo_status": photo_status,
            "privacy_mode_status": "ON" if privacy_on else "OFF",
            "match_status": "MATCHED" if match_ok else "NO MATCH",
        }

        for key, value in values.items():
            if key in self.cards:
                self.cards[key].value.setText(value)

        lines = [
            "[LOCAL] Dataset loaded",
            "[SAFE] Network disabled",
            f"[PRIVACY] Masking {'enabled' if privacy_on else 'disabled'}",
            "[MATCH] Phone matched local dummy record" if match_ok else "[MATCH] Pending match",
            "[ZAZOUIM] Neon moon active. Local shadows indexed. No network opened.",
        ]
        self.terminal.setPlainText("\n".join(lines))
