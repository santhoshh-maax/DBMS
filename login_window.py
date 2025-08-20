from PyQt6.QtWidgets import (
    QDialog, QVBoxLayout, QPushButton, QLineEdit, QLabel, QMessageBox, QSpacerItem, QSizePolicy
)
from PyQt6.QtCore import Qt
from db_connection import get_connection

class LoginWindow(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Login")
        self.setFixedSize(500, 400)
        self.setStyleSheet("background-color: white; color: black; font-family: Segoe UI;")

        layout = QVBoxLayout()
        layout.setContentsMargins(40, 30, 40, 30)
        layout.setSpacing(15)

        # Title
        title_label = QLabel("Login to Your Account")
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title_label.setStyleSheet("font-size: 16pt; font-weight: bold; color: black;")
        layout.addWidget(title_label)

        layout.addSpacerItem(QSpacerItem(20, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed))

        # Username
        self.username_label = QLabel("Username:")
        self.username_label.setStyleSheet("font-size: 12pt;")
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Enter username")
        self.username_input.setStyleSheet("""
            padding: 6px;
            font-size: 11pt;
            border-radius: 6px;
            border: 1px solid #ccc;
            color: black;
        """)

        # Password
        self.password_label = QLabel("Password:")
        self.password_label.setStyleSheet("font-size: 12pt;")
        self.password_input = QLineEdit()
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
        self.password_input.setPlaceholderText("Enter password")
        self.password_input.setStyleSheet("""
            padding: 6px;
            font-size: 11pt;
            border-radius: 6px;
            border: 1px solid #ccc;
            color: black;
        """)

        # Login Button
        self.login_button = QPushButton("Login")
        self.login_button.setStyleSheet("""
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
        self.login_button.clicked.connect(self.check_login)

        # Add widgets to layout
        layout.addWidget(self.username_label)
        layout.addWidget(self.username_input)
        layout.addWidget(self.password_label)
        layout.addWidget(self.password_input)
        layout.addSpacerItem(QSpacerItem(20, 10, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed))
        layout.addWidget(self.login_button)

        self.setLayout(layout)
        self.accepted = False

    def check_login(self):
        username = self.username_input.text()
        password = self.password_input.text()

        if self.authenticate_user(username, password):
            self.accepted = True
            self.accept()
        else:
            QMessageBox.warning(self, "Login Failed", "Invalid username or password.")
            self.accepted = False
            self.reject()

    def authenticate_user(self, username, password):
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT Password FROM Users WHERE Username = ?", (username,))
            row = cursor.fetchone()

            if row and row[0] == password:
                return True
            return False
        except Exception as e:
            print(f"Error authenticating user: {str(e)}")
            return False

    def is_logged_in(self):
        return self.accepted
