import sys
import csv
import ast
from PyQt6 import QtCore, QtWidgets
from typing import TypedDict

from assignment_tracker_gui import Ui_Assignment_Tracker

from courses_logic import Courses
from semester_logic import Semester
from assignments_logic import Assignments



class Logic(QtWidgets.QMainWindow, Ui_Assignment_Tracker):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.setFixedSize(self.size())

        # Track open entry windows
        self.main_window_open = False
        self.assignments_window_open = False
        self.courses_window_open = False
        self.semester_window_open = False

        # CSV file name
        self.course_assignments_csv_file_name = ""

        # Initial setup
        self.database_setup()
        # add info to select shown window on stacked widget
        self.actionAssignments.setDisabled(True)
        self.actionCourses.setDisabled(True)
        self.actionView_Assignments.setDisabled(True)
        self.actionView_Week.setDisabled(True)

        self.actionAssignments.triggered.connect(self.assignments)
        self.actionCourses.triggered.connect(self.courses)
        self.actionSemester.triggered.connect(self.semester)
        self.actionClose.triggered.connect(self.close)

    def closeEvent(self, event) -> None:
        """
        This function sends a request to close all open windows when main window is closed.
        :param event: Event that triggered when the main window is closed.
        """
        self.main_window_closed()
        event.accept()

    def main_window_closed(self) -> None:
        """
        This function closes all open windows when the main window is closed.
        """

        # Close assignments window when main window closes.
        if self.assignments_window_open:
            self.assignments_window.destroy()

        # Close courses window when main window closes.
        if self.courses_window_open:
            self.courses_window.destroy()

        # Close semester window when main window closes.
        if self.semester_window_open:
            self.semester_window.destroy()

    def database_setup(self) -> None:
        """
        This function creates blank databases to load CSV file data into for the grade book to run.
        """

        self.main_semester_database = {}

        num_courses = 0

        # Assignment database.
        # self.assignment_dictionary = {}
        # self.main_semester_database['assignments'] = self.assignment_dictionary
        # self.assignment_dictionary_keys = list()
        # self.assignment_dictionary_max_id = 0

        # Course database
        self.courses_dictionary = {}
        self.main_semester_database['courses'] = self.courses_dictionary
        self.courses_dictionary_keys = list()
        self.courses_dictionary_max_id = 0

        self.semester_dictionary = {}

        # User selected view
        self.view_selected = 'assignments'

    def assignments_window_closed(self) -> None:
        """
        This function updates the window tracking variable for the assignments window.
        """
        self.assignments_window_open = False

    def courses_window_closed(self) -> None:
        """
        This function updates the window tracking variable for the courses window.
        """
        self.courses_window_open = False

    def semester_window_closed(self) -> None:
        """
        This function updates the window tracking variable for the semester window.
        """
        self.semester_window_open = False

    def read_assignment_tracker_data(self) -> None:
        """
        This function reads the assignment tracker data from CSV file.
        """
        course_dict_keys = ['course id', 'course name', 'course assignments']

        try:
            with open(self.course_assignments_csv_file_name, "x", newline="", encoding="utf-8") as csv_read_file:

                csv_read_semester_data = csv.writer(csv_read_file, delimiter=",")

                csv_read_semester_data.writerow([self.course_assignments_csv_file_name])
                csv_read_semester_data.writerow(course_dict_keys)

                for course in self.courses_dictionary.values():
                    row = [course[key] for key in course_dict_keys]
                    csv_read_semester_data.writerow(row)


        except FileExistsError:
            print(self.main_semester_database)
            with open(self.course_assignments_csv_file_name, "r", newline="", encoding="utf-8") as csv_read_file:

                csv_read_semester_data = csv.reader(csv_read_file, delimiter=",")

                rows = list(csv_read_semester_data)
                semester_info = rows[0]

                # next(csv_read_semester_data)

                # csv_read_semester_data =
                csv_reader = csv.DictReader(csv_read_file, delimiter=",")
                self.main_semester_database.clear()
                self.main_semester_database['semester'] = semester_info

                for course in csv_reader:
                    self.courses_dictionary[int(course['course id'])] = course
                    self.courses_dictionary_keys.append(int(course['course id']))
                    course['course id'] = int(course['course id'])
                    course['course name'] = course['course name']
                    course_assignments = course.get('course assignments', '').strip()
                    course['course assignments'] = ast.literal_eval(course_assignments) if course_assignments else {}

                for course in self.courses_dictionary:
                    print(course)
                    self.main_semester_database['courses'][course] = self.courses_dictionary[course]
                    print(self.main_semester_database)
            # CSV file setup
            # Header = Fall 2027 Assignment Tracker
            # 'semester info','semester','semester start date','semester end date'
            # 'courses','course 1','course 2','course 3'
            # 'course id','assignment id','assignment name','due date','active status','completion status'

            # for assignment in csv_reader:
            #     self.main_semester_database['assignments']['course'] assignment
                print(self.main_semester_database)
                # print(self.main_semester_database['courses'])
                # if self.main_semester_database['courses'] == {}:
                #    pass
                # else:
                #     self.activate_menu(True)



        finally:
            pass


    def semester_saved(self, semester_info: dict[str, str]) -> None:
        self.main_semester_database['semester'] = semester_info
        self.semester_window.window_title.connect(self.update_window_title)
        self.semester_window.window_title.connect(self.read_assignment_tracker_data)

    def course_added(self, course_info: dict[str, str]) -> None:
        course_info = course_info
        course_id = course_info['course id']
        self.courses_dictionary[course_id] = course_info
        self.main_semester_database['courses'][course_id] = course_info
        self.write_csv_data()

    def update_window_title(self, window_title: str) -> None:
        """
        This function sets the assignment tracker window title and enables menu options that were unavailable before a semester was created.
        :param window_title: assignment tracker window title.
        """
        self.setWindowTitle(window_title)
        self.course_assignments_csv_file_name = window_title

        # Makes menu options selectable with open grade book.
        self.actionCourses.setDisabled(False)

    def activate_menu(self, activate_menu: bool) -> None:
        if activate_menu:
            self.actionAssignments.setDisabled(False)
            self.actionView_Assignments.setDisabled(False)
            self.actionView_Week.setDisabled(False)

    def write_csv_data(self) -> None:
        """
        This function writes the student database to a csv file.
        """

        student_dict_keys = ['student id', 'first name', 'last name', 'birthdate', 'grade level',
                     'gender', 'notes', 'status', 'grades']
        course_dict_keys = ['course id', 'course name', 'course assignments']

        # Header = Fall 2027 Assignment Tracker
        # 'semester info','semester','semester start date','semester end date'
        # 'courses','course 1','course 2','course 3'
        # 'course id','assignment id','assignment name','due date','active status','completion status'

        with open(self.course_assignments_csv_file_name, 'w', encoding="utf-8") as semester_csv_write_file:
            csv_writer = csv.writer(semester_csv_write_file, delimiter=",")

            csv_writer.writerow([self.course_assignments_csv_file_name])
            csv_writer.writerow(course_dict_keys)

            for course in self.courses_dictionary.values():
                row = [course[key] for key in course_dict_keys]
                csv_writer.writerow(row)











    def assignments(self, ):
        if self.assignments_window_open == False:
            self.assignments_window = Assignments(self.courses_dictionary)
            self.assignments_window_open = True
            self.assignments_window.show()
            self.assignments_window.assignment_window_closed.connect(self.assignments_window_closed)
        else:
            self.assignments_window.raise_()
            self.assignments_window.activateWindow()

    def courses(self):
        if self.courses_window_open == False:
            self.courses_window = Courses()

            self.courses_window.activate_menu.connect(self.activate_menu)
            self.courses_window.course_added.connect(self.course_added)
            self.courses_window.courses_window_closed.connect(self.courses_window_closed)

            self.courses_window_open = True
            self.courses_window.show()
        else:
            self.courses_window.raise_()
            self.courses_window.activateWindow()

    def semester(self):
        if self.semester_window_open == False:
            self.semester_window = Semester()

            self.semester_window.semester_info.connect(self.semester_saved)
            self.semester_window.window_title.connect(self.update_window_title)
            self.semester_window.semester_window_closed.connect(self.semester_window_closed)

            self.semester_window_open = True
            self.semester_window.show()
        else:
            self.semester_window.raise_()
            self.semester_window.activateWindow()






if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = Logic()
    window.show()
    sys.exit(app.exec())