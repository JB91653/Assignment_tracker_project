from PyQt6.QtWidgets import QApplication, QMainWindow
import sys
from main_logic import Logic

# Grade Book v1.0

class MainWindow(QMainWindow):
    """
    This class represents the main window of the program.
    """
    def __init__(self) -> None:
        super().__init__()

        self.ui = Logic()
        self.ui.setupUi(self)

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = Logic()
    window.show()
    sys.exit(app.exec())