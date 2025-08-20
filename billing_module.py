from PyQt6.QtWidgets import QWidget, QLineEdit, QPushButton, QVBoxLayout, QComboBox, QLabel, QDateEdit, QMessageBox
from PyQt6.QtCore import Qt

class BillingWindow(QWidget):
    def __init__(self, db_connection):
        super().__init__()
        self.setWindowTitle("Create and View Bills")
        self.db_connection = db_connection  # Store the passed database connection
        
        layout = QVBoxLayout()
        layout.setContentsMargins(30, 20, 30, 20)
        layout.setSpacing(12)

        # Title
        title_label = QLabel("Billing Information")
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title_label.setStyleSheet("font-size: 16pt; font-weight: bold; color: black;")
        layout.addWidget(title_label)

        # Patient dropdown
        self.patient_dropdown = QComboBox()
        self.load_patients()

        # Inputs for billing fields
        self.amount_input = QLineEdit()
        self.amount_input.setPlaceholderText("Amount")
        self.billing_date_input = QDateEdit()

        # Save button
        self.save_button = QPushButton("Create Bill")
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
        self.save_button.clicked.connect(self.create_bill)

        # Add all widgets to layout
        layout.addWidget(QLabel("Select Patient"))
        layout.addWidget(self.patient_dropdown)
        layout.addWidget(QLabel("Bill Amount"))
        layout.addWidget(self.amount_input)
        layout.addWidget(QLabel("Billing Date"))
        layout.addWidget(self.billing_date_input)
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
            QComboBox, QLineEdit, QDateEdit {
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
            QDateEdit {
                height: 35px;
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
        self.setFixedSize(600, 400) 

    def load_patients(self):
        """Load patients from the database into the dropdown."""
        try:
            cursor = self.db_connection.cursor()
            cursor.execute("SELECT PatientID, Name FROM Patients")
            for row in cursor.fetchall():
                self.patient_dropdown.addItem(row.Name, row.PatientID)
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load patients: {str(e)}")

    def create_bill(self):
        """Create a new bill for a selected patient."""
        patient_id = self.patient_dropdown.currentData()
        amount = self.amount_input.text()
        billing_date = self.billing_date_input.date().toString('yyyy-MM-dd')

        try:
            cursor = self.db_connection.cursor()
            cursor.execute(
                "INSERT INTO Bills (PatientID, Amount, BillingDate) VALUES (?, ?, ?)",
                (patient_id, amount, billing_date)
            )
            self.db_connection.commit()
            QMessageBox.information(self, "Success", "Bill created successfully!")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to create bill: {str(e)}")
