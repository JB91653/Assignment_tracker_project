from PyQt6.QtWidgets import QApplication
import sys
from main_logic import Logic

# Assignment Tracker v1.0

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = Logic()
    window.show()
    sys.exit(app.exec())