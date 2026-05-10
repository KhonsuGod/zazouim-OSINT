"""Profile detail page."""

from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import QFormLayout, QFrame, QLabel, QTextEdit, QVBoxLayout, QWidget


class ProfilePage(QWidget):
    def __init__(self) -> None:
        super().__init__()
        self.fields: dict[str, QLabel] = {}
        self._build_ui()

    def _build_ui(self) -> None:
        root = QVBoxLayout(self)
        root.setContentsMargins(12, 12, 12, 12)
        root.setSpacing(12)

        card = QFrame()
        card.setObjectName("contentCard")
        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(14, 14, 14, 14)
        card_layout.setSpacing(10)

        title = QLabel("Target Profile")
        title.setObjectName("sectionTitle")

        self.photo = QLabel("AM")
        self.photo.setFixedSize(220, 220)
        self.photo.setAlignment(Qt.AlignCenter)
        self.photo.setObjectName("profilePhoto")

        form = QFormLayout()
        form.setSpacing(7)

        for key, label_text in [
            ("full_name", "Full Name"),
            ("nik", "NIK"),
            ("provider", "Provider"),
            ("phone", "Phone"),
            ("location", "Location"),
            ("country", "Country"),
            ("source_label", "Source Label"),
            ("confidence_label", "Confidence Label"),
        ]:
            value = QLabel("-")
            value.setTextInteractionFlags(Qt.TextSelectableByMouse)
            self.fields[key] = value
            form.addRow(QLabel(label_text), value)

        self.notes = QTextEdit()
        self.notes.setReadOnly(True)
        self.notes.setFixedHeight(70)

        self.zazouim_note = QTextEdit()
        self.zazouim_note.setReadOnly(True)
        self.zazouim_note.setFixedHeight(80)

        self.tags_preview = QLabel("-")
        self.tags_preview.setWordWrap(True)
        self.tags_preview.setObjectName("tagsPreview")

        card_layout.addWidget(title)
        card_layout.addWidget(self.photo, alignment=Qt.AlignLeft)
        card_layout.addLayout(form)
        card_layout.addWidget(QLabel("Notes"))
        card_layout.addWidget(self.notes)
        card_layout.addWidget(QLabel("Zazouim Note"))
        card_layout.addWidget(self.zazouim_note)
        card_layout.addWidget(QLabel("Tags Preview"))
        card_layout.addWidget(self.tags_preview)

        root.addWidget(card)

    def set_photo(self, pixmap: QPixmap) -> None:
        self.photo.setPixmap(pixmap)

    def update_profile(self, profile: dict, tags: list[str]) -> None:
        for key, label in self.fields.items():
            label.setText(str(profile.get(key, "-")))
        self.notes.setPlainText(profile.get("notes", "-"))
        self.zazouim_note.setPlainText(
            profile.get(
                "zazouim_note",
                "You can’t run from the neon moon. Under Khonsu’s cold light, Zazouim does not chase — it only reveals what the local dummy dataset already contains.",
            )
        )
        preview = "  ".join(f"[{t}]" for t in tags[:30])
        self.tags_preview.setText(preview if preview else "-")
