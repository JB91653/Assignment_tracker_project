from PyQt6 import QtCore, QtWidgets
from semester_gui import Ui_Semester




class Semester(QtWidgets.QMainWindow, Ui_Semester):
    """
    This class updates the semester information database.
    """
    semester_csv_file_name = QtCore.pyqtSignal(str)
    semester_info = QtCore.pyqtSignal(dict)
    window_title = QtCore.pyqtSignal(str)
    semester_window_closed = QtCore.pyqtSignal()

    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.setFixedSize(self.size())

        self.label_semester_error.hide()

        self.pushButton_save_semester.clicked.connect(self.save_semester)
        self.pushButton_cancel_semester.clicked.connect(self.close)

    def save_semester(self):
        """
        This function saves the semester information to the database.
        """

        if self.comboBox_semester_season.currentText() == "" or self.spinBox_semester_year.value() == ""\
                or self.dateEdit_semester_end_date.date() == "" or self.dateEdit_semester_end_date.date() == "":
            self.label_semester_error.show()
        else:


            raw_semester_start_date = QtCore.QDate(self.dateEdit_semester_start_date.date())
            raw_semester_end_date = QtCore.QDate(self.dateEdit_semester_end_date.date())
            semester_start_date = raw_semester_start_date.toString('yyyy-MM-dd')
            semester_end_date = raw_semester_end_date.toString('yyyy-MM-dd')
            window_title =  self.comboBox_semester_season.currentText() + " " + str(self.spinBox_semester_year.value()) + " Assignment Tracker"
            semester_csv_file_name = self.comboBox_semester_season.currentText() + " " + str(self.spinBox_semester_year.value()) + " Assignment Tracker"
            semester_info: dict[str, str] = {
                    'semester': self.comboBox_semester_season.currentText() + " " + str(self.spinBox_semester_year.value()),
                    'semester_start_date': semester_start_date,
                    'semester_end_date': semester_end_date,
            }

            self.semester_csv_file_name.emit(semester_csv_file_name)
            self.semester_info.emit(semester_info)
            self.window_title.emit(window_title)
            self.close()

    def keyPressEvent(self, event) -> None:
        """
        This function checks for an 'esc' press and closes the user interface when sensed.
        :param event: 'Esc' press by user
        """
        if event.key() == QtCore.Qt.Key.Key_Escape:
            self.close()

    def closeEvent(self, event) -> None:
        """
        This function checks for the user interface to close and sends a signal to the main program to update the window open tracking variable.
        :param event: Window closed for any reason.
        """
        self.semester_window_closed.emit()
        event.accept()
