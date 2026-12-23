import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QPushButton, QLabel

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(700, 300, 500, 500)
        self.button = QPushButton("Click me!", self)
        self.label = QLabel("Hello", self)
        self.initUI()

    def initUI(self):
        self.button.setGeometry(150, 200, 200, 100)
        self.button.setStyleSheet("font-size: 30px;")
        self.button.clicked.connect(self.on_click)

        self.label.setGeometry(150, 100, 300, 100)
        self.label.setStyleSheet("font-size: 50px")

    def on_click(self):

        """Disable the button and change its Text"""
        # print("Button Clicked!")
        # self.button.setText("Clicked!")
        # self.button.setDisabled(True)(150, 300, 200, 100)

        """Change the Label after clicking button"""
        self.label.setText("Goodbye!")

def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()