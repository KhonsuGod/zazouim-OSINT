"""Tags page: search, badges, categories, and frequency table."""

from __future__ import annotations

from PySide6.QtWidgets import (
    QFrame,
    QGridLayout,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QLineEdit,
    QScrollArea,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)


class TagsPage(QWidget):
    def __init__(self) -> None:
        super().__init__()
        self.tags: list[str] = []
        self.analysis: dict = {}
        self._build_ui()

    def _build_ui(self) -> None:
        root = QVBoxLayout(self)
        root.setContentsMargins(12, 12, 12, 12)
        root.setSpacing(10)

        top = QHBoxLayout()
        self.search = QLineEdit()
        self.search.setPlaceholderText("Search tags...")
        self.search.textChanged.connect(self._refresh_filter)

        self.unique_label = QLabel("Unique tags: 0")
        self.unique_label.setObjectName("mutedText")

        top.addWidget(self.search, 1)
        top.addWidget(self.unique_label)

        summary = QFrame()
        summary.setObjectName("contentCard")
        sum_layout = QVBoxLayout(summary)
        sum_layout.setContentsMargins(10, 10, 10, 10)
        self.category_summary = QLabel("-")
        self.category_summary.setWordWrap(True)
        sum_layout.addWidget(QLabel("Tag Category Summary"))
        sum_layout.addWidget(self.category_summary)

        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)
        self.badges_host = QWidget()
        self.badges_layout = QGridLayout(self.badges_host)
        self.badges_layout.setContentsMargins(8, 8, 8, 8)
        self.badges_layout.setHorizontalSpacing(8)
        self.badges_layout.setVerticalSpacing(8)
        self.scroll.setWidget(self.badges_host)

        freq_frame = QFrame()
        freq_frame.setObjectName("contentCard")
        freq_layout = QVBoxLayout(freq_frame)
        freq_layout.setContentsMargins(10, 10, 10, 10)
        freq_layout.addWidget(QLabel("Simple Frequency Analysis"))

        self.freq_table = QTableWidget(0, 2)
        self.freq_table.setHorizontalHeaderLabels(["Tag", "Count"])
        self.freq_table.horizontalHeader().setSectionResizeMode(0, QHeaderView.Stretch)
        self.freq_table.horizontalHeader().setSectionResizeMode(1, QHeaderView.ResizeToContents)
        self.freq_table.verticalHeader().setVisible(False)
        self.freq_table.setAlternatingRowColors(True)
        self.freq_table.setEditTriggers(QTableWidget.NoEditTriggers)
        freq_layout.addWidget(self.freq_table)

        root.addLayout(top)
        root.addWidget(summary)
        root.addWidget(self.scroll, 1)
        root.addWidget(freq_frame, 1)

    def update_profile(self, tags: list[str], analysis: dict) -> None:
        self.tags = list(tags)
        self.analysis = dict(analysis)
        self.unique_label.setText(f"Unique tags: {analysis.get('unique', 0)}")

        categories = analysis.get("categories", {})
        category_lines = [f"{name}: {count}" for name, count in categories.items()]
        self.category_summary.setText(" | ".join(category_lines))

        freq_items = list(analysis.get("frequency", {}).items())
        self.freq_table.setRowCount(len(freq_items))
        for row, (tag, count) in enumerate(freq_items):
            self.freq_table.setItem(row, 0, QTableWidgetItem(str(tag)))
            self.freq_table.setItem(row, 1, QTableWidgetItem(str(count)))

        self._refresh_filter(self.search.text())

    def _clear_badges(self) -> None:
        while self.badges_layout.count():
            item = self.badges_layout.takeAt(0)
            widget = item.widget()
            if widget:
                widget.deleteLater()

    def _refresh_filter(self, query: str) -> None:
        query = (query or "").strip().lower()
        filtered = [tag for tag in self.tags if query in tag.lower()]

        self._clear_badges()
        for idx, tag in enumerate(filtered):
            badge = QLabel(tag)
            badge.setObjectName("tagBadge")
            badge.setMargin(6)
            self.badges_layout.addWidget(badge, idx // 4, idx % 4)
