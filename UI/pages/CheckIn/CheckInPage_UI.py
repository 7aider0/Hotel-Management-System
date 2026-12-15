# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'CheckInPage.ui'
##
## Created by: Qt User Interface Compiler version 6.12.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QFrame, QHBoxLayout, QLabel,
    QSizePolicy, QVBoxLayout, QWidget)
from . import CheckInPage_Resources_rc

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(1066, 541)
        self.horizontalLayout = QHBoxLayout(Form)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.card = QFrame(Form)
        self.card.setObjectName(u"card")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.card.sizePolicy().hasHeightForWidth())
        self.card.setSizePolicy(sizePolicy)
        self.card.setMinimumSize(QSize(100, 0))
        self.card.setMaximumSize(QSize(400, 16777215))
        self.card.setStyleSheet(u"QFrame#card {\n"
"    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,\n"
"    stop:0 #4A2917, stop:0.5 #3A1F11, stop:1 #2C170C);\n"
"border: 1px solid #754A2E;\n"
"border-radius: 14px;\n"
"\n"
"}\n"
"\n"
"QFrame#card * {\n"
"	background-color:transparent;\n"
"}")
        self.card.setFrameShape(QFrame.Shape.StyledPanel)
        self.card.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_39 = QVBoxLayout(self.card)
        self.verticalLayout_39.setSpacing(0)
        self.verticalLayout_39.setObjectName(u"verticalLayout_39")
        self.verticalLayout_39.setContentsMargins(0, 0, 0, 0)
        self.message = QLabel(self.card)
        self.message.setObjectName(u"message")
        self.message.setStyleSheet(u"#message{\n"
"	font-size : 20px\n"
"}")

        self.verticalLayout_39.addWidget(self.message, 0, Qt.AlignmentFlag.AlignHCenter)


        self.horizontalLayout.addWidget(self.card)


        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.message.setText(QCoreApplication.translate("Form", u"Good luck with the Check-In page \U0001f60a\U0001f60a", None))
    # retranslateUi

