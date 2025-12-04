from PySide6.QtWidgets import QWidget,QPushButton,QHBoxLayout,QVBoxLayout

class RockWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Rock Widget")

        button1 = QPushButton("Button1")
        button1.clicked.connect(self.button1_respond)
        button2 = QPushButton("Button2")
        button2.clicked.connect(self.button2_respond)

        button_layout = QVBoxLayout()
        button_layout.addWidget(button1)
        button_layout.addWidget(button2)

        self.setLayout(button_layout)

    def button1_respond(self):
        print("Button1 clicked!!")

    def button2_respond(self):
        print("Button2 clicked!!")

