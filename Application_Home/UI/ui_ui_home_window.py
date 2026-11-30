
# -*- coding: utf-8 -*-

from PySide6 import QtCore, QtGui, QtWidgets


class Ui_w_home(object):

    def setupUi(self, w_home):

        w_home.setObjectName("w_home")
        w_home.resize(686, 583)
        w_home.setMinimumSize(686, 583)

        # ======================================
        # MAIN LAYOUT
        # ======================================

        self.mainLayout = QtWidgets.QVBoxLayout(w_home)
        self.mainLayout.setContentsMargins(18, 20, 18, 12)
        self.mainLayout.setSpacing(10)

        # ======================================
        # TOP PROFILE SECTION
        # ======================================

        self.topLayout = QtWidgets.QHBoxLayout()
        self.topLayout.setSpacing(10)

        self.topSpacer = QtWidgets.QSpacerItem(
            40, 20,
            QtWidgets.QSizePolicy.Policy.Expanding,
            QtWidgets.QSizePolicy.Policy.Minimum
        )

        self.topLayout.addItem(self.topSpacer)

        self.label = QtWidgets.QLabel(w_home)
        self.label.setObjectName("label")
        self.label.setAlignment(
            QtCore.Qt.AlignmentFlag.AlignCenter
        )

        self.topLayout.addWidget(self.label)

        self.pushButton_4 = QtWidgets.QPushButton(w_home)
        self.pushButton_4.setObjectName("pushButton_4")
        self.pushButton_4.setMinimumSize(95, 35)

        self.topLayout.addWidget(self.pushButton_4)

        self.mainLayout.addLayout(self.topLayout)

        # ======================================
        # HOME GROUP BOX
        # ======================================

        self.groupBox = QtWidgets.QGroupBox(w_home)
        self.groupBox.setObjectName("groupBox")
        self.groupBox.setAlignment(
            QtCore.Qt.AlignmentFlag.AlignCenter
        )

        self.groupLayout = QtWidgets.QVBoxLayout(
            self.groupBox
        )

        self.groupLayout.setContentsMargins(
            14, 15, 14, 15
        )

        self.groupLayout.setSpacing(10)

        # URL SHORTENER BUTTON

        self.pushButton = QtWidgets.QPushButton(
            self.groupBox
        )

        self.pushButton.setObjectName("pushButton")
        self.pushButton.setMinimumHeight(32)

        self.groupLayout.addWidget(self.pushButton)

        # SMS / EMAIL BUTTON

        self.pushButton_2 = QtWidgets.QPushButton(
            self.groupBox
        )

        self.pushButton_2.setObjectName("pushButton_2")
        self.pushButton_2.setMinimumHeight(32)

        self.groupLayout.addWidget(self.pushButton_2)

        # FAKE DATA GENERATOR BUTTON

        self.pushButton_3 = QtWidgets.QPushButton(
            self.groupBox
        )

        self.pushButton_3.setObjectName("pushButton_3")
        self.pushButton_3.setMinimumHeight(32)

        self.groupLayout.addWidget(self.pushButton_3)

        # Empty space inside Home group box

        self.groupLayout.addStretch()

        self.mainLayout.addWidget(
            self.groupBox,
            stretch=1
        )

        # ======================================
        # MADE BY SECTION
        # ======================================

        self.label_4 = QtWidgets.QLabel(w_home)
        self.label_4.setObjectName("label_4")
        self.label_4.setAlignment(
            QtCore.Qt.AlignmentFlag.AlignCenter
        )

        self.mainLayout.addWidget(self.label_4)

        # Names layout

        self.namesLayout = QtWidgets.QHBoxLayout()

        self.label_2 = QtWidgets.QLabel(w_home)
        self.label_2.setObjectName("label_2")
        self.label_2.setAlignment(
            QtCore.Qt.AlignmentFlag.AlignCenter
        )

        self.label_3 = QtWidgets.QLabel(w_home)
        self.label_3.setObjectName("label_3")
        self.label_3.setAlignment(
            QtCore.Qt.AlignmentFlag.AlignCenter
        )

        self.namesLayout.addWidget(self.label_2)
        self.namesLayout.addWidget(self.label_3)

        self.mainLayout.addLayout(self.namesLayout)

        # ======================================
        # TEXT AND WINDOW TITLE
        # ======================================

        self.retranslateUi(w_home)

        QtCore.QMetaObject.connectSlotsByName(w_home)

    def retranslateUi(self, w_home):

        _translate = QtCore.QCoreApplication.translate

        w_home.setWindowTitle(
            _translate(
                "w_home",
                "SIA2Utilities Home"
            )
        )

        self.label.setText(
            _translate("w_home", "Profile Name")
        )

        self.groupBox.setTitle(
            _translate("w_home", "Home")
        )

        self.pushButton.setText(
            _translate("w_home", "URL Shortener")
        )

        self.pushButton_2.setText(
            _translate("w_home", "SMS / Email")
        )

        self.pushButton_3.setText(
            _translate("w_home", "Fake Data Generator")
        )

        self.pushButton_4.setText(
            _translate("w_home", "Sign Out")
        )

        self.label_4.setText(
            _translate("w_home", "Made by")
        )

        self.label_2.setText(
            _translate("w_home", "Mendoza, John Michael")
        )

        self.label_3.setText(
            _translate("w_home", "Bonifacio, Jurys Jacob")
        )
