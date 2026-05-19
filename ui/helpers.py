from PyQt5.QtWidgets import QLabel, QFrame, QScrollArea
from PyQt5.QtGui import QFont
def heading(text, size=18):
    """Bold purple label — used as a page or card title."""
    label = QLabel(text)
    label.setFont(QFont("Segoe UI", size, QFont.Bold))
    label.setStyleSheet("color: #cba6f7;")
    return label
def subtext(text, color="#a6adc8", size=11):
    """Small muted label — used for descriptions and details."""
    label = QLabel(text)
    label.setFont(QFont("Segoe UI", size))
    label.setStyleSheet(f"color: {color};")
    label.setWordWrap(True)
    return label
def divider():
    """Thin horizontal line — used to separate sections."""
    line = QFrame()
    line.setFrameShape(QFrame.HLine)
    line.setStyleSheet("color: #313244;")
    return line
def scrollable(widget):
    """Wraps any widget in a scroll area."""
    area = QScrollArea()
    area.setWidget(widget)
    area.setWidgetResizable(True)
    return area