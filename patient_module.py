# patient_module.py

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QTableWidget, QTableWidgetItem, QPushButton, QLineEdit, QMessageBox, QLabel, QSpacerItem, QSizePolicy
)
from PyQt6.QtCore import Qt
from db_connection import get_connection

class PatientWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Patient Records")
        self.setFixedSize(600, 600)
        self.setStyleSheet("background-color: white; color: black; font-family: Segoe UI;")

        self.layout = QVBoxLayout()
        self.layout.setContentsMargins(30, 20, 30, 20)
        self.layout.setSpacing(12)

        # Title
        title_label = QLabel("Patient Registration")
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title_label.setStyleSheet("font-size: 16pt; font-weight: bold; color: black;")
        self.layout.addWidget(title_label)

        self.layout.addSpacerItem(QSpacerItem(20, 10, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed))

        # Inputs with consistent styling
        self.name_input = self.create_input("Name")
        self.age_input = self.create_input("Age")
        self.gender_input = self.create_input("Gender")
        self.contact_input = self.create_input("Contact")
        self.address_input = self.create_input("Address")

        self.add_button = QPushButton("Add Patient")
        self.add_button.setStyleSheet("""
            QPushButton {
                font-size: 13pt;
                padding: 8px;
                background-color: #007ACC;
                color: white;
                border-radius: 8px;
            }
            QPushButton:hover {
                background-color: #005f99;
            }
        """)
        self.add_button.clicked.connect(self.add_patient)

        self.layout.addWidget(self.add_button)

        # Table to display patients
        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(["Name", "Age", "Gender", "Contact", "Address"])
        self.table.setStyleSheet("""
            QHeaderView::section {
                background-color: #007ACC;
                color: white;
                font-weight: bold;
                padding: 4px;
            }
            QTableWidget {
                font-size: 11pt;
                border: 1px solid #ccc;
            }
            QTableWidgetItem {
                padding: 6px;
            }
        """)
        self.layout.addWidget(self.table)

        self.setLayout(self.layout)
        self.load_patients()

    def create_input(self, placeholder):
        input_field = QLineEdit()
        input_field.setPlaceholderText(placeholder)
        input_field.setStyleSheet("""
            QLineEdit {
                padding: 6px;
                font-size: 11pt;
                border-radius: 6px;
                border: 1px solid #ccc;
                color: black;
            }
        """)
        self.layout.addWidget(input_field)
        return input_field

    def load_patients(self):
        self.table.setRowCount(0)
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT Name, Age, Gender, Contact, Address FROM Patients")
            for row_number, row_data in enumerate(cursor.fetchall()):
                self.table.insertRow(row_number)
                for column_number, data in enumerate(row_data):
                    self.table.setItem(row_number, column_number, QTableWidgetItem(str(data)))
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load patients: {str(e)}")

    def add_patient(self):
        name = self.name_input.text()
        age = self.age_input.text()
        gender = self.gender_input.text()
        contact = self.contact_input.text()
        address = self.address_input.text()

        if not name or not age or not gender or not contact or not address:
            QMessageBox.warning(self, "Missing Info", "Please fill in all fields.")
            return

        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO Patients (Name, Age, Gender, Contact, Address) VALUES (?, ?, ?, ?, ?)",
                (name, age, gender, contact, address)
            )
            conn.commit()
            QMessageBox.information(self, "Success", "Patient added successfully")
            self.load_patients()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to add patient: {str(e)}")
