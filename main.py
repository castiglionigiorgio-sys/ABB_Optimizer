import sys
from PySide6.QtWidgets import QApplication
from ui.app import OptimizerApp

app = QApplication(sys.argv)

window = OptimizerApp()
window.show()

sys.exit(app.exec())
