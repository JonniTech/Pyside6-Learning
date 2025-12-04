from PySide6.QtWidgets import QApplication,QWidget
from rock_widget import RockWidget
from main_window import MainWindow
import sys

app = QApplication(sys.argv)

window = MainWindow(app)

window.show()

app.exec()
