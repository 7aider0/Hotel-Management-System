# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'FaceDetectedCard.ui'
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
from PySide6.QtWidgets import (QApplication, QHBoxLayout, QLabel, QPushButton,
    QSizePolicy, QVBoxLayout, QWidget)
from . import Components_Resources_rc

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(516, 180)
        self.horizontalLayout = QHBoxLayout(Form)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.faceDetectedCard = QWidget(Form)
        self.faceDetectedCard.setObjectName(u"faceDetectedCard")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.faceDetectedCard.sizePolicy().hasHeightForWidth())
        self.faceDetectedCard.setSizePolicy(sizePolicy)
        self.faceDetectedCard.setStyleSheet(u"#faceDetectedCard {\n"
"    background: transparent;\n"
"    border: 1px solid transparent;\n"
"    border-left: 3px solid transparent;\n"
"    border-radius: 14px;\n"
"}\n"
"\n"
"#faceDetectedCard:hover {\n"
"    background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0,\n"
"        stop:0 #1A1A4A,\n"
"        stop:1 #0E0F30);\n"
"    border: 1px solid #2E2F70;\n"
"    border-left: 3px solid #5B52D6;\n"
"}\n"
"\n"
"#faceDetectedCard[selected=\"true\"] {\n"
"    background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0,\n"
"        stop:0 #32238F,\n"
"        stop:1 #171446);\n"
"    border: 1px solid #5A45D6;\n"
"    border-left: 3px solid #8B7BFF;\n"
"}\n"
"\n"
"#faceDetectedCard * {\n"
"	background-color : transparent\n"
"}")
        self.horizontalLayout_3 = QHBoxLayout(self.faceDetectedCard)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.avatar_label = QLabel(self.faceDetectedCard)
        self.avatar_label.setObjectName(u"avatar_label")
        self.avatar_label.setMinimumSize(QSize(100, 100))
        self.avatar_label.setMaximumSize(QSize(65, 65))
        self.avatar_label.setStyleSheet(u"border: 2px solid #2EF2B0;\n"
"border-radius : 15px;")
        self.avatar_label.setScaledContents(True)

        self.horizontalLayout_3.addWidget(self.avatar_label)

        self.widget_37 = QWidget(self.faceDetectedCard)
        self.widget_37.setObjectName(u"widget_37")
        self.verticalLayout_37 = QVBoxLayout(self.widget_37)
        self.verticalLayout_37.setObjectName(u"verticalLayout_37")
        self.name_label = QLabel(self.widget_37)
        self.name_label.setObjectName(u"name_label")
        self.name_label.setStyleSheet(u"font: 600 12pt \"Inter 18pt 18pt Medium\";")

        self.verticalLayout_37.addWidget(self.name_label)

        self.status_widget = QWidget(self.widget_37)
        self.status_widget.setObjectName(u"status_widget")
        self.status_widget.setStyleSheet(u"#checkInDatabase_2{\n"
"		background-color: rgba(0, 230, 130, 60);\n"
"		border-radius : 12px;\n"
"}\n"
"\n"
"#checkInDatabase_2 *{\n"
"		background-color: transparent;\n"
"}")
        self.horizontalLayout_39 = QHBoxLayout(self.status_widget)
        self.horizontalLayout_39.setObjectName(u"horizontalLayout_39")
        self.horizontalLayout_39.setContentsMargins(10, 5, 10, 5)
        self.status_label = QLabel(self.status_widget)
        self.status_label.setObjectName(u"status_label")
        self.status_label.setMaximumSize(QSize(18, 18))
        self.status_label.setStyleSheet(u"")
        self.status_label.setPixmap(QPixmap(u":/images/Images/check2_icon.png"))
        self.status_label.setScaledContents(True)

        self.horizontalLayout_39.addWidget(self.status_label, 0, Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)

        self.statusRecognized_label = QLabel(self.status_widget)
        self.statusRecognized_label.setObjectName(u"statusRecognized_label")
        self.statusRecognized_label.setStyleSheet(u"	color: #2EF29A;\n"
"    font-weight: bold;\n"
"	\n"
"font: 600 9pt \"Inter 24pt\";")

        self.horizontalLayout_39.addWidget(self.statusRecognized_label, 0, Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignVCenter)


        self.verticalLayout_37.addWidget(self.status_widget, 0, Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)

        self.accuracy_label = QPushButton(self.widget_37)
        self.accuracy_label.setObjectName(u"accuracy_label")
        self.accuracy_label.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.accuracy_label.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.accuracy_label.setStyleSheet(u"	background-color: rgba(233, 222, 107, 50);\n"
"    border: 1px solid rgba(233, 222, 107, 50);\n"
"    border-radius: 10px;\n"
"    color: #e9de6b;\n"
"	padding : 3px 5px;\n"
"	font: 500 10pt \"Inter 18pt\";")
        icon = QIcon()
        icon.addFile(u":/images/Images/target_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.accuracy_label.setIcon(icon)
        self.accuracy_label.setIconSize(QSize(20, 20))

        self.verticalLayout_37.addWidget(self.accuracy_label, 0, Qt.AlignmentFlag.AlignLeft)


        self.horizontalLayout_3.addWidget(self.widget_37)

        self.widget = QWidget(self.faceDetectedCard)
        self.widget.setObjectName(u"widget")
        self.horizontalLayout_2 = QHBoxLayout(self.widget)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.deleteFaceDetectedItem = QPushButton(self.widget)
        self.deleteFaceDetectedItem.setObjectName(u"deleteFaceDetectedItem")
        self.deleteFaceDetectedItem.setStyleSheet(u"background-color :#22216e;\n"
"padding : 8px;\n"
"border-radius : 15px")
        icon1 = QIcon()
        icon1.addFile(u":/images/Images/addUser_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.deleteFaceDetectedItem.setIcon(icon1)
        self.deleteFaceDetectedItem.setIconSize(QSize(25, 25))

        self.horizontalLayout_2.addWidget(self.deleteFaceDetectedItem)

        self.AddToDatabaseFaceDetectedItem = QPushButton(self.widget)
        self.AddToDatabaseFaceDetectedItem.setObjectName(u"AddToDatabaseFaceDetectedItem")
        self.AddToDatabaseFaceDetectedItem.setStyleSheet(u"background-color :#22216e;\n"
"padding : 8px;\n"
"border-radius : 15px")
        icon2 = QIcon()
        icon2.addFile(u":/images/Images/trash_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.AddToDatabaseFaceDetectedItem.setIcon(icon2)
        self.AddToDatabaseFaceDetectedItem.setIconSize(QSize(25, 25))

        self.horizontalLayout_2.addWidget(self.AddToDatabaseFaceDetectedItem)


        self.horizontalLayout_3.addWidget(self.widget, 0, Qt.AlignmentFlag.AlignRight)


        self.horizontalLayout.addWidget(self.faceDetectedCard)


        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.avatar_label.setText("")
        self.name_label.setText(QCoreApplication.translate("Form", u"Haider Haj Ali", None))
        self.status_label.setText("")
        self.statusRecognized_label.setText(QCoreApplication.translate("Form", u"Recognized", None))
        self.accuracy_label.setText(QCoreApplication.translate("Form", u" 99.2%", None))
        self.deleteFaceDetectedItem.setText("")
        self.AddToDatabaseFaceDetectedItem.setText("")
    # retranslateUi

