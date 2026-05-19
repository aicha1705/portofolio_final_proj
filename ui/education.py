from PyQt5.QtWidgets import QWidget, QVBoxLayout, QFrame
from PyQt5.QtCore import Qt

from ui.helpers import heading, subtext, divider
class EducationPage(QWidget):
    def __init__(self, data):
        super().__init__()
        self._build(data)

    def _build(self, data):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(40, 40, 40, 40)
        layout.setSpacing(16)
        layout.setAlignment(Qt.AlignTop)

        layout.addWidget(heading("Education"))
        layout.addWidget(divider())
        layout.addSpacing(8)
        for edu in data["education"]:
            layout.addWidget(self._make_card(edu))

        layout.addStretch()

    def _make_card(self, edu):
        card = QFrame()
        card.setObjectName("card")
        inner = QVBoxLayout(card)
        inner.setSpacing(6)

        inner.addWidget(heading(edu["degree"], 14))
        inner.addWidget(subtext(edu["school"], "#89b4fa", 12))
        inner.addWidget(subtext(edu["year"], "#a6adc8", 11))

        return card