"""Main application window for Zazouim OSINT (local-only)."""

from __future__ import annotations

import os
from pathlib import Path

from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QColor, QPainter, QPixmap
from PySide6.QtWidgets import (
    QApplication,
    QCheckBox,
    QFileDialog,
    QFrame,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QMessageBox,
    QStackedWidget,
    QVBoxLayout,
    QWidget,
)

from data.dataset import VALID_PHONE, get_contact_tags, get_dummy_profile
from ui.about_page import AboutPage
from ui.dashboard_page import DashboardPage
from ui.phone_gate import PhoneGateWidget
from ui.privacy_page import PrivacyPage
from ui.profile_page import ProfilePage
from ui.sidebar import Sidebar
from ui.tags_page import TagsPage
from utils.export import build_masked_profile_text, export_masked_json, export_masked_txt
from utils.phone import is_phone_match
from utils.privacy import apply_privacy_to_profile, apply_privacy_to_tags
from utils.tags import analyze_tags


class MainWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("Zazouim OSINT")
        self.resize(1280, 820)

        self.raw_profile = get_dummy_profile()
        self.raw_tags = get_contact_tags()
        self.privacy_mode = True
        self.matched = False

        self._build_ui()
        self.setStyleSheet(self._build_stylesheet())

    def _build_ui(self) -> None:
        self.root_stack = QStackedWidget()
        self.setCentralWidget(self.root_stack)

        self.phone_gate = PhoneGateWidget()
        self.phone_gate.scan_requested.connect(self._handle_scan)
        self.root_stack.addWidget(self.phone_gate)

        app_container = QWidget()
        app_layout = QHBoxLayout(app_container)
        app_layout.setContentsMargins(8, 8, 8, 8)
        app_layout.setSpacing(10)

        self.sidebar = Sidebar()
        self.sidebar.setFixedWidth(210)
        self.sidebar.page_selected.connect(self._go_to_page)
        self.sidebar.lock_requested.connect(self._lock_and_reset)

        right = QVBoxLayout()
        right.setSpacing(10)

        right.addWidget(self._build_header())

        self.pages = QStackedWidget()
        self.dashboard_page = DashboardPage()
        self.profile_page = ProfilePage()
        self.tags_page = TagsPage()
        self.privacy_page = PrivacyPage()
        self.about_page = AboutPage()

        self.page_index = {
            "dashboard": self.pages.addWidget(self.dashboard_page),
            "profile": self.pages.addWidget(self.profile_page),
            "tags": self.pages.addWidget(self.tags_page),
            "privacy": self.pages.addWidget(self.privacy_page),
            "about": self.pages.addWidget(self.about_page),
        }

        self.privacy_page.privacy_toggled.connect(self._set_privacy_mode)
        self.privacy_page.export_json_requested.connect(self._export_masked_json)
        self.privacy_page.export_txt_requested.connect(self._export_masked_txt)
        self.privacy_page.copy_requested.connect(self._copy_masked_profile)

        right.addWidget(self.pages, 1)

        app_layout.addWidget(self.sidebar)
        app_layout.addLayout(right, 1)
        self.root_stack.addWidget(app_container)

        self.root_stack.setCurrentIndex(0)

    def _build_header(self) -> QWidget:
        header = QFrame()
        header.setObjectName("headerFrame")
        layout = QHBoxLayout(header)
        layout.setContentsMargins(14, 10, 14, 10)
        layout.setSpacing(16)

        left = QVBoxLayout()
        title = QLabel("Zazouim OSINT")
        title.setObjectName("headerTitle")
        subtitle = QLabel("OSINT from moon | Local OSINT Dataset Viewer")
        subtitle.setObjectName("headerSubtitle")
        left.addWidget(title)
        left.addWidget(subtitle)

        right = QVBoxLayout()
        right.setSpacing(6)

        top_controls = QHBoxLayout()
        top_controls.addStretch(1)
        self.header_privacy = QCheckBox("Privacy Mode")
        self.header_privacy.setChecked(True)
        self.header_privacy.toggled.connect(self._set_privacy_mode)
        top_controls.addWidget(self.header_privacy)

        self.dataset_status = QLabel("Dataset status: FROM")
        self.dataset_status.setObjectName("statusChip")
        self.network_status = QLabel("Network status: DISABLED")
        self.network_status.setObjectName("statusChip")

        chip_grid = QGridLayout()
        chip_grid.setHorizontalSpacing(8)
        chip_grid.setVerticalSpacing(4)
        chip_grid.addWidget(self.dataset_status, 0, 0)
        chip_grid.addWidget(self.network_status, 0, 1)

        right.addLayout(top_controls)
        right.addLayout(chip_grid)

        layout.addLayout(left, 1)
        layout.addLayout(right)
        return header

    def _handle_scan(self, input_phone: str) -> None:
        self.phone_gate.set_status_lines(
            [
                "[SCAN] Searching local dummy dataset...",
                "[WAIT] Processing local match check",
            ]
        )

        if is_phone_match(input_phone, VALID_PHONE):
            self.phone_gate.set_status_lines(
                [
                    "[SCAN] Searching local dummy dataset...",
                    "[MATCH] Dummy record found",
                    "[PRIVACY] Masking enabled by default",
                    "[ACCESS] Dashboard unlocked",
                ]
            )
            self.matched = True
            QTimer.singleShot(350, self._unlock_dashboard)
            return

        self.matched = False
        self.phone_gate.set_status_lines(
            [
                "[SCAN] Searching local dummy dataset...",
                "[MISS] No local dummy record matched",
                "[SAFE] No external lookup performed",
            ]
        )
        QMessageBox.warning(self, "Zazouim OSINT", "NO MATCH FOUND — .")

    def _unlock_dashboard(self) -> None:
        self._set_privacy_mode(True)
        self._refresh_pages()
        self._go_to_page("dashboard")
        self.root_stack.setCurrentIndex(1)

    def _go_to_page(self, key: str) -> None:
        index = self.page_index.get(key)
        if index is None:
            return
        self.pages.setCurrentIndex(index)
        self.sidebar.select_page(key)

    def _set_privacy_mode(self, value: bool) -> None:
        self.privacy_mode = bool(value)

        self.header_privacy.blockSignals(True)
        self.header_privacy.setChecked(self.privacy_mode)
        self.header_privacy.blockSignals(False)

        self.privacy_page.set_privacy_state(self.privacy_mode)

        if self.matched:
            self._refresh_pages()

    def _refresh_pages(self) -> None:
        view_profile = apply_privacy_to_profile(self.raw_profile, self.privacy_mode)
        view_tags = apply_privacy_to_tags(self.raw_tags, self.privacy_mode)
        view_analysis = analyze_tags(view_tags)

        profile_photo, photo_status = self._resolve_profile_photo()
        self.profile_page.set_photo(profile_photo)
        self.profile_page.update_profile(view_profile, view_tags)

        self.dashboard_page.update_dashboard(
            view_profile,
            view_tags,
            photo_status,
            self.privacy_mode,
            self.matched,
        )
        self.tags_page.update_profile(view_tags, view_analysis)

        masked_profile = apply_privacy_to_profile(self.raw_profile, True)
        masked_tags = apply_privacy_to_tags(self.raw_tags, True)
        masked_analysis = analyze_tags(masked_tags)
        masked_text = build_masked_profile_text(masked_profile, masked_tags, masked_analysis)
        self.privacy_page.update_preview(masked_text)

    def _resolve_profile_photo(self) -> tuple[QPixmap, str]:
        if self.privacy_mode:
            return self._generate_initials_pixmap("AM"), "Hidden by privacy mode"

        path_primary = os.path.expanduser(self.raw_profile.get("image_path", ""))
        project_root = Path(__file__).resolve().parent.parent
        fallback_raw = self.raw_profile.get("fallback_image_path", "./assets/aneu-mayasari.png")
        fallback_clean = fallback_raw[2:] if fallback_raw.startswith("./") else fallback_raw
        path_fallback = str(project_root / fallback_clean)

        for path in [path_primary, path_fallback]:
            if path and os.path.exists(path):
                pix = QPixmap(path)
                if not pix.isNull():
                    return pix.scaled(220, 220, Qt.KeepAspectRatioByExpanding, Qt.SmoothTransformation), "Loaded"

        return self._generate_initials_pixmap("AM"), "Missing (placeholder)"

    def _generate_initials_pixmap(self, text: str) -> QPixmap:
        pix = QPixmap(220, 220)
        pix.fill(QColor("#101820"))

        painter = QPainter(pix)
        painter.setPen(QColor("#00e5ff"))
        painter.setBrush(QColor("#0b0f14"))
        painter.drawRoundedRect(1, 1, 218, 218, 14, 14)
        painter.setPen(QColor("#00ff9c"))
        font = painter.font()
        font.setPointSize(48)
        font.setBold(True)
        painter.setFont(font)
        painter.drawText(pix.rect(), Qt.AlignCenter, text)
        painter.end()
        return pix

    def _get_masked_export_data(self) -> tuple[dict, list[str], dict, str]:
        profile = apply_privacy_to_profile(self.raw_profile, True)
        tags = apply_privacy_to_tags(self.raw_tags, True)
        analysis = analyze_tags(tags)
        report = build_masked_profile_text(profile, tags, analysis)
        return profile, tags, analysis, report

    def _export_masked_json(self) -> None:
        if not self.matched:
            QMessageBox.information(self, "Zazouim OSINT", "Please unlock a local profile first.")
            return
        profile, tags, analysis, _ = self._get_masked_export_data()
        path, _ = QFileDialog.getSaveFileName(
            self,
            "Export Masked JSON",
            str(Path.cwd() / "zazouim-masked-report.json"),
            "JSON Files (*.json)",
        )
        if not path:
            return
        export_masked_json(path, profile, tags, analysis)
        QMessageBox.information(self, "Zazouim OSINT", "Masked JSON exported successfully.")

    def _export_masked_txt(self) -> None:
        if not self.matched:
            QMessageBox.information(self, "Zazouim OSINT", "Please unlock a local profile first.")
            return
        _, _, _, report = self._get_masked_export_data()
        path, _ = QFileDialog.getSaveFileName(
            self,
            "Export Masked TXT",
            str(Path.cwd() / "zazouim-masked-report.txt"),
            "Text Files (*.txt)",
        )
        if not path:
            return
        export_masked_txt(path, report)
        QMessageBox.information(self, "Zazouim OSINT", "Masked TXT report exported successfully.")

    def _copy_masked_profile(self) -> None:
        if not self.matched:
            QMessageBox.information(self, "Zazouim OSINT", "Please unlock a local profile first.")
            return
        _, _, _, report = self._get_masked_export_data()
        QApplication.clipboard().setText(report)
        QMessageBox.information(self, "Zazouim OSINT", "Masked profile report copied to clipboard.")

    def _lock_and_reset(self) -> None:
        self.matched = False
        self._set_privacy_mode(True)
        self.phone_gate.reset()
        self.root_stack.setCurrentIndex(0)

    @staticmethod
    def _build_stylesheet() -> str:
        return """
        * {
            font-family: "JetBrains Mono", "Fira Code", "Consolas", monospace;
            color: #d7fff1;
        }
        QMainWindow, QWidget {
            background: #05080d;
        }
        QLabel#gateTitle {
            font-size: 36px;
            font-weight: 700;
            color: #00ff9c;
        }
        QLabel#gateSubtitle {
            font-size: 16px;
            color: #00e5ff;
        }
        QLabel#gateLabel {
            font-size: 14px;
            color: #d7fff1;
        }
        QLabel#gateWarning {
            color: #ffcc00;
            font-size: 12px;
        }
        QLineEdit, QTextEdit, QTableWidget {
            background: #0b0f14;
            border: 1px solid #00e5ff;
            border-radius: 8px;
            padding: 8px;
            color: #d7fff1;
            selection-background-color: #00e5ff;
            selection-color: #05080d;
        }
        QPushButton {
            background: #101820;
            border: 1px solid #00ff9c;
            border-radius: 8px;
            padding: 8px 12px;
            min-height: 34px;
            color: #d7fff1;
        }
        QPushButton:hover {
            border-color: #00e5ff;
            background: #13212d;
        }
        QPushButton:checked {
            background: #113327;
            border-color: #00ff9c;
        }
        QFrame#headerFrame, QFrame#contentCard, QFrame#terminalFrame, QFrame#statCard {
            background: #101820;
            border: 1px solid #00e5ff;
            border-radius: 12px;
        }
        QLabel#headerTitle {
            font-size: 22px;
            color: #00ff9c;
            font-weight: 700;
        }
        QLabel#headerSubtitle {
            color: #7f8c8d;
            font-size: 12px;
        }
        QLabel#statusChip {
            background: #0b0f14;
            border: 1px solid #00ff9c;
            border-radius: 8px;
            padding: 6px 10px;
            color: #d7fff1;
        }
        QLabel#sectionTitle {
            font-size: 16px;
            color: #00ff9c;
            font-weight: 700;
        }
        QLabel#mutedText {
            color: #7f8c8d;
        }
        QLabel#warningText {
            color: #ffcc00;
        }
        QLabel#terminalText, QTextEdit#terminalEditor {
            color: #00ff9c;
        }
        QLabel#statTitle {
            color: #7f8c8d;
            font-size: 12px;
        }
        QLabel#statValue {
            color: #d7fff1;
            font-size: 15px;
            font-weight: 700;
        }
        QLabel#profilePhoto {
            border: 1px solid #00e5ff;
            border-radius: 12px;
            background: #0b0f14;
            color: #00ff9c;
            font-size: 36px;
            font-weight: bold;
        }
        QLabel#tagBadge {
            background: #0b0f14;
            border: 1px solid #00ff9c;
            border-radius: 14px;
            color: #d7fff1;
        }
        QLabel#tagsPreview {
            background: #0b0f14;
            border: 1px solid #00e5ff;
            border-radius: 10px;
            padding: 10px;
        }
        QHeaderView::section {
            background: #101820;
            color: #00e5ff;
            border: 1px solid #00e5ff;
            padding: 4px;
        }
        QScrollArea {
            border: 1px solid #00e5ff;
            border-radius: 10px;
            background: #0b0f14;
        }
        QCheckBox {
            spacing: 8px;
        }
        QCheckBox::indicator {
            width: 16px;
            height: 16px;
            border: 1px solid #00ff9c;
            background: #0b0f14;
            border-radius: 3px;
        }
        QCheckBox::indicator:checked {
            background: #00ff9c;
        }
        """
