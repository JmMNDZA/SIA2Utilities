import os
import sys

from PySide6 import QtCore as qtc
from PySide6 import QtWidgets as qtw

from Application_UrlShortener.UI.ui_urlshortener import Ui_w_UrlShortener
from Application_UrlShortener.tinyurl import TinyUrlError, create_tinyurl


class TinyUrlWorker(qtc.QThread):
    succeeded = qtc.Signal(str)
    failed = qtc.Signal(str)

    def __init__(self, long_url, api_token, parent=None):
        super().__init__(parent)
        self.long_url = long_url
        self.api_token = api_token

    def run(self):
        try:
            self.succeeded.emit(
                create_tinyurl(self.long_url, self.api_token)
            )
        except (TinyUrlError, ValueError) as error:
            self.failed.emit(str(error))


class UrlShortener(qtw.QWidget, Ui_w_UrlShortener):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self._worker = None
        self.lineEdit.setReadOnly(True)
        self.pushButton_3.setEnabled(False)
        self.pushButton.clicked.connect(self.shorten_url)
        self.pushButton_3.clicked.connect(self.copy_url)

    def shorten_url(self):
        long_url = self.lineEdit_2.text().strip()
        if not long_url:
            qtw.QMessageBox.warning(
                self, "Missing URL", "Enter a URL to shorten."
            )
            return

        api_token = os.environ.get("TINYURL_API_TOKEN", "").strip()
        if not api_token:
            qtw.QMessageBox.warning(
                self,
                "TinyURL API token required",
                "Set the TINYURL_API_TOKEN environment variable and restart "
                "the application.",
            )
            return

        self.lineEdit.clear()
        self.pushButton_3.setEnabled(False)
        self.pushButton.setEnabled(False)
        self.pushButton.setText("Shortening...")

        self._worker = TinyUrlWorker(long_url, api_token, self)
        self._worker.succeeded.connect(self._shortening_succeeded)
        self._worker.failed.connect(self._shortening_failed)
        self._worker.finished.connect(self._worker_finished)
        self._worker.start()

    def _shortening_succeeded(self, short_url):
        self.lineEdit.setText(short_url)
        self.pushButton_3.setEnabled(True)
        qtw.QMessageBox.information(
            self, "URL shortened", "Your TinyURL is ready to copy."
        )

    def _shortening_failed(self, message):
        qtw.QMessageBox.critical(self, "Could not shorten URL", message)

    def _worker_finished(self):
        self._worker.deleteLater()
        self._worker = None
        self.pushButton.setEnabled(True)
        self.pushButton.setText("Shorten URL")

    def copy_url(self):
        short_url = self.lineEdit.text()
        if not short_url:
            qtw.QMessageBox.warning(
                self, "No short URL", "Shorten a URL before copying."
            )
            return

        qtw.QApplication.clipboard().setText(short_url)


if __name__ == "__main__":
    app = qtw.QApplication(sys.argv)

    window = UrlShortener()
    window.show()

    sys.exit(app.exec())