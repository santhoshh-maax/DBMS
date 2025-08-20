from PyQt6.QtWidgets import (
    QWidget, QLineEdit, QTextEdit, QPushButton, QVBoxLayout, QComboBox,
    QLabel, QDateEdit, QMessageBox, QSpacerItem, QSizePolicy
)
from PyQt6.QtCore import Qt

class AppointmentWindow(QWidget):
    def __init__(self, db_connection):
        super().__init__()
        self.setWindowTitle("Medical Records")
        self.setFixedSize(600, 700)
        self.setStyleSheet("background-color: white; color: black; font-family: Segoe UI;")

        self.db_connection = db_connection

        layout = QVBoxLayout()
        layout.setContentsMargins(30, 20, 30, 20)
        layout.setSpacing(12)

        # Title
        title = QLabel("Medical Record Entry")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("font-size: 16pt; font-weight: bold;")
        layout.addWidget(title)

        layout.addSpacerItem(QSpacerItem(20, 10, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed))

        self.patient_dropdown = QComboBox()
        self.patient_dropdown.setStyleSheet("""
            QComboBox {
                padding: 6px;
                font-size: 11pt;
                border-radius: 6px;
                border: 1px solid #ccc;
            }
        """)
        self.load_patients()

        self.visit_date_input = QDateEdit()
        self.visit_date_input.setStyleSheet("""
            QDateEdit {
                padding: 6px;
                font-size: 11pt;
                border-radius: 6px;
                border: 1px solid #ccc;
            }
        """)

        self.diagnosis_input = self.create_text_edit("Enter diagnosis details")
        self.prescription_input = self.create_text_edit("Enter prescription details")
        self.notes_input = self.create_text_edit("Additional Notes")
        self.doctor_name_input = self.create_line_edit("Doctor's Name")

        self.save_button = QPushButton("Save Medical Record")
        self.save_button.setStyleSheet("""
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
        self.save_button.clicked.connect(self.save_medical_record)

        # Add widgets to layout
        layout.addWidget(QLabel("Select Patient"))
        layout.addWidget(self.patient_dropdown)

        layout.addWidget(QLabel("Visit Date"))
        layout.addWidget(self.visit_date_input)

        layout.addWidget(QLabel("Diagnosis"))
        layout.addWidget(self.diagnosis_input)

        layout.addWidget(QLabel("Prescription"))
        layout.addWidget(self.prescription_input)

        layout.addWidget(QLabel("Doctor's Name"))
        layout.addWidget(self.doctor_name_input)

        layout.addWidget(QLabel("Notes"))
        layout.addWidget(self.notes_input)

        layout.addWidget(self.save_button)

        self.setLayout(layout)

    def create_line_edit(self, placeholder):
        le = QLineEdit()
        le.setPlaceholderText(placeholder)
        le.setStyleSheet("""
            QLineEdit {
                padding: 6px;
                font-size: 11pt;
                border-radius: 6px;
                border: 1px solid #ccc;
            }
        """)
        return le

    def create_text_edit(self, placeholder):
        te = QTextEdit()
        te.setPlaceholderText(placeholder)
        te.setStyleSheet("""
            QTextEdit {
                padding: 6px;
                font-size: 11pt;
                border-radius: 6px;
                border: 1px solid #ccc;
            }
        """)
        return te

    def load_patients(self):
        try:
            cursor = self.db_connection.cursor()
            cursor.execute("SELECT PatientID, Name FROM Patients")
            for row in cursor.fetchall():
                self.patient_dropdown.addItem(row.Name, row.PatientID)
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load patients: {str(e)}")

    def save_medical_record(self):
        patient_id = self.patient_dropdown.currentData()
        visit_date = self.visit_date_input.date().toString('yyyy-MM-dd')
        diagnosis = self.diagnosis_input.toPlainText()
        prescription = self.prescription_input.toPlainText()
        doctor_name = self.doctor_name_input.text()
        notes = self.notes_input.toPlainText()

        if not diagnosis or not prescription or not doctor_name:
            QMessageBox.warning(self, "Missing Fields", "Please fill in all required fields.")
            return

        try:
            cursor = self.db_connection.cursor()
            cursor.execute(
                "INSERT INTO MedicalRecords (PatientID, VisitDate, Diagnosis, Prescription, DoctorName, Notes) "
                "VALUES (?, ?, ?, ?, ?, ?)",
                (patient_id, visit_date, diagnosis, prescription, doctor_name, notes)
            )
            self.db_connection.commit()
            QMessageBox.information(self, "Success", "Medical record saved successfully!")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to save medical record: {str(e)}")
