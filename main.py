
import sys

from PySide6 import QtWidgets as qtw

from google_auth import clear_saved_login
from Application_FakeDataGenerator.fakedatagenerator import FakeDataGenerator
from Application_Home.home import Home
from Application_Login.login import LoginForm
from Application_SignUp.signup import SignUpWindow
from Application_SmsEmail.sms_email import SMSEmailWindow
from Application_UrlShortener.urlshortener import UrlShortener


class Application:

    def __init__(self):

        print("Initializing application...")

        # Initialize all windows
        self.login_window = LoginForm()
        self.signup_window = SignUpWindow()
        self.home_window = Home()
        self.url_shortener_window = UrlShortener()
        self.fake_data_window = FakeDataGenerator()
        self.sms_email_window = SMSEmailWindow()

        self.windows = (
            self.login_window,
            self.signup_window,
            self.home_window,
            self.url_shortener_window,
            self.fake_data_window,
            self.sms_email_window,
        )

        # ======================================
        # LOGIN NAVIGATION
        # ======================================

        self.login_window.login_successful.connect(
            self.login_success
        )

        self.login_window.pushButton.clicked.connect(
            lambda: self.show_window(self.signup_window)
        )

        # ======================================
        # SIGN UP NAVIGATION
        # ======================================

        self.signup_window.login_requested.connect(
            lambda: self.show_window(self.login_window)
        )

        self.signup_window.signup_successful.connect(
            lambda _username: self.show_window(self.login_window)
        )

        # ======================================
        # HOME NAVIGATION
        # ======================================

        self.home_window.pushButton.clicked.connect(
            lambda: self.show_window(self.url_shortener_window)
        )

        self.home_window.pushButton_2.clicked.connect(
            lambda: self.show_window(self.sms_email_window)
        )

        self.home_window.pushButton_3.clicked.connect(
            lambda: self.show_window(self.fake_data_window)
        )

        self.home_window.pushButton_4.clicked.connect(self.logout)

        # ======================================
        # URL SHORTENER NAVIGATION
        # ======================================

        self.url_shortener_window.pushButton_2.clicked.connect(
            lambda: self.show_window(self.home_window)
        )

        # ======================================
        # FAKE DATA GENERATOR NAVIGATION
        # ======================================

        self.fake_data_window.pushButton_4.clicked.connect(
            lambda: self.show_window(self.home_window)
        )

        # ======================================
        # SMS / EMAIL NAVIGATION
        # ======================================

        self.sms_email_window.back_button.clicked.connect(
            lambda: self.show_window(self.home_window)
        )

        print("All windows initialized.")

    # ==========================================
    # SUCCESSFUL LOGIN
    # ==========================================

    def login_success(self, username):

        print(f"Login successful: {username}")

        self.home_window.set_profile_name(username)
        self.show_window(self.home_window)

    def logout(self):

        try:
            clear_saved_login()
        except OSError as error:
            qtw.QMessageBox.warning(
                self.home_window,
                "Google Sign-Out Warning",
                f"You were signed out, but the saved Google login could not "
                f"be cleared: {error}"
            )
        finally:
            self.show_window(self.login_window)

    # ==========================================
    # WINDOW NAVIGATION
    # ==========================================

    def show_window(self, window):

        for current_window in self.windows:
            current_window.hide()

        window.show()
        window.raise_()
        window.activateWindow()


# ==========================================
# RUN APPLICATION
# ==========================================

if __name__ == "__main__":

    app = qtw.QApplication(sys.argv)

    try:

        application = Application()

        application.show_window(
            application.login_window
        )

        print("Login GUI opened successfully.")

        sys.exit(app.exec())

    except Exception as error:

        import traceback

        traceback.print_exc()

        qtw.QMessageBox.critical(
            None,
            "Application Error",
            str(error)
        )
