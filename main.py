import sys
import json
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget,
    QHBoxLayout, QListWidget, QStackedWidget
)

from ui.home      import HomePage
from ui.projects  import ProjectsPage
from ui.skills    import SkillsPage
from ui.education import EducationPage


def load_data():
    with open("portfolio.json", "r", encoding="utf-8") as f:
        return json.load(f)

def load_stylesheet():
    with open("styles/theme.qss", "r") as f:
        return f.read()
class PortfolioApp(QMainWindow):
    def __init__(self, data):
        super().__init__()
        self.setWindowTitle(f"{data['name']} — Portfolio")
        self.setMinimumSize(900, 600)
        self.resize(1000, 650)
        pages = [
            ("🏠  Home",      HomePage(data)),
            ("📁  Projects",  ProjectsPage(data)),
            ("⚡  Skills",    SkillsPage(data)),
            ("🎓  Education", EducationPage(data)),
        ]
        self.nav = QListWidget()
        self.nav.setFixedWidth(190)
        self.stack = QStackedWidget()

        for label, page in pages:
            self.nav.addItem(label)
            self.stack.addWidget(page)
        self.nav.currentRowChanged.connect(self.stack.setCurrentIndex)
        self.nav.setCurrentRow(0)
        central = QWidget()
        self.setCentralWidget(central)
        root = QHBoxLayout(central)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)
        root.addWidget(self.nav)
        root.addWidget(self.stack)
if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyleSheet(load_stylesheet())

    data = load_data()
    window = PortfolioApp(data)
    window.show()

    sys.exit(app.exec_())