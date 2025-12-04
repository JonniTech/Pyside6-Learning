from PySide6.QtWidgets import QApplication,QPushButton,QSlider
from PySide6.QtCore import Qt
import sys

app = QApplication(sys.argv)

slider = QSlider(Qt.Horizontal)
slider.setMaximum(100)
slider.setMinimum(0)
slider.setValue(20)

button = QPushButton("Click Me")
button.setCheckable(True)

#slots
def respond_to_slider(data):
    print(f'Slider moved to: {data}')

def button_clicked(data):
    print("Button clicked!!: " , data)

# connecting signals to slots
button.clicked.connect(button_clicked)
slider.valueChanged.connect(respond_to_slider)

# button.show()
slider.show()

app.exec()