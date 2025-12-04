
from PySide6.QtWidgets import QApplication,QMainWindow,QPushButton

import sys

app = QApplication(sys.argv)

window = QMainWindow()
window.setWindowTitle("TERVUS AI")

button = QPushButton()
button.setText("Talk to Tervus")

window.setCentralWidget(button)

window.show()
app.exec()