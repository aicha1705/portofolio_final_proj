from PyQt5.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QFrame

from ui.helpers import heading, subtext, divider, scrollable


class ProjectsPage(QWidget):
    def __init__(self, data):
        super().__init__()
        self._build(data)

    def _build(self, data):
        container = QWidget()
        layout = QVBoxLayout(container)
        layout.setContentsMargins(40, 40, 40, 40)
        layout.setSpacing(18)

        layout.addWidget(heading("Projects"))
        layout.addWidget(divider())
        layout.addSpacing(8)
        for project in data["projects"]:
            layout.addWidget(self._make_card(project))

        layout.addStretch()
        outer = QVBoxLayout(self)
        outer.setContentsMargins(0, 0, 0, 0)
        outer.addWidget(scrollable(container))

    def _make_card(self, project):
        card = QFrame()
        card.setObjectName("card")
        inner = QVBoxLayout(card)
        inner.setSpacing(8)
        inner.addWidget(heading(project["title"], 14))
        inner.addWidget(subtext(project["description"]))
        tag_row = QHBoxLayout()
        tag_row.setSpacing(6)
        for tag in project["tech"]:
            label = QLabel(tag)
            label.setStyleSheet(
                "background:#45475a; color:#89dceb;"
                "border-radius:4px; padding:2px 8px; font-size:11px;"
            )
            tag_row.addWidget(label)
        tag_row.addStretch()
        inner.addLayout(tag_row)

        return card