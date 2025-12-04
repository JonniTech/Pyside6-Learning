from PySide6.QtWidgets import QMainWindow

class MainWindow(QMainWindow):
    def __init__(self,app):
        super().__init__()
        self.app = app

        self.setWindowTitle("Main Window")

        #Menubars and menus
        menu_bar = self.menuBar()
        file_menu = menu_bar.addMenu("File")
        quit_action = file_menu.addAction("Quit")
        quit_action.triggered.connect(self.quit_action)

        edit_menu = menu

    def quit_action(self):
        self.app.quit()