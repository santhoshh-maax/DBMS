from PyQt6.QtWidgets import QWidget, QLineEdit, QTextEdit, QPushButton, QVBoxLayout, QComboBox, QLabel, QDateEdit, QMessageBox
from PyQt6.QtCore import Qt

class MedicalRecordWindow(QWidget):
    def __init__(self, db_connection):
        super().__init__()
        self.setWindowTitle("Medical Records")
        self.db_connection = db_connection  # Store the passed database connection

        layout = QVBoxLayout()
        layout.setContentsMargins(30, 20, 30, 20)
        layout.setSpacing(12)

        # Title
        title_label = QLabel("Medical Record Entry")
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title_label.setStyleSheet("font-size: 16pt; font-weight: bold; color: black;")
        layout.addWidget(title_label)

        # Patient dropdown
        self.patient_dropdown = QComboBox()
        self.load_patients()

        # Inputs for medical record fields
        self.visit_date_input = QDateEdit()
        self.diagnosis_input = QTextEdit()
        self.diagnosis_input.setPlaceholderText("Enter diagnosis details")
        self.prescription_input = QTextEdit()
        self.prescription_input.setPlaceholderText("Enter prescription details")
        self.doctor_name_input = QLineEdit()
        self.doctor_name_input.setPlaceholderText("Doctor's Name")
        self.notes_input = QTextEdit()
        self.notes_input.setPlaceholderText("Additional Notes")

        # Save button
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

        # Add all widgets to layout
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

        # Add CSS-like style
        self.setStyleSheet("""
            QWidget {
                background-color: white;
                color: black;
                font-family: Segoe UI;
                font-size: 14px;
            }
            QLabel {
                font-weight: bold;
                margin-bottom: 5px;
                color: black;
            }
            QComboBox, QLineEdit, QTextEdit {
                margin-bottom: 10px;
                padding: 8px;
                border: 1px solid #ccc;
                border-radius: 6px;
                font-size: 14px;
            }
            QComboBox {
                height: 35px;
            }
            QLineEdit {
                height: 35px;
            }
            QTextEdit {
                min-height: 100px;
                max-height: 150px;
            }
            QPushButton {
                background-color: #007ACC;
                color: white;
                font-weight: bold;
                border: none;
                border-radius: 6px;
                padding: 10px;
                font-size: 16px;
                cursor: pointer;
            }
            QPushButton:hover {
                background-color: #005f99;
            }
        """)
        self.setFixedSize(700,700) 

    def load_patients(self):
        """Load patients from the database into the dropdown."""
        try:
            cursor = self.db_connection.cursor()
            cursor.execute("SELECT PatientID, Name FROM Patients")
            for row in cursor.fetchall():
                self.patient_dropdown.addItem(row.Name, row.PatientID)
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load patients: {str(e)}")

    def save_medical_record(self):
        """Save a new medical record to the database."""
        patient_id = self.patient_dropdown.currentData()
        visit_date = self.visit_date_input.date().toString('yyyy-MM-dd')
        diagnosis = self.diagnosis_input.toPlainText()
        prescription = self.prescription_input.toPlainText()
        doctor_name = self.doctor_name_input.text()
        notes = self.notes_input.toPlainText()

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
