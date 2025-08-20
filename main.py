from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QVBoxLayout, QPushButton, QWidget, 
    QMessageBox, QDialog, QLabel, QSpacerItem, QSizePolicy
)
from PyQt6.QtCore import Qt
import sys
from login_window import LoginWindow
from appointment_module import AppointmentWindow
from medical_record_module import MedicalRecordWindow
from billing_module import BillingWindow
from db_connection import get_connection
from patient_module import PatientWindow

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Main Dashboard")
        self.setFixedSize(600, 400)  # Fixed size for consistency
        self.setStyleSheet("background-color: #f5f5f5;")

        # Main layout
        layout = QVBoxLayout()
        layout.setContentsMargins(40, 40, 40, 40)
        layout.setSpacing(20)

        # Welcome Label
        title_label = QLabel("Welcome to the HealthCare Management System")
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title_label.setStyleSheet("font-size: 16pt; font-weight: bold; color: #333;")
        layout.addWidget(title_label)

        # Spacer
        layout.addSpacerItem(QSpacerItem(20, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding))

        # Buttons
        button_style = """
            QPushButton {
                font-size: 14pt;
                padding: 10px;
                background-color: #4CAF50;
                color: white;
                border-radius: 8px;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
        """

        self.patient_button = QPushButton("Manage Patients")
        self.patient_button.setStyleSheet(button_style)
        self.patient_button.clicked.connect(self.open_patients)

        self.appointment_button = QPushButton("Manage Appointments")
        self.appointment_button.setStyleSheet(button_style)
        self.appointment_button.clicked.connect(self.open_appointments)

        self.medical_record_button = QPushButton("Manage Medical Records")
        self.medical_record_button.setStyleSheet(button_style)
        self.medical_record_button.clicked.connect(self.open_medical_records)

        self.billing_button = QPushButton("Create/View Bills")
        self.billing_button.setStyleSheet(button_style)
        self.billing_button.clicked.connect(self.open_billing)

        layout.addWidget(self.patient_button)
        layout.addWidget(self.appointment_button)
        layout.addWidget(self.medical_record_button)
        layout.addWidget(self.billing_button)

        # Spacer at the bottom
        layout.addSpacerItem(QSpacerItem(20, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding))

        container = QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)

        # DB Connection
        self.db_connection = get_connection()
        if not self.db_connection:
            QMessageBox.critical(self, "Database Connection Error", "Failed to connect to the database.")
            self.close()

    def open_patients(self):
        self.patient_window = PatientWindow()
        self.patient_window.show()

    def open_appointments(self):
        if self.db_connection:
            self.appointment_window = AppointmentWindow(self.db_connection)
            self.appointment_window.show()

    def open_medical_records(self):
        if self.db_connection:
            self.medical_record_window = MedicalRecordWindow(self.db_connection)
            self.medical_record_window.show()

    def open_billing(self):
        if self.db_connection:
            self.billing_window = BillingWindow(self.db_connection)
            self.billing_window.show()

if __name__ == "__main__":
    app = QApplication(sys.argv)

    login_window = LoginWindow()
    if login_window.exec() == QDialog.DialogCode.Accepted:
        main_window = MainWindow()
        main_window.show()
    else:
        sys.exit(1)

    sys.exit(app.exec())
