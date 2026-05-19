from PyQt5.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QProgressBar
from PyQt5.QtCore import Qt

from ui.helpers import heading, subtext, divider


class SkillsPage(QWidget):
    def __init__(self, data):
        super().__init__()
        self._build(data)

    def _build(self, data):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(40, 40, 40, 40)
        layout.setSpacing(16)
        layout.setAlignment(Qt.AlignTop)

        layout.addWidget(heading("Skills"))
        layout.addWidget(divider())
        layout.addSpacing(8)
        for skill in data["skills"]:
            layout.addLayout(self._make_row(skill))

        layout.addStretch()

    def _make_row(self, skill):
        row = QVBoxLayout()
        row.setSpacing(4)
        label_row = QHBoxLayout()
        label_row.addWidget(subtext(skill["name"], "#cdd6f4", 12))
        label_row.addStretch()
        label_row.addWidget(subtext(f"{skill['level']}%", "#a6adc8", 11))
        row.addLayout(label_row)
        bar = QProgressBar()
        bar.setValue(skill["level"])
        bar.setFixedHeight(10)
        bar.setTextVisible(False)
        row.addWidget(bar)

        return row