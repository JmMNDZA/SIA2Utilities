
import sys
from PySide6 import QtWidgets as qtw

from Application_Home.UI.ui_ui_home_window import Ui_w_home


class Home(qtw.QWidget, Ui_w_home):

    def __init__(self):
        super().__init__()

        self.setupUi(self)

    def set_profile_name(self, profile_name):
        self.label.setText(profile_name)


if __name__ == "__main__":

    app = qtw.QApplication(sys.argv)

    window = Home()
    window.show()

    sys.exit(app.exec())
