from PySide6.QtWidgets import QMainWindow,QPushButton


class ButtonHolder(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Button holder app")
        button = QPushButton()
        button.setText("Click Me")
        self.setCentralWidget(button)
