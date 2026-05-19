import webbrowser
from PyQt5.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont

from ui.helpers import subtext, divider


class HomePage(QWidget):
    def __init__(self, data):
        super().__init__()
        self._build(data)

    def _build(self, data):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(50, 50, 50, 50)
        layout.setSpacing(16)
        layout.setAlignment(Qt.AlignTop)
        avatar = QLabel("👩‍💻")
        avatar.setAlignment(Qt.AlignCenter)
        avatar.setFont(QFont("Segoe UI", 64))
        layout.addWidget(avatar)
        name = QLabel(data["name"])
        name.setFont(QFont("Segoe UI", 28, QFont.Bold))
        name.setAlignment(Qt.AlignCenter)
        name.setStyleSheet("color: #cdd6f4;")
        layout.addWidget(name)
        layout.addWidget(subtext(data["title"], "#89b4fa", 14))
        layout.addSpacing(8)
        layout.addWidget(divider())
        layout.addSpacing(8)
        layout.addWidget(subtext(data["bio"], size=12))
        layout.addSpacing(16)
        btn_row = QHBoxLayout()
        btn_row.setSpacing(12)
        btn_row.setAlignment(Qt.AlignCenter)

        buttons = [
            ("  GitHub",   data["github"]),
            ("  LinkedIn", data["linkedin"]),
            ("  Email",    f"mailto:{data['email']}"),
        ]
        for label, url in buttons:
            btn = QPushButton(label)
            btn.clicked.connect(lambda _, u=url: webbrowser.open(u))
            btn_row.addWidget(btn)

        layout.addLayout(btn_row)
        layout.addStretch()