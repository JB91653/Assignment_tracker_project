from PyQt6 import QtCore, QtWidgets
from courses_gui import Ui_Courses
from typing import TypedDict

Course_Record = TypedDict(
    'Course_Record', {
        'course id': int,
        'course name': str,
        'course assignments': dict[int, str]
    }
)


class Courses(QtWidgets.QMainWindow, Ui_Courses):

    course_id = 0
    num_courses = 0
    course_added = QtCore.pyqtSignal(dict)
    course_modified = QtCore.pyqtSignal(dict)
    course_deleted = QtCore.pyqtSignal(dict)
    activate_menu = QtCore.pyqtSignal(bool)
    courses_window_closed = QtCore.pyqtSignal()

    def __init__(self, courses_dictionary:dict[int, str]) -> None:
        super().__init__()
        self.setupUi(self)
        self.setFixedSize(self.size())
        self.selection = 0
        self.initial_hidden_labels = (self.label_select_course_initial_error, self.label_add_course_error, self.label_modify_course_error,
                                      self.label_modify_course_error_2, self.label_delete_course_error)

        self.initial_hide()

        self.button_continue_course_initial.clicked.connect(self.screen_selection)
        self.button_continue_modify_course.clicked.connect(self.continue_modify_course)
        self.button_continue_delete_course.clicked.connect(self.continue_delete_course)

        self.button_back_add_course.clicked.connect(self.back_course)
        self.button_back_modify_course.clicked.connect(self.back_course)
        self.button_back_modify_course_2.clicked.connect(lambda checked=False: self.stackedWidget.setCurrentIndex(2) and self.label_modify_assignment_error.hide())
        self.button_back_delete_course.clicked.connect(self.back_course)
        self.button_back_delete_course_2.clicked.connect(lambda checked=False: self.stackedWidget.setCurrentIndex(4) and self.label_delete_assignment_error.hide())

        self.button_cancel_course_initial.clicked.connect(self.close)
        self.button_cancel_add_course.clicked.connect(self.close)
        self.button_cancel_modify_course.clicked.connect(self.close)
        self.button_cancel_modify_course_2.clicked.connect(self.close)
        self.button_cancel_delete_course.clicked.connect(self.close)
        self.button_cancel_delete_course_2.clicked.connect(self.close)

        self.button_save_add_course.clicked.connect(self.save_new_course)
        self.button_save_modify_course.clicked.connect(self.modify_course)

        self.button_delete_course.clicked.connect(self.delete_course)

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
        self.courses_window_closed.emit()
        event.accept()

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
        if self.comboBox_course_initial.currentIndex() == 0:
            self.label_select_course_initial_error.show()

        elif self.comboBox_course_initial.currentIndex() == 1:
            self.stackedWidget.setCurrentIndex(1)

        elif self.comboBox_course_initial.currentIndex() == 2:
            self.stackedWidget.setCurrentIndex(2)

        elif self.comboBox_course_initial.currentIndex() == 3:
            self.stackedWidget.setCurrentIndex(4)

    def save_new_course(self, courses_dictionary:dict[int, str]) -> None:
        """
        This function saves the new course information to the course database.
        """
        courses_dictionary = courses_dictionary

        if self.lineEdit_add_course_name.text().strip() == "":
            self.label_add_course_error.show()
            self.lineEdit_add_course_name.clear()
            self.lineEdit_add_course_name.setFocus()

        elif self.lineEdit_add_course_name.text().strip() not in courses_dictionary.values():
            self.lineEdit_add_course_name.clear()
            self.label_add_course_error.setText("Course already exists.")
            self.label_add_course_error.show()

        else:
            self.course_id += 1
            self.num_courses += 1

            new_course: Course_Record = {
                'course id': int(self.course_id),
                'course name': self.lineEdit_add_course_name.text(),
                'course assignments': {}
            }
            self.lineEdit_add_course_name.clear()
            self.lineEdit_add_course_name.setFocus()

            self.course_added.emit(new_course)

            if self.num_courses == 1:
                self.activate_menu.emit(True)

    # def activate_main_window_menu(self): ]
    #         self.activate_menu.emit()

    def continue_modify_course(self, course_directory: dict[int, Course_Record]) -> None:
        """
        This function opens the course modification screen and populates it with the existing course record database.
        :param course_directory: Course record database.
        """
        course_directory = course_directory
        if self.comboBox_modify_course.currentIndex() == 0:
            self.label_modify_course_error.show()
        else:
            self.stackedWidget.setCurrentIndex(3)

    def modify_course(self) -> None:
        """
        This function saves the modified course information to the course database.
        """
        if self.lineEdit_modify_course_name.text().strip() == "":
            self.label_modify_course_error.show()
        else:

            modified_course: Course_Record = {
                'course id': int(self.course_id),
                'course name': self.lineEdit_modify_course_name.text(),
                'course assignments': {}
            }

            self.lineEdit_modify_course_name.clear()
            self.lineEdit_modify_course_name.setFocus()

            self.course_modified.emit(modified_course)

    def continue_delete_course(self) -> None:
        """
        This function opens the assignment delete screen and populates it with the existing assignment record database.
        """
        if self.comboBox_delete_course.currentIndex() == 0:
            self.label_delete_course_error.show()
        else:
            self.stackedWidget.setCurrentIndex(5)
            self.label_delete_course_name.setText("")

    def delete_course(self, course_dictionary: dict[int, Course_Record]) -> None:
        """
        This function populates the assignment database for record selection and marks the selected assignment as inactive.
        :param assignment_dictionary: Assignment record database.
        """
        pass

    def back_course(self) -> None:
        """
        This function returns to the main screen in the assignment user interface.
        """
        self.stackedWidget.setCurrentIndex(0)
        self.initial_hide()
