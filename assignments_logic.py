from PyQt6 import QtCore, QtWidgets
from assignments_gui import Ui_Assignments
from typing import TypedDict

Assignment_Record = TypedDict(
    'Assignment_Record', {
        'course id': int,
        'assignment id': int,
        'assignment name': str,
        'due date': str,
        'assignment active status': bool,
        'assignment completion status': bool,
    }
)

class Assignments(QtWidgets.QMainWindow, Ui_Assignments):
    """
    This class checks for and populates new assignments.
    """
    assignment_id = 0
    num_assignments = 0
    assignment_added = QtCore.pyqtSignal(dict)
    assignment_modified = QtCore.pyqtSignal(dict)
    assignment_deleted = QtCore.pyqtSignal(dict)
    assignment_window_closed = QtCore.pyqtSignal()

    def __init__(self, courses_dictionary) -> None:
        super().__init__()
        self.setupUi(self)
        self.setFixedSize(self.size())
        self.selection = 0
        self.initial_hidden_labels = (self.label_select_initial_assignment_error, self.label_add_assignment_error, self.label_modify_assignment_error, self.label_modify_assignment_error_2, self.label_delete_assignment_error)

        self.courses_dictionary = courses_dictionary.copy()
        self.initial_hide()

        self.button_continue_initial_assignment.clicked.connect(self.screen_selection)
        self.button_continue_modify_assignment.clicked.connect(self.continue_modify_assignment)
        self.button_continue_delete_assignment.clicked.connect(self.continue_delete_assignment)

        self.button_back_add_assignment.clicked.connect(self.back_assignment)
        self.button_back_modify_assignment.clicked.connect(self.back_assignment)
        self.button_back_modify_assignment_2.clicked.connect(lambda checked=False: self.stackedWidget.setCurrentIndex(2) and self.label_modify_assignment_error.hide())
        self.button_back_delete_assignment.clicked.connect(self.back_assignment)
        self.button_back_delete_assignment_2.clicked.connect(lambda checked=False: self.stackedWidget.setCurrentIndex(4) and self.label_delete_assignment_error.hide())

        self.button_cancel_initial_assignment.clicked.connect(self.close)
        self.button_cancel_add_assignment.clicked.connect(self.close)
        self.button_cancel_modify_assignment.clicked.connect(self.close)
        self.button_cancel_modify_assignment_2.clicked.connect(self.close)
        self.button_cancel_delete_assignment.clicked.connect(self.close)
        self.button_cancel_delete_assignment_2.clicked.connect(self.close)

        self.button_save_add_assignment.clicked.connect(self.save_new_assignment)
        self.button_save_modify_assignment.clicked.connect(self.modify_assignment)

        self.button_delete_assignment.clicked.connect(self.delete_assignment)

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
        self.assignment_window_closed.emit()
        event.accept()

    # Hides error message labels for initial window setup.
    def initial_hide(self) -> None:
        """
        This function hides error messages on initial screen.
        """
        for label in self.initial_hidden_labels:
            label.hide()

    def screen_selection(self) -> None:
        """
        This function determines which assignment screen is shown based on user input.
        """
        if self.comboBox_initial_assignment.currentIndex() == 0:
            self.label_select_initial_assignment_error.show()

        elif self.comboBox_initial_assignment.currentIndex() == 1:
            self.stackedWidget.setCurrentIndex(1)
            course_index = 1
            display_course_names = list()
            _translate = QtCore.QCoreApplication.translate
            for course in self.courses_dictionary.values():
                display_course_names.append(f'{str(course['course id'])} - {course['course name']}')
            for name in display_course_names:
                print(name)
                self.comboBox_add_assignment_course.addItem("")
                self.comboBox_add_assignment_course.setItemText(course_index, _translate("Assignments", name))
                course_index += 1

        elif self.comboBox_initial_assignment.currentIndex() == 2:
            self.stackedWidget.setCurrentIndex(2)

        elif self.comboBox_initial_assignment.currentIndex() == 3:
            self.stackedWidget.setCurrentIndex(4)

    def save_new_assignment(self) -> None:
        """
        This function saves the new assignment information to the assignment record database.
        """

        if self.lineEdit_add_assignment_name.text().strip() == "" or self.comboBox_add_assignment_course.currentText().strip() == "Select course:":
            self.label_add_assignment_error.show()
        else:
            self.assignment_id += 1
            self.num_assignments += 1
            raw_date = QtCore.QDate(self.dateEdit_add_assignment_due_date.date())
            due_date = raw_date.toString('yyyy-MM-dd')

            new_assignment: Assignment_Record = {
                'course id': int(str(self.comboBox_add_assignment_course.currentIndex().split(" - ", 1)[0])) + 1,
                'assignment id': int(self.assignment_id),
                'assignment name': self.lineEdit_add_assignment_name.text().strip(),
                'due date': due_date,
                'assignment active status': True,
                'assignment completion status': False,
            }

            print(new_assignment)

            self.comboBox_add_assignment_course.setCurrentIndex(0)
            self.lineEdit_add_assignment_name.clear()
            self.dateEdit_add_assignment_due_date.setDate(QtCore.QDate(2027, 1, 1))
            self.comboBox_add_assignment_course.setFocus()
            self.label_add_assignment_error.hide()

            self.assignment_added.emit(new_assignment)

    def continue_modify_assignment(self, assignment_dictionary: dict[int, Assignment_Record]) -> None:
        """
        This function opens the assignment modification screen and populates it with the existing assignment record database.
        :param assignment_dictionary: Assignment record database.
        """
        assignment_dictionary = assignment_dictionary
        if self.comboBox_modify_assignment.currentIndex() == 0:
            self.label_modify_assignment_error.show()
        else:
            self.stackedWidget.setCurrentIndex(3)

    def modify_assignment(self) -> None:
        if self.lineEdit_modify_assignment_name.text().strip() == "" or self.comboBox_modify_assignment_course.currentText().strip() == "Select course:":
            self.label_modify_assignment_error.show()
        else:
            raw_date = QtCore.QDate(self.dateEdit_modify_assignment_due_date.date())
            due_date = raw_date.toString('yyyy-MM-dd')

            modified_assignment: Assignment_Record = {
                'course id': self.comboBox_modify_assignment_course.currentIndex() + 1,
                'assignment id': int(self.assignment_id),
                'assignment name': self.lineEdit_modify_assignment_name.text().strip(),
                'due date': due_date,
                'assignment active status': True,
                'assignment completion status': False,
            }

            self.comboBox_modify_assignment_course.setCurrentIndex(0)
            self.lineEdit_modify_assignment_name.clear()
            self.dateEdit_modify_assignment_due_date.setDate(QtCore.QDate(2027, 1, 1))
            self.comboBox_modify_assignment_course.setFocus()
            self.label_modify_assignment_error.hide()

            self.assignment_modified.emit(modified_assignment)

    def continue_delete_assignment(self) -> None:
        """
        This function opens the assignment delete screen and populates it with the existing assignment record database.
        """
        if self.comboBox_delete_assignment.currentIndex() == 0:
            self.label_delete_assignment_error.show()
        else:
            self.stackedWidget.setCurrentIndex(5)
            self.label_delete__assignment_info_1.setText("")
            self.label_delete__assignment_info_2.setText("")

    def delete_assignment(self, assignment_dictionary: dict[int, Assignment_Record]) -> None:
        """
        This function populates the assignment database for record selection and marks the selected assignment as inactive.
        :param assignment_dictionary: Assignment record database.
        """
        pass

    def back_assignment(self) -> None:
        """
        This function returns to the main screen in the assignment user interface.
        """
        self.stackedWidget.setCurrentIndex(0)
        self.initial_hide()

