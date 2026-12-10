
import sys
import re

from Application_API.email_api import send_email
from Application_API.sms_api import send_sms

from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QFormLayout,
    QTabWidget,
    QLabel,
    QLineEdit,
    QTextEdit,
    QPushButton,
    QMessageBox,
    QGroupBox
)

from PySide6.QtCore import Qt


class SMSEmailWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("SIA2 Utilities - SMS and Email")
        self.setFixedSize(600, 650)

        self.setup_ui()

    # ==========================================
    # CREATE GUI
    # ==========================================

    def setup_ui(self):

        main_layout = QVBoxLayout(self)

        title = QLabel("SMS and Email Utility")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        title.setStyleSheet("""
            font-size: 24px;
            font-weight: bold;
            color: #135097;
            padding: 15px;
        """)

        description = QLabel(
            "Compose and send SMS messages and emails."
        )
        description.setAlignment(Qt.AlignmentFlag.AlignCenter)

        main_layout.addWidget(title)
        main_layout.addWidget(description)

        self.tabs = QTabWidget()

        self.setup_sms_tab()
        self.setup_email_tab()

        main_layout.addWidget(self.tabs)

        # BACK TO HOME BUTTON

        self.back_button = QPushButton("Home")
        self.back_button.setFixedSize(146, 30)

        self.back_button.setStyleSheet("""
            QPushButton {
                background-color: #292929;
                color: white;
                border: 1px solid #3B3B3B;
                border-radius: 6px;
                font-size: 14px;
                padding: 4px;
            }

            QPushButton:hover {
                background-color: #383838;
                border: 1px solid #505050;
            }

            QPushButton:pressed {
                background-color: #202020;
            }
        """)

        main_layout.addWidget(
            self.back_button,
            alignment=Qt.AlignmentFlag.AlignRight
        )

    # ==========================================
    # SMS TAB
    # ==========================================

    def setup_sms_tab(self):

        sms_widget = QWidget()
        layout = QVBoxLayout(sms_widget)

        group = QGroupBox("SMS Composer")
        form = QFormLayout(group)

        self.sms_number = QLineEdit()
        self.sms_number.setPlaceholderText(
            "09XXXXXXXXX or +639XXXXXXXXX"
        )

        self.sms_message = QTextEdit()
        self.sms_message.setPlaceholderText(
            "Type your SMS message here..."
        )
        self.sms_message.setMaximumHeight(180)

        form.addRow("Mobile Number:", self.sms_number)
        form.addRow("Message:", self.sms_message)

        layout.addWidget(group)

        button_layout = QHBoxLayout()

        self.sms_clear_button = QPushButton("Clear")
        self.sms_send_button = QPushButton("Send SMS")

        self.sms_send_button.setStyleSheet("""
            QPushButton {
                background-color: #135097;
                color: white;
                padding: 10px;
                font-weight: bold;
                border-radius: 5px;
            }
        """)

        button_layout.addWidget(self.sms_clear_button)
        button_layout.addWidget(self.sms_send_button)

        layout.addLayout(button_layout)
        layout.addStretch()

        self.sms_send_button.clicked.connect(
            self.send_sms_message
        )

        self.sms_clear_button.clicked.connect(
            self.clear_sms
        )

        self.tabs.addTab(sms_widget, "SMS")

    # ==========================================
    # EMAIL TAB
    # ==========================================

    def setup_email_tab(self):

        email_widget = QWidget()
        layout = QVBoxLayout(email_widget)

        group = QGroupBox("Email Composer")
        form = QFormLayout(group)

        self.email_recipient = QLineEdit()
        self.email_recipient.setPlaceholderText(
            "Enter recipient email"
        )

        self.email_subject = QLineEdit()
        self.email_subject.setPlaceholderText(
            "Enter email subject"
        )

        self.email_message = QTextEdit()
        self.email_message.setPlaceholderText(
            "Write your email message here..."
        )
        self.email_message.setMaximumHeight(180)

        form.addRow("Recipient:", self.email_recipient)
        form.addRow("Subject:", self.email_subject)
        form.addRow("Message:", self.email_message)

        layout.addWidget(group)

        button_layout = QHBoxLayout()

        self.email_clear_button = QPushButton("Clear")
        self.email_send_button = QPushButton("Send Email")

        self.email_send_button.setStyleSheet("""
            QPushButton {
                background-color: #135097;
                color: white;
                padding: 10px;
                font-weight: bold;
                border-radius: 5px;
            }
        """)

        button_layout.addWidget(self.email_clear_button)
        button_layout.addWidget(self.email_send_button)

        layout.addLayout(button_layout)
        layout.addStretch()

        self.email_send_button.clicked.connect(
            self.send_email_message
        )

        self.email_clear_button.clicked.connect(
            self.clear_email
        )

        self.tabs.addTab(email_widget, "Email")

    # ==========================================
    # ACTUAL SMS SENDING - UNISMS
    # ==========================================

    def send_sms_message(self):

        number = self.sms_number.text().strip()
        message = self.sms_message.toPlainText().strip()

        if not number or not message:

            QMessageBox.warning(
                self,
                "Missing Information",
                "Please enter a mobile number and message."
            )
            return

        # Philippine mobile number validation
        phone_pattern = r"^(09\d{9}|\+639\d{9})$"

        if not re.fullmatch(phone_pattern, number):

            QMessageBox.warning(
                self,
                "Invalid Number",
                "Enter a valid Philippine mobile number:\n\n"
                "09XXXXXXXXX or +639XXXXXXXXX"
            )
            return

        if len(message) > 670:

            QMessageBox.warning(
                self,
                "Message Too Long",
                "SMS messages must not exceed 670 characters."
            )
            return

        self.sms_send_button.setEnabled(False)
        self.sms_send_button.setText("Sending...")

        try:

            success, result = send_sms(number, message)

            if success:

                QMessageBox.information(
                    self,
                    "SMS Submitted",
                    result +
                    "\n\nThe message has been accepted for processing. "
                    "Check its delivery status in your UniSMS dashboard."
                )

                self.sms_message.clear()

            else:

                QMessageBox.critical(
                    self,
                    "SMS Sending Failed",
                    result
                )

        except Exception as error:

            QMessageBox.critical(
                self,
                "SMS Error",
                str(error)
            )

        finally:

            self.sms_send_button.setEnabled(True)
            self.sms_send_button.setText("Send SMS")

    # ==========================================
    # ACTUAL EMAIL SENDING - EMAILJS
    # ==========================================

    def send_email_message(self):

        recipient = self.email_recipient.text().strip()
        subject = self.email_subject.text().strip()
        message = self.email_message.toPlainText().strip()

        if not recipient or not subject or not message:

            QMessageBox.warning(
                self,
                "Missing Information",
                "Please complete all email fields."
            )
            return

        email_pattern = r"^[\w.+-]+@[\w.-]+\.[a-zA-Z]{2,}$"

        if not re.fullmatch(email_pattern, recipient):

            QMessageBox.warning(
                self,
                "Invalid Email",
                "Please enter a valid email address."
            )
            return

        self.email_send_button.setEnabled(False)
        self.email_send_button.setText("Sending...")

        try:

            success, result = send_email(
                recipient,
                subject,
                message
            )

            if success:

                QMessageBox.information(
                    self,
                    "Email Sent",
                    f"Email successfully sent!\n\n"
                    f"Recipient: {recipient}\n"
                    f"Subject: {subject}"
                )

                self.email_message.clear()

            else:

                QMessageBox.critical(
                    self,
                    "Email Sending Failed",
                    result
                )

        except Exception as error:

            QMessageBox.critical(
                self,
                "Email Error",
                str(error)
            )

        finally:

            self.email_send_button.setEnabled(True)
            self.email_send_button.setText("Send Email")

    # ==========================================
    # CLEAR SMS
    # ==========================================

    def clear_sms(self):

        self.sms_number.clear()
        self.sms_message.clear()

    # ==========================================
    # CLEAR EMAIL
    # ==========================================

    def clear_email(self):

        self.email_recipient.clear()
        self.email_subject.clear()
        self.email_message.clear()


# ==========================================
# RUN INDEPENDENTLY
# ==========================================

if __name__ == "__main__":

    app = QApplication(sys.argv)

    window = SMSEmailWindow()
    window.show()

    sys.exit(app.exec())
