import sys
import pyodbc
from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QTableWidget, QTableWidgetItem,
    QMessageBox, QStackedWidget
)
from PyQt6.QtGui import QColor

# --- Loading Screen ---
class LoadingScreen(QWidget):
    def __init__(self, switch_to_student_manager):
        super().__init__()
        layout = QVBoxLayout()
        self.setLayout(layout)

        label = QLabel("Connecting to localhost SQL Server...")
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(label)

        # Simulate loading
        QTimer.singleShot(2000, switch_to_student_manager)

class StudentManager(QWidget):
    def __init__(self):
        super().__init__()
        self.db = self.connect_to_db()
        self.create_table()

        self.layout = QVBoxLayout()
        self.setLayout(self.layout)

        # Create the form layout (aligned)
        self.form_layout = QVBoxLayout()

        # Create input fields
        self.roll_input = QLineEdit()
        self.name_input = QLineEdit()
        self.dept_input = QLineEdit()
        self.year_input = QLineEdit()

        # Placeholder text (better contrast)
        self.roll_input.setPlaceholderText("Roll No")
        self.name_input.setPlaceholderText("Name")
        self.dept_input.setPlaceholderText("Department")
        self.year_input.setPlaceholderText("Year")

        # Set styling for input fields
        self.apply_input_styles(self.roll_input)
        self.apply_input_styles(self.name_input)
        self.apply_input_styles(self.dept_input)
        self.apply_input_styles(self.year_input)

        # Add widgets to the form layout
        self.form_layout.addWidget(self.roll_input)
        self.form_layout.addWidget(self.name_input)
        self.form_layout.addWidget(self.dept_input)
        self.form_layout.addWidget(self.year_input)

        # Create table for students
        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(["ID", "Roll No", "Name", "Department", "Year"])

        # Set table styles
        self.apply_table_styles()

        # Create buttons
        self.add_btn = QPushButton("Add")
        self.update_btn = QPushButton("Update")
        self.delete_btn = QPushButton("Delete")
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Search...")

        # Set button styles
        self.apply_button_styles(self.add_btn)
        self.apply_button_styles(self.update_btn)
        self.apply_button_styles(self.delete_btn)

        # Search input styling
        self.apply_input_styles(self.search_input)

        # Button layout
        self.btn_layout = QHBoxLayout()
        self.btn_layout.addWidget(self.add_btn)
        self.btn_layout.addWidget(self.update_btn)
        self.btn_layout.addWidget(self.delete_btn)
        self.btn_layout.addWidget(self.search_input)

        # Add form, table, and buttons to main layout
        self.layout.addLayout(self.form_layout)
        self.layout.addWidget(self.table)
        self.layout.addLayout(self.btn_layout)

        # Connect actions
        self.add_btn.clicked.connect(self.add_student)
        self.update_btn.clicked.connect(self.update_student)
        self.delete_btn.clicked.connect(self.delete_student)
        self.search_input.textChanged.connect(self.search_students)
        self.load_students()
        self.table.cellClicked.connect(self.load_selected_row)


    def load_students(self, filter_text=""):
        cursor = self.db.cursor()
        if filter_text:
            query = """SELECT * FROM students WHERE name LIKE ? OR roll_no LIKE ? OR department LIKE ?"""
            like = f"%{filter_text}%"
            cursor.execute(query, (like, like, like))
        else:
            cursor.execute("SELECT * FROM students")

        rows = cursor.fetchall()
        self.table.setRowCount(len(rows))
        for i, row in enumerate(rows):
            for j, val in enumerate(row):
                self.table.setItem(i, j, QTableWidgetItem(str(val)))

    def apply_input_styles(self, widget):
        widget.setStyleSheet("""
            background-color: #3C3C3C;  /* Slightly lighter background */
            color: #FFEB3B;  /* Soft yellow text */
            border: 1px solid #7C7C7C;  /* Lighter border */
            padding: 5px;
            border-radius: 5px;
        """)

    def apply_button_styles(self, button):
        button.setStyleSheet("""
            background-color: #009688;  /* Teal background */
            color: white;
            border: 1px solid #00796B;  /* Darker teal border */
            padding: 10px;
            border-radius: 5px;
            font-size: 14px;
        """)
        button.setCursor(Qt.CursorShape.PointingHandCursor)

    def apply_table_styles(self):
        self.table.setStyleSheet("""
            background-color: #263238;  /* Dark grey background */
            color: #E0E0E0;  /* Light grey text */
            border: 1px solid #37474F;  /* Dark grey border */
            gridline-color: #546E7A;  /* Slightly lighter grey gridlines */
        """)

        # Styling for the header
        self.table.horizontalHeader().setStyleSheet("""
            background-color: #00796B;  /* Teal header */
            color: white;
            border: none;
        """)

        # Styling for cells
        self.table.setStyleSheet("""
            QTableWidget::item {
                border-bottom: 1px solid #546E7A;
                padding: 5px;
                color: #B0BEC5;  /* Soft grey text */
            }
        """)

        self.table.setAlternatingRowColors(True)
        self.table.setStyleSheet("""
            QTableWidget {
                alternate-background-color: #37474F;  /* Slightly lighter dark background for rows */
                background-color: #263238;  /* Consistent dark background */
            }
        """)

    def connect_to_db(self):
        try:
            conn = pyodbc.connect(
                r'DRIVER={ODBC Driver 17 for SQL Server};'
                r'SERVER=103.207.1.91;'
                r'DATABASE=CSE9490;'
                r'Trusted_Connection=yes;'
            )
            return conn
        except pyodbc.Error as e:
            QMessageBox.critical(self, "DB Error", str(e))
            sys.exit()

    def create_table(self):
        cursor = self.db.cursor()
        cursor.execute(""" 
            IF NOT EXISTS (SELECT * FROM sysobjects WHERE name='students' AND xtype='U') 
            CREATE TABLE students (
                id INT IDENTITY(1,1) PRIMARY KEY,
                roll_no NVARCHAR(50) UNIQUE NOT NULL,
                name NVARCHAR(100) NOT NULL,
                department NVARCHAR(100) NOT NULL,
                year INT
            )
        """)
        self.db.commit()

    def load_students(self, filter_text=""):
        cursor = self.db.cursor()
        if filter_text:
            query = """SELECT * FROM students WHERE name LIKE ? OR roll_no LIKE ? OR department LIKE ?"""
            like = f"%{filter_text}%"
            cursor.execute(query, (like, like, like))
        else:
            cursor.execute("SELECT * FROM students")

        rows = cursor.fetchall()
        self.table.setRowCount(len(rows))
        for i, row in enumerate(rows):
            for j, val in enumerate(row):
                self.table.setItem(i, j, QTableWidgetItem(str(val)))

    def add_student(self):
        roll, name, dept, year = self.roll_input.text(), self.name_input.text(), self.dept_input.text(), self.year_input.text()
        if not all([roll, name, dept, year]):
            QMessageBox.warning(self, "Input", "All fields are required.")
            return
        try:
            cursor = self.db.cursor()
            cursor.execute("INSERT INTO students (roll_no, name, department, year) VALUES (?, ?, ?, ?)",
                           (roll, name, dept, int(year)))
            self.db.commit()
            self.clear_inputs()
            self.load_students()
        except pyodbc.IntegrityError:
            QMessageBox.warning(self, "Duplicate", "Roll number already exists.")


    def delete_student(self):
        row = self.table.currentRow()
        if row == -1:
            QMessageBox.warning(self, "Select", "Pick a row to delete.")
            return
        student_id = int(self.table.item(row, 0).text())
        confirm = QMessageBox.question(self, "Delete", "Sure?", QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        if confirm == QMessageBox.StandardButton.Yes:
            cursor = self.db.cursor()
            cursor.execute("DELETE FROM students WHERE id=?", (student_id,))
            self.db.commit()
            self.clear_inputs()
            self.load_students()

    def search_students(self):
        self.load_students(self.search_input.text())

    def load_selected_row(self, row, column):
        self.roll_input.setText(self.table.item(row, 1).text())
        self.name_input.setText(self.table.item(row, 2).text())
        self.dept_input.setText(self.table.item(row, 3).text())
        self.year_input.setText(self.table.item(row, 4).text())


    def update_student(self):
        """Update students record with edited data"""
        row = self.table.currentRow()
        if row == -1:
            QMessageBox.warning(self, "Select", "Pick a row to update.")
            return

        student_id = int(self.table.item(row, 0).text())  # Get the ID from the table
        roll, name, dept, year = self.roll_input.text(), self.name_input.text(), self.dept_input.text(), self.year_input.text()

        if not all([roll, name, dept, year]):
            QMessageBox.warning(self, "Input", "All fields are required.")
            return

        cursor = self.db.cursor()
        try:
            cursor.execute("""
                UPDATE students
                SET roll_no = ?, name = ?, department = ?, year = ?
                WHERE id = ?
            """, (roll, name, dept, int(year), student_id))
            self.db.commit()
            self.clear_inputs()
            self.load_students()
        except pyodbc.IntegrityError:
            QMessageBox.warning(self, "Duplicate", "Roll number already exists.")
            
    def clear_inputs(self):
        self.roll_input.clear()
        self.name_input.clear()
        self.dept_input.clear()
        self.year_input.clear()

# --- Main App ---
class App(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Student Manager App")
        self.setGeometry(200, 100, 900, 500)

        self.layout = QVBoxLayout()
        self.setLayout(self.layout)

        self.stack = QStackedWidget()
        self.layout.addWidget(self.stack)

        # Switch directly to StudentManager after loading screen
        self.loading_screen = LoadingScreen(self.show_student_manager)
        self.student_manager = StudentManager()

        self.stack.addWidget(self.loading_screen)  # index 0
        self.stack.addWidget(self.student_manager) # index 1

        self.stack.setCurrentIndex(0)

    def show_student_manager(self):
        self.stack.setCurrentIndex(1)

# --- Run ---
if __name__ == "__main__":
    app = QApplication(sys.argv)
    main_app = App()
    main_app.show()
    sys.exit(app.exec())
