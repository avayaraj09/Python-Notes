# PyQt5 introduction & QLabels
# Need to install PyQt5 type - "pip install PyQt5"

"""

BoilerPlate for basic Window

import sys
from PyQt5.QtWidgets import QApplication, QMainWindow

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(700, 300, 500, 500)

def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()

"""

import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel
from PyQt5.QtGui import QIcon
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("My cool first GUI")
        self.setGeometry(700, 300, 500, 500)
        self.setWindowIcon(QIcon("GUI.png"))

        label = QLabel("Hello", self)
        label.setFont(QFont("Arial", 40))
        label.setGeometry(0, 0, 500, 100)
        label.setStyleSheet("color: #e6d410;"
                            "background-color: #1bb7cf;"
                            "font-weight: bold;"
                            "font-style: italic;"
                            "text-decoration: underline;")

        # label.setAlignment(Qt.AlignTop)   # Vertically Top
        # label.setAlignment(Qt.AlignBottom)  # Vertically Bottom
        # label.setAlignment(Qt.AlignVCenter)   # Vertically Center

        # label.setAlignment(Qt.AlignRight)       # Horizontally Right
        # label.setAlignment(Qt.AlignHCenter)       # Horizontally Center
        # label.setAlignment(Qt.AlignLeft)       # Horizontally Left

        # label.setAlignment(Qt.AlignHCenter | Qt.AlignTop)   # Center & Top
        # label.setAlignment(Qt.AlignHCenter | Qt.AlignBottom)   # Center & Bottom
        # label.setAlignment(Qt.AlignHCenter | Qt.AlignVCenter)   # Center & Center
        label.setAlignment(Qt.AlignCenter)      # Shortcut for Center

def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()