import sys
from PyQt6.QtWidgets import QApplication
from login import LoginWindow
from style import build_style

app = QApplication(sys.argv)
app.setStyle("Fusion")
app.setStyleSheet(build_style())
window = LoginWindow()
window.show()
sys.exit(app.exec())