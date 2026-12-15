# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'HomePage.ui'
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
from PySide6.QtWidgets import (QApplication, QFrame, QGridLayout, QHBoxLayout,
    QLabel, QPushButton, QSizePolicy, QVBoxLayout,
    QWidget)

from UI.components.Custom_Widget_Background import (CustomBellFrameBackground, CustomWidgetBackground)
from . import HomePage_Resources_rc

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(1152, 657)
        self.horizontalLayout = QHBoxLayout(Form)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.body = QWidget(Form)
        self.body.setObjectName(u"body")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.body.sizePolicy().hasHeightForWidth())
        self.body.setSizePolicy(sizePolicy)
        self.body.setStyleSheet(u"")
        self.verticalLayout_16 = QVBoxLayout(self.body)
        self.verticalLayout_16.setSpacing(10)
        self.verticalLayout_16.setObjectName(u"verticalLayout_16")
        self.verticalLayout_16.setContentsMargins(-1, -1, 15, 0)
        self.hero_banner_2 = CustomWidgetBackground(self.body)
        self.hero_banner_2.setObjectName(u"hero_banner_2")
        self.hero_banner_2.setMinimumSize(QSize(0, 370))
        self.hero_banner_2.setStyleSheet(u"background-color:#0b0b34;")
        self.verticalLayout_17 = QVBoxLayout(self.hero_banner_2)
        self.verticalLayout_17.setSpacing(0)
        self.verticalLayout_17.setObjectName(u"verticalLayout_17")
        self.verticalLayout_17.setContentsMargins(0, 0, 0, 0)
        self.widget_13 = QWidget(self.hero_banner_2)
        self.widget_13.setObjectName(u"widget_13")
        self.widget_13.setMaximumSize(QSize(620, 16777215))
        self.widget_13.setStyleSheet(u"background:transparent")
        self.verticalLayout_18 = QVBoxLayout(self.widget_13)
        self.verticalLayout_18.setSpacing(0)
        self.verticalLayout_18.setObjectName(u"verticalLayout_18")
        self.verticalLayout_18.setContentsMargins(9, -1, -1, -1)
        self.widget_16 = QWidget(self.widget_13)
        self.widget_16.setObjectName(u"widget_16")
        self.widget_16.setStyleSheet(u"background:transparent")
        self.verticalLayout_21 = QVBoxLayout(self.widget_16)
        self.verticalLayout_21.setSpacing(15)
        self.verticalLayout_21.setObjectName(u"verticalLayout_21")
        self.verticalLayout_21.setContentsMargins(30, 30, -1, -1)
        self.widget_17 = QWidget(self.widget_16)
        self.widget_17.setObjectName(u"widget_17")
        self.verticalLayout_22 = QVBoxLayout(self.widget_17)
        self.verticalLayout_22.setSpacing(0)
        self.verticalLayout_22.setObjectName(u"verticalLayout_22")
        self.verticalLayout_22.setContentsMargins(0, 0, -1, 0)
        self.label_17 = QLabel(self.widget_17)
        self.label_17.setObjectName(u"label_17")
        self.label_17.setStyleSheet(u"font: 700 24pt \"Inter 28pt 28pt SemiBold\";")

        self.verticalLayout_22.addWidget(self.label_17)

        self.label_20 = QLabel(self.widget_17)
        self.label_20.setObjectName(u"label_20")
        self.label_20.setStyleSheet(u"font: 500 16pt \"Inter 24pt 20pt Medium\";")

        self.verticalLayout_22.addWidget(self.label_20)


        self.verticalLayout_21.addWidget(self.widget_17)

        self.label_21 = QLabel(self.widget_16)
        self.label_21.setObjectName(u"label_21")
        self.label_21.setMinimumSize(QSize(0, 2))
        self.label_21.setMaximumSize(QSize(70, 2))
        self.label_21.setStyleSheet(u"border-bottom : 3px solid #5017ea;\n"
"max-width : 70px;")

        self.verticalLayout_21.addWidget(self.label_21, 0, Qt.AlignmentFlag.AlignTop)

        self.label_22 = QLabel(self.widget_16)
        self.label_22.setObjectName(u"label_22")
        self.label_22.setMaximumSize(QSize(400, 16777215))
        self.label_22.setStyleSheet(u"\n"
"font: 12pt \"Inter 18pt\";\n"
"color : #9c98d5;\n"
"font-weight:400;")
        self.label_22.setWordWrap(True)

        self.verticalLayout_21.addWidget(self.label_22)


        self.verticalLayout_18.addWidget(self.widget_16, 0, Qt.AlignmentFlag.AlignTop)

        self.widget_20 = QWidget(self.widget_13)
        self.widget_20.setObjectName(u"widget_20")
        self.widget_20.setStyleSheet(u"background:transparent")
        self.horizontalLayout_12 = QHBoxLayout(self.widget_20)
        self.horizontalLayout_12.setSpacing(40)
        self.horizontalLayout_12.setObjectName(u"horizontalLayout_12")
        self.searchByPhotoCard_2 = QFrame(self.widget_20)
        self.searchByPhotoCard_2.setObjectName(u"searchByPhotoCard_2")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.searchByPhotoCard_2.sizePolicy().hasHeightForWidth())
        self.searchByPhotoCard_2.setSizePolicy(sizePolicy1)
        self.searchByPhotoCard_2.setMinimumSize(QSize(280, 150))
        self.searchByPhotoCard_2.setMaximumSize(QSize(280, 200))
        self.searchByPhotoCard_2.setStyleSheet(u"#searchByPhotoCard_2 {\n"
"background: qlineargradient(\n"
"    x1: 0, y1: 0,\n"
"    x2: 1, y2: 1,\n"
"    stop: 0 rgba(39, 2, 188, 215),\n"
"    stop: 0.35 rgba(21, 19, 79, 215),\n"
"    stop: 0.7 rgba(16, 16, 57, 215),\n"
"    stop: 1 rgba(8, 11, 45, 215)\n"
");\n"
"	border: 1px solid rgba(117, 65, 255, 220);\n"
"    border-radius: 22px;\n"
"	padding : 15px 20px 10px;\n"
"}\n"
"\n"
"#searchByPhotoCard_2:hover {\n"
"    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,\n"
"        stop:0 rgba(57, 12, 235, 235),\n"
"        stop:0.35 rgba(34, 30, 120, 235),\n"
"        stop:0.7 rgba(26, 26, 90, 235),\n"
"        stop:1 rgba(14, 18, 70, 235));\n"
"    border: 1px solid #a47dff;\n"
"}")
        self.searchByPhotoCard_2.setFrameShape(QFrame.Shape.StyledPanel)
        self.searchByPhotoCard_2.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_27 = QVBoxLayout(self.searchByPhotoCard_2)
        self.verticalLayout_27.setSpacing(0)
        self.verticalLayout_27.setObjectName(u"verticalLayout_27")
        self.verticalLayout_27.setContentsMargins(0, 0, 0, 0)
        self.widget_21 = QWidget(self.searchByPhotoCard_2)
        self.widget_21.setObjectName(u"widget_21")
        sizePolicy1.setHeightForWidth(self.widget_21.sizePolicy().hasHeightForWidth())
        self.widget_21.setSizePolicy(sizePolicy1)
        self.widget_21.setMinimumSize(QSize(250, 60))
        self.widget_21.setMaximumSize(QSize(16777215, 100))
        self.widget_21.setStyleSheet(u"background-color : transparent;")
        self.horizontalLayout_13 = QHBoxLayout(self.widget_21)
        self.horizontalLayout_13.setSpacing(10)
        self.horizontalLayout_13.setObjectName(u"horizontalLayout_13")
        self.horizontalLayout_13.setContentsMargins(0, 0, 0, 0)
        self.label_23 = QLabel(self.widget_21)
        self.label_23.setObjectName(u"label_23")
        self.label_23.setMinimumSize(QSize(50, 50))
        self.label_23.setMaximumSize(QSize(50, 50))
        self.label_23.setStyleSheet(u"#label_23{\n"
"    padding: 10px 10px 10px 9px;\n"
"\n"
"    background: qlineargradient(\n"
"        x1: 0, y1: 0,\n"
"        x2: 1, y2: 1,\n"
"        stop: 0 #7628FF,\n"
"        stop: 0.45 #4920ED,\n"
"        stop: 1 #2110B9\n"
"    );\n"
"    border-radius: 10px;\n"
"}")
        self.label_23.setPixmap(QPixmap(u":/Images/Images/Image_icon.png"))
        self.label_23.setScaledContents(True)

        self.horizontalLayout_13.addWidget(self.label_23)

        self.widget_25 = QWidget(self.widget_21)
        self.widget_25.setObjectName(u"widget_25")
        self.verticalLayout_28 = QVBoxLayout(self.widget_25)
        self.verticalLayout_28.setSpacing(5)
        self.verticalLayout_28.setObjectName(u"verticalLayout_28")
        self.verticalLayout_28.setContentsMargins(0, 0, 30, 0)
        self.label_24 = QLabel(self.widget_25)
        self.label_24.setObjectName(u"label_24")
        self.label_24.setStyleSheet(u"font: 600 12pt \"Inter 18pt 18pt SemiBold\";\n"
"border : none;")

        self.verticalLayout_28.addWidget(self.label_24, 0, Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.description_search_by_file_2 = QLabel(self.widget_25)
        self.description_search_by_file_2.setObjectName(u"description_search_by_file_2")
        sizePolicy.setHeightForWidth(self.description_search_by_file_2.sizePolicy().hasHeightForWidth())
        self.description_search_by_file_2.setSizePolicy(sizePolicy)
        self.description_search_by_file_2.setMinimumSize(QSize(150, 30))
        self.description_search_by_file_2.setMaximumSize(QSize(180, 30))
        self.description_search_by_file_2.setToolTipDuration(-1)
        self.description_search_by_file_2.setStyleSheet(u"#description_search_by_file_2{\n"
"font: 9pt \"Inter 24pt\";\n"
"color : #9c98d5;\n"
"border : none;\n"
"padding : 0;\n"
"}")
        self.description_search_by_file_2.setWordWrap(True)

        self.verticalLayout_28.addWidget(self.description_search_by_file_2)


        self.horizontalLayout_13.addWidget(self.widget_25, 0, Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignVCenter)


        self.verticalLayout_27.addWidget(self.widget_21, 0, Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignTop)

        self.pushButton_4 = QPushButton(self.searchByPhotoCard_2)
        self.pushButton_4.setObjectName(u"pushButton_4")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.pushButton_4.sizePolicy().hasHeightForWidth())
        self.pushButton_4.setSizePolicy(sizePolicy2)
        self.pushButton_4.setMinimumSize(QSize(230, 40))
        self.pushButton_4.setMaximumSize(QSize(250, 40))
        self.pushButton_4.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.pushButton_4.setStyleSheet(u"background: qlineargradient(\n"
"        x1: 0, y1: 0,\n"
"        x2: 1, y2: 1,\n"
"        stop: 0 #7628FF,\n"
"        stop: 0.45 #4920ED,\n"
"        stop: 1 #2110B9\n"
"    );\n"
"    border-radius: 10px;\n"
"	border: 1px solid #663BFF;\n"
"	cursor : pointer;\n"
"")
        icon = QIcon()
        icon.addFile(u":/Images/Images/upload_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton_4.setIcon(icon)

        self.verticalLayout_27.addWidget(self.pushButton_4, 0, Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignVCenter)


        self.horizontalLayout_12.addWidget(self.searchByPhotoCard_2)

        self.openCameraCard_2 = QFrame(self.widget_20)
        self.openCameraCard_2.setObjectName(u"openCameraCard_2")
        sizePolicy1.setHeightForWidth(self.openCameraCard_2.sizePolicy().hasHeightForWidth())
        self.openCameraCard_2.setSizePolicy(sizePolicy1)
        self.openCameraCard_2.setMinimumSize(QSize(280, 150))
        self.openCameraCard_2.setMaximumSize(QSize(280, 200))
        self.openCameraCard_2.setStyleSheet(u"#openCameraCard_2 {\n"
"    background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0,\n"
"    stop:0 rgba(13, 43, 104, 215),\n"
"    stop:0.15 rgba(11, 31, 80, 215),\n"
"    stop:0.5 rgba(10, 16, 57, 215),\n"
"    stop:0.75 rgba(16, 22, 70, 215),\n"
"    stop:1 rgba(29, 49, 122, 215));\n"
"	border: 1px solid rgba(47, 111, 196, 220);\n"
"    border-radius: 22px;\n"
"	padding : 15px 20px 10px;\n"
"	transition : 0.5s;\n"
"}\n"
"\n"
"#openCameraCard_2:hover{\n"
"		background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0,\n"
"        stop:0 rgba(20, 62, 145, 235),\n"
"        stop:0.15 rgba(16, 46, 115, 235),\n"
"        stop:0.5 rgba(15, 26, 85, 235),\n"
"        stop:0.75 rgba(24, 34, 102, 235),\n"
"        stop:1 rgba(42, 71, 170, 235));\n"
"    	border: 1px solid #5aa9ff;\n"
"}")
        self.openCameraCard_2.setFrameShape(QFrame.Shape.StyledPanel)
        self.openCameraCard_2.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_29 = QVBoxLayout(self.openCameraCard_2)
        self.verticalLayout_29.setSpacing(0)
        self.verticalLayout_29.setObjectName(u"verticalLayout_29")
        self.verticalLayout_29.setContentsMargins(0, 0, 0, 0)
        self.widget_26 = QWidget(self.openCameraCard_2)
        self.widget_26.setObjectName(u"widget_26")
        sizePolicy1.setHeightForWidth(self.widget_26.sizePolicy().hasHeightForWidth())
        self.widget_26.setSizePolicy(sizePolicy1)
        self.widget_26.setMinimumSize(QSize(250, 60))
        self.widget_26.setMaximumSize(QSize(16777215, 100))
        self.widget_26.setStyleSheet(u"background-color : transparent;")
        self.horizontalLayout_14 = QHBoxLayout(self.widget_26)
        self.horizontalLayout_14.setSpacing(10)
        self.horizontalLayout_14.setObjectName(u"horizontalLayout_14")
        self.horizontalLayout_14.setContentsMargins(0, 0, 0, 0)
        self.label_25 = QLabel(self.widget_26)
        self.label_25.setObjectName(u"label_25")
        self.label_25.setMinimumSize(QSize(50, 50))
        self.label_25.setMaximumSize(QSize(50, 50))
        self.label_25.setStyleSheet(u"#label_25{\n"
"    padding: 10px 10px 10px 9px;\n"
"\n"
"       background: qlineargradient(\n"
"        x1: 0, y1: 0,\n"
"        x2: 1, y2: 1,\n"
"        stop: 0 #087CCB,\n"
"        stop: 0.4 #0865B8,\n"
"        stop: 0.75 #084A9A,\n"
"        stop: 1 #092C70\n"
"    );\n"
"    border-radius: 10px;\n"
"}")
        self.label_25.setPixmap(QPixmap(u":/Images/Images/camera_icon.png"))
        self.label_25.setScaledContents(True)

        self.horizontalLayout_14.addWidget(self.label_25)

        self.widget_27 = QWidget(self.widget_26)
        self.widget_27.setObjectName(u"widget_27")
        self.verticalLayout_30 = QVBoxLayout(self.widget_27)
        self.verticalLayout_30.setSpacing(5)
        self.verticalLayout_30.setObjectName(u"verticalLayout_30")
        self.verticalLayout_30.setContentsMargins(0, 0, 30, 0)
        self.label_26 = QLabel(self.widget_27)
        self.label_26.setObjectName(u"label_26")
        self.label_26.setStyleSheet(u"font: 600 12pt \"Inter 18pt 18pt SemiBold\";\n"
"border : none;")

        self.verticalLayout_30.addWidget(self.label_26, 0, Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.description_search_by_live_camera_2 = QLabel(self.widget_27)
        self.description_search_by_live_camera_2.setObjectName(u"description_search_by_live_camera_2")
        sizePolicy.setHeightForWidth(self.description_search_by_live_camera_2.sizePolicy().hasHeightForWidth())
        self.description_search_by_live_camera_2.setSizePolicy(sizePolicy)
        self.description_search_by_live_camera_2.setMinimumSize(QSize(150, 30))
        self.description_search_by_live_camera_2.setMaximumSize(QSize(180, 30))
        self.description_search_by_live_camera_2.setToolTipDuration(-1)
        self.description_search_by_live_camera_2.setStyleSheet(u"#description_search_by_live_camera_2{\n"
"font: 9pt \"Inter 24pt\";\n"
"color : #B0B0BE;\n"
"border : none;\n"
"padding : 0;\n"
"}")
        self.description_search_by_live_camera_2.setWordWrap(True)

        self.verticalLayout_30.addWidget(self.description_search_by_live_camera_2)


        self.horizontalLayout_14.addWidget(self.widget_27, 0, Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignVCenter)


        self.verticalLayout_29.addWidget(self.widget_26, 0, Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignTop)

        self.pushButton_5 = QPushButton(self.openCameraCard_2)
        self.pushButton_5.setObjectName(u"pushButton_5")
        sizePolicy2.setHeightForWidth(self.pushButton_5.sizePolicy().hasHeightForWidth())
        self.pushButton_5.setSizePolicy(sizePolicy2)
        self.pushButton_5.setMinimumSize(QSize(230, 40))
        self.pushButton_5.setMaximumSize(QSize(250, 40))
        self.pushButton_5.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.pushButton_5.setStyleSheet(u"background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0,\n"
"        stop:0 #1346ba, stop:0.35 #0f40aa,\n"
"        stop:0.7 #1450bc, stop:1 #126bde);\n"
"    color: white;\n"
"    border: 1px solid #3d8be8;\n"
"    border-radius: 10px;\n"
"	cursor : pointer;\n"
"\n"
"")
        icon1 = QIcon()
        icon1.addFile(u":/Images/Images/camera_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton_5.setIcon(icon1)

        self.verticalLayout_29.addWidget(self.pushButton_5, 0, Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignVCenter)


        self.horizontalLayout_12.addWidget(self.openCameraCard_2)


        self.verticalLayout_18.addWidget(self.widget_20, 0, Qt.AlignmentFlag.AlignVCenter)


        self.verticalLayout_17.addWidget(self.widget_13)


        self.verticalLayout_16.addWidget(self.hero_banner_2)

        self.liste_cards_2 = QWidget(self.body)
        self.liste_cards_2.setObjectName(u"liste_cards_2")
        sizePolicy.setHeightForWidth(self.liste_cards_2.sizePolicy().hasHeightForWidth())
        self.liste_cards_2.setSizePolicy(sizePolicy)
        self.liste_cards_2.setMinimumSize(QSize(0, 250))
        self.liste_cards_2.setMaximumSize(QSize(5000, 16777215))
        self.liste_cards_2.setStyleSheet(u"")
        self.horizontalLayout_17 = QHBoxLayout(self.liste_cards_2)
        self.horizontalLayout_17.setSpacing(15)
        self.horizontalLayout_17.setObjectName(u"horizontalLayout_17")
        self.horizontalLayout_17.setContentsMargins(0, -1, 0, 5)
        self.recentCard_2 = QFrame(self.liste_cards_2)
        self.recentCard_2.setObjectName(u"recentCard_2")
        self.recentCard_2.setMinimumSize(QSize(400, 200))
        self.recentCard_2.setMaximumSize(QSize(400, 16777215))
        self.recentCard_2.setStyleSheet(u"QFrame#recentCard_2 {\n"
"    background-color: qlineargradient(\n"
"        x1:0, y1:0, x2:1, y2:1,\n"
"        stop:0   rgba(24, 20, 106, 153),\n"
"        stop:0.5 rgba(14, 15, 53, 153),\n"
"        stop:1   rgba(29, 23, 89, 153)\n"
"    );\n"
"    border: 1px solid rgba(90, 77, 220, 90);\n"
"    border-radius: 20px;\n"
"padding : 10px;\n"
"}\n"
"\n"
"QFrame#recentCard_2 * {\n"
"	background-color:transparent;\n"
"}")
        self.recentCard_2.setFrameShape(QFrame.Shape.StyledPanel)
        self.recentCard_2.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_31 = QVBoxLayout(self.recentCard_2)
        self.verticalLayout_31.setSpacing(0)
        self.verticalLayout_31.setObjectName(u"verticalLayout_31")
        self.verticalLayout_31.setContentsMargins(0, 0, 0, 0)
        self.header_recentActivity_3 = QWidget(self.recentCard_2)
        self.header_recentActivity_3.setObjectName(u"header_recentActivity_3")
        self.header_recentActivity_3.setStyleSheet(u"")
        self.horizontalLayout_18 = QHBoxLayout(self.header_recentActivity_3)
        self.horizontalLayout_18.setSpacing(0)
        self.horizontalLayout_18.setObjectName(u"horizontalLayout_18")
        self.horizontalLayout_18.setContentsMargins(0, 0, 5, 0)
        self.widget_28 = QWidget(self.header_recentActivity_3)
        self.widget_28.setObjectName(u"widget_28")
        self.horizontalLayout_22 = QHBoxLayout(self.widget_28)
        self.horizontalLayout_22.setSpacing(10)
        self.horizontalLayout_22.setObjectName(u"horizontalLayout_22")
        self.label_27 = QLabel(self.widget_28)
        self.label_27.setObjectName(u"label_27")
        self.label_27.setPixmap(QPixmap(u":/Images/Images/activity_icon.png"))

        self.horizontalLayout_22.addWidget(self.label_27)

        self.label_34 = QLabel(self.widget_28)
        self.label_34.setObjectName(u"label_34")
        self.label_34.setStyleSheet(u"font-size : 16px")

        self.horizontalLayout_22.addWidget(self.label_34)


        self.horizontalLayout_18.addWidget(self.widget_28, 0, Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.pushButton_6 = QPushButton(self.header_recentActivity_3)
        self.pushButton_6.setObjectName(u"pushButton_6")
        self.pushButton_6.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.pushButton_6.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.pushButton_6.setStyleSheet(u"border : none;\n"
"color : #8b7cf6;\n"
"font-size : 12px")
        icon2 = QIcon()
        icon2.addFile(u":/Images/Images/rightArrow_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton_6.setIcon(icon2)

        self.horizontalLayout_18.addWidget(self.pushButton_6, 0, Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)


        self.verticalLayout_31.addWidget(self.header_recentActivity_3, 0, Qt.AlignmentFlag.AlignTop)

        self.content_3 = QWidget(self.recentCard_2)
        self.content_3.setObjectName(u"content_3")
        sizePolicy3 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Expanding)
        sizePolicy3.setHorizontalStretch(0)
        sizePolicy3.setVerticalStretch(0)
        sizePolicy3.setHeightForWidth(self.content_3.sizePolicy().hasHeightForWidth())
        self.content_3.setSizePolicy(sizePolicy3)
        self.content_3.setStyleSheet(u"")
        self.verticalLayout_32 = QVBoxLayout(self.content_3)
        self.verticalLayout_32.setSpacing(2)
        self.verticalLayout_32.setObjectName(u"verticalLayout_32")
        self.verticalLayout_32.setContentsMargins(-1, -1, 4, -1)
        self.activity1_2 = QWidget(self.content_3)
        self.activity1_2.setObjectName(u"activity1_2")
        self.activity1_2.setStyleSheet(u"#activity1_2{\n"
"	border:none;\n"
"	border-top : 1px solid rgba(58, 52, 103,100);\n"
"}\n"
"\n"
"#activity1_2:hover {\n"
"	background-color: qlineargradient(\n"
"       	 	x1:0, y1:0, x2:1, y2:1,\n"
"       		 stop:0   rgba(38, 30, 140, 185),\n"
"        	 stop:0.5 rgba(22, 22, 75, 185),\n"
"       		 stop:1   rgba(42, 33, 115, 185)\n"
"    );\n"
"}")
        self.horizontalLayout_23 = QHBoxLayout(self.activity1_2)
        self.horizontalLayout_23.setSpacing(18)
        self.horizontalLayout_23.setObjectName(u"horizontalLayout_23")
        self.horizontalLayout_23.setContentsMargins(-1, 9, -1, 0)
        self.label_53 = QLabel(self.activity1_2)
        self.label_53.setObjectName(u"label_53")
        self.label_53.setMinimumSize(QSize(40, 40))
        self.label_53.setMaximumSize(QSize(40, 40))
        self.label_53.setPixmap(QPixmap(u":/Images/Images/checkmark_icon.png"))
        self.label_53.setScaledContents(True)

        self.horizontalLayout_23.addWidget(self.label_53)

        self.label_54 = QLabel(self.activity1_2)
        self.label_54.setObjectName(u"label_54")
        self.label_54.setMinimumSize(QSize(65, 65))
        self.label_54.setMaximumSize(QSize(65, 65))
        self.label_54.setPixmap(QPixmap(u":/Images/Images/haider_photo.png"))
        self.label_54.setScaledContents(True)

        self.horizontalLayout_23.addWidget(self.label_54)

        self.widget_29 = QWidget(self.activity1_2)
        self.widget_29.setObjectName(u"widget_29")
        self.verticalLayout_33 = QVBoxLayout(self.widget_29)
        self.verticalLayout_33.setSpacing(4)
        self.verticalLayout_33.setObjectName(u"verticalLayout_33")
        self.label_55 = QLabel(self.widget_29)
        self.label_55.setObjectName(u"label_55")
        self.label_55.setStyleSheet(u"font: 500 11pt \"Inter 18pt 18pt Medium\";")

        self.verticalLayout_33.addWidget(self.label_55)

        self.label_56 = QLabel(self.widget_29)
        self.label_56.setObjectName(u"label_56")
        self.label_56.setStyleSheet(u"font: 9pt \"Inter 24pt\";\n"
"color : #9c98d5;")

        self.verticalLayout_33.addWidget(self.label_56)

        self.label_57 = QLabel(self.widget_29)
        self.label_57.setObjectName(u"label_57")
        self.label_57.setStyleSheet(u"font: 9pt \"Inter 24pt\";\n"
"color : #9c98d5;")

        self.verticalLayout_33.addWidget(self.label_57)


        self.horizontalLayout_23.addWidget(self.widget_29, 0, Qt.AlignmentFlag.AlignTop)


        self.verticalLayout_32.addWidget(self.activity1_2, 0, Qt.AlignmentFlag.AlignVCenter)

        self.activity2_2 = QWidget(self.content_3)
        self.activity2_2.setObjectName(u"activity2_2")
        self.activity2_2.setCursor(QCursor(Qt.CursorShape.ForbiddenCursor))
        self.activity2_2.setStyleSheet(u"#activity2_2{\n"
"	border-top : 1px solid rgba(58, 52, 103,100);\n"
"}\n"
"\n"
"#activity2_2:hover{\n"
"	background-color : rgba(247, 86, 94, 20)\n"
"}")
        self.horizontalLayout_24 = QHBoxLayout(self.activity2_2)
        self.horizontalLayout_24.setSpacing(18)
        self.horizontalLayout_24.setObjectName(u"horizontalLayout_24")
        self.horizontalLayout_24.setContentsMargins(-1, 9, -1, 0)
        self.label_35 = QLabel(self.activity2_2)
        self.label_35.setObjectName(u"label_35")
        self.label_35.setMinimumSize(QSize(40, 40))
        self.label_35.setMaximumSize(QSize(40, 40))
        self.label_35.setPixmap(QPixmap(u":/Images/Images/warning_icon.png"))
        self.label_35.setScaledContents(True)

        self.horizontalLayout_24.addWidget(self.label_35)

        self.label_36 = QLabel(self.activity2_2)
        self.label_36.setObjectName(u"label_36")
        self.label_36.setMinimumSize(QSize(65, 65))
        self.label_36.setMaximumSize(QSize(65, 65))
        self.label_36.setPixmap(QPixmap(u":/Images/Images/maskedMan_photo.png"))
        self.label_36.setScaledContents(True)

        self.horizontalLayout_24.addWidget(self.label_36)

        self.widget_30 = QWidget(self.activity2_2)
        self.widget_30.setObjectName(u"widget_30")
        self.verticalLayout_34 = QVBoxLayout(self.widget_30)
        self.verticalLayout_34.setSpacing(4)
        self.verticalLayout_34.setObjectName(u"verticalLayout_34")
        self.label_37 = QLabel(self.widget_30)
        self.label_37.setObjectName(u"label_37")
        self.label_37.setStyleSheet(u"font: 500 11pt \"Inter 18pt 18pt Medium\";\n"
"color : #f7565e")

        self.verticalLayout_34.addWidget(self.label_37)

        self.label_58 = QLabel(self.widget_30)
        self.label_58.setObjectName(u"label_58")
        self.label_58.setStyleSheet(u"font: 9pt \"Inter 24pt\";\n"
"color : #9c98d5;")

        self.verticalLayout_34.addWidget(self.label_58)

        self.label_59 = QLabel(self.widget_30)
        self.label_59.setObjectName(u"label_59")
        self.label_59.setStyleSheet(u"font: 9pt \"Inter 24pt\";\n"
"color : #9c98d5;")

        self.verticalLayout_34.addWidget(self.label_59)


        self.horizontalLayout_24.addWidget(self.widget_30, 0, Qt.AlignmentFlag.AlignTop)


        self.verticalLayout_32.addWidget(self.activity2_2, 0, Qt.AlignmentFlag.AlignVCenter)


        self.verticalLayout_31.addWidget(self.content_3)


        self.horizontalLayout_17.addWidget(self.recentCard_2, 0, Qt.AlignmentFlag.AlignTop)

        self.quickStatsCard_2 = QFrame(self.liste_cards_2)
        self.quickStatsCard_2.setObjectName(u"quickStatsCard_2")
        sizePolicy.setHeightForWidth(self.quickStatsCard_2.sizePolicy().hasHeightForWidth())
        self.quickStatsCard_2.setSizePolicy(sizePolicy)
        self.quickStatsCard_2.setMinimumSize(QSize(400, 200))
        self.quickStatsCard_2.setMaximumSize(QSize(1000, 16777215))
        self.quickStatsCard_2.setStyleSheet(u"QFrame#quickStatsCard_2 {\n"
"    background-color: qlineargradient(\n"
"        x1:0, y1:0, x2:1, y2:1,\n"
"        stop:0   rgba(24, 20, 106, 153),\n"
"        stop:0.5 rgba(14, 15, 53, 153),\n"
"        stop:1   rgba(29, 23, 89, 153)\n"
"    );\n"
"    border: 1px solid rgba(90, 77, 220, 90);\n"
"    border-radius: 20px;\n"
"	padding : 5px;\n"
"}\n"
"\n"
"QFrame#quickStatsCard_2 * {\n"
"	background-color:transparent;\n"
"}")
        self.quickStatsCard_2.setFrameShape(QFrame.Shape.StyledPanel)
        self.quickStatsCard_2.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_35 = QVBoxLayout(self.quickStatsCard_2)
        self.verticalLayout_35.setSpacing(0)
        self.verticalLayout_35.setObjectName(u"verticalLayout_35")
        self.verticalLayout_35.setContentsMargins(0, 0, 0, 0)
        self.header_recentActivity_4 = QWidget(self.quickStatsCard_2)
        self.header_recentActivity_4.setObjectName(u"header_recentActivity_4")
        self.header_recentActivity_4.setStyleSheet(u"#header_recentActivity_4{\n"
"border:none;\n"
"border-bottom : 1px solid rgb(58, 52, 103);\n"
"}")
        self.horizontalLayout_25 = QHBoxLayout(self.header_recentActivity_4)
        self.horizontalLayout_25.setSpacing(0)
        self.horizontalLayout_25.setObjectName(u"horizontalLayout_25")
        self.horizontalLayout_25.setContentsMargins(0, 0, 5, 7)
        self.widget_31 = QWidget(self.header_recentActivity_4)
        self.widget_31.setObjectName(u"widget_31")
        self.horizontalLayout_26 = QHBoxLayout(self.widget_31)
        self.horizontalLayout_26.setSpacing(15)
        self.horizontalLayout_26.setObjectName(u"horizontalLayout_26")
        self.horizontalLayout_26.setContentsMargins(-1, -1, -1, 9)
        self.label_38 = QLabel(self.widget_31)
        self.label_38.setObjectName(u"label_38")
        self.label_38.setPixmap(QPixmap(u":/Images/Images/stat_icon.png"))

        self.horizontalLayout_26.addWidget(self.label_38)

        self.label_39 = QLabel(self.widget_31)
        self.label_39.setObjectName(u"label_39")
        self.label_39.setStyleSheet(u"font-size : 16px")

        self.horizontalLayout_26.addWidget(self.label_39, 0, Qt.AlignmentFlag.AlignVCenter)


        self.horizontalLayout_25.addWidget(self.widget_31, 0, Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)


        self.verticalLayout_35.addWidget(self.header_recentActivity_4, 0, Qt.AlignmentFlag.AlignTop)

        self.content_4 = QWidget(self.quickStatsCard_2)
        self.content_4.setObjectName(u"content_4")
        sizePolicy3.setHeightForWidth(self.content_4.sizePolicy().hasHeightForWidth())
        self.content_4.setSizePolicy(sizePolicy3)
        self.content_4.setStyleSheet(u"")
        self.gridLayout_2 = QGridLayout(self.content_4)
        self.gridLayout_2.setSpacing(10)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.statStaysCard_2 = QWidget(self.content_4)
        self.statStaysCard_2.setObjectName(u"statStaysCard_2")
        self.statStaysCard_2.setStyleSheet(u"#statStaysCard_2 {\n"
"    background-color: qlineargradient(\n"
"        x1:0, y1:0, x2:1, y2:1,\n"
"        stop:0   rgba(33, 20, 111, 178),\n"
"        stop:0.5 rgba(28, 20, 89, 178),\n"
"        stop:1   rgba(22, 19, 75, 178)\n"
"    );\n"
"    border: 1px solid rgba(90, 77, 220, 90);\n"
"    border-radius: 18px;\n"
"}")
        self.horizontalLayout_27 = QHBoxLayout(self.statStaysCard_2)
        self.horizontalLayout_27.setSpacing(5)
        self.horizontalLayout_27.setObjectName(u"horizontalLayout_27")
        self.horizontalLayout_27.setContentsMargins(15, 10, 15, 10)
        self.label_60 = QLabel(self.statStaysCard_2)
        self.label_60.setObjectName(u"label_60")
        self.label_60.setMinimumSize(QSize(45, 45))
        self.label_60.setMaximumSize(QSize(45, 45))
        self.label_60.setStyleSheet(u"padding : 10px;\n"
"background-color : rgba(134, 71, 253, 20);\n"
"border : 1px solid rgba(134, 71, 253, 20);\n"
"border-radius : 20px")
        self.label_60.setPixmap(QPixmap(u":/Images/Images/bed_icon.png"))
        self.label_60.setScaledContents(True)
        self.label_60.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_27.addWidget(self.label_60)

        self.widget_32 = QWidget(self.statStaysCard_2)
        self.widget_32.setObjectName(u"widget_32")
        self.widget_32.setStyleSheet(u"")
        self.verticalLayout_36 = QVBoxLayout(self.widget_32)
        self.verticalLayout_36.setSpacing(3)
        self.verticalLayout_36.setObjectName(u"verticalLayout_36")
        self.label_61 = QLabel(self.widget_32)
        self.label_61.setObjectName(u"label_61")
        self.label_61.setStyleSheet(u"font: 600 16pt \"Inter 24pt\";")

        self.verticalLayout_36.addWidget(self.label_61)

        self.label_62 = QLabel(self.widget_32)
        self.label_62.setObjectName(u"label_62")
        self.label_62.setStyleSheet(u"font: 8pt \"Inter 24pt\";\n"
"color : #9c98d5;")

        self.verticalLayout_36.addWidget(self.label_62)


        self.horizontalLayout_27.addWidget(self.widget_32)

        self.pushButton_10 = QPushButton(self.statStaysCard_2)
        self.pushButton_10.setObjectName(u"pushButton_10")
        self.pushButton_10.setStyleSheet(u"color : #35d7ad;\n"
"background-color : rgba(53, 215, 173, 20);\n"
"border : 1px solid rgba(53, 215, 173, 20);\n"
"border-radius : 5px;\n"
"padding : 1px 2px;\n"
"font-size : 9px;\n"
"font-weight : 500;")
        icon3 = QIcon()
        icon3.addFile(u":/Images/Images/topArrow_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton_10.setIcon(icon3)
        self.pushButton_10.setIconSize(QSize(9, 9))

        self.horizontalLayout_27.addWidget(self.pushButton_10)


        self.gridLayout_2.addWidget(self.statStaysCard_2, 0, 0, 1, 1)

        self.statTotalGuestsCard_2 = QWidget(self.content_4)
        self.statTotalGuestsCard_2.setObjectName(u"statTotalGuestsCard_2")
        self.statTotalGuestsCard_2.setStyleSheet(u"#statTotalGuestsCard_2 {\n"
"    background-color: qlineargradient(\n"
"        x1:0, y1:0, x2:1, y2:1,\n"
"        stop:0   rgba(33, 20, 111, 178),\n"
"        stop:0.5 rgba(28, 20, 89, 178),\n"
"        stop:1   rgba(22, 19, 75, 178)\n"
"    );\n"
"    border: 1px solid rgba(90, 77, 220, 90);\n"
"    border-radius: 18px;\n"
"}")
        self.horizontalLayout_28 = QHBoxLayout(self.statTotalGuestsCard_2)
        self.horizontalLayout_28.setSpacing(0)
        self.horizontalLayout_28.setObjectName(u"horizontalLayout_28")
        self.horizontalLayout_28.setContentsMargins(15, 10, 15, 10)
        self.label_63 = QLabel(self.statTotalGuestsCard_2)
        self.label_63.setObjectName(u"label_63")
        self.label_63.setMinimumSize(QSize(45, 45))
        self.label_63.setMaximumSize(QSize(45, 45))
        self.label_63.setStyleSheet(u"padding : 10px;\n"
"background-color : rgba(107, 180, 254, 20);\n"
"border : 1px solid rgba(107, 180, 254, 20);\n"
"border-radius : 20px")
        self.label_63.setPixmap(QPixmap(u":/Images/Images/users_icon.png"))
        self.label_63.setScaledContents(True)
        self.label_63.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_28.addWidget(self.label_63, 0, Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignVCenter)

        self.widget_33 = QWidget(self.statTotalGuestsCard_2)
        self.widget_33.setObjectName(u"widget_33")
        self.widget_33.setStyleSheet(u"")
        self.verticalLayout_37 = QVBoxLayout(self.widget_33)
        self.verticalLayout_37.setSpacing(3)
        self.verticalLayout_37.setObjectName(u"verticalLayout_37")
        self.verticalLayout_37.setContentsMargins(13, -1, 5, -1)
        self.label_64 = QLabel(self.widget_33)
        self.label_64.setObjectName(u"label_64")
        self.label_64.setStyleSheet(u"font: 600 16pt \"Inter 24pt\";")

        self.verticalLayout_37.addWidget(self.label_64)

        self.label_65 = QLabel(self.widget_33)
        self.label_65.setObjectName(u"label_65")
        self.label_65.setStyleSheet(u"font: 8pt \"Inter 24pt\";\n"
"color : #9c98d5;")

        self.verticalLayout_37.addWidget(self.label_65)


        self.horizontalLayout_28.addWidget(self.widget_33, 0, Qt.AlignmentFlag.AlignVCenter)

        self.pushButton_11 = QPushButton(self.statTotalGuestsCard_2)
        self.pushButton_11.setObjectName(u"pushButton_11")
        self.pushButton_11.setStyleSheet(u"color : #35d7ad;\n"
"background-color : rgba(53, 215, 173, 20);\n"
"border : 1px solid rgba(53, 215, 173, 20);\n"
"border-radius : 5px;\n"
"padding : 1px 2px;\n"
"font-size : 9px;\n"
"font-weight : 500;")
        self.pushButton_11.setIcon(icon3)
        self.pushButton_11.setIconSize(QSize(9, 9))

        self.horizontalLayout_28.addWidget(self.pushButton_11, 0, Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignVCenter)


        self.gridLayout_2.addWidget(self.statTotalGuestsCard_2, 0, 1, 1, 1)

        self.statOccupancyRateCard_2 = QWidget(self.content_4)
        self.statOccupancyRateCard_2.setObjectName(u"statOccupancyRateCard_2")
        self.statOccupancyRateCard_2.setStyleSheet(u"#statOccupancyRateCard_2 {\n"
"    background-color: qlineargradient(\n"
"        x1:0, y1:0, x2:1, y2:1,\n"
"        stop:0   rgba(33, 20, 111, 178),\n"
"        stop:0.5 rgba(28, 20, 89, 178),\n"
"        stop:1   rgba(22, 19, 75, 178)\n"
"    );\n"
"    border: 1px solid rgba(90, 77, 220, 90);\n"
"    border-radius: 18px;\n"
"}")
        self.horizontalLayout_29 = QHBoxLayout(self.statOccupancyRateCard_2)
        self.horizontalLayout_29.setSpacing(5)
        self.horizontalLayout_29.setObjectName(u"horizontalLayout_29")
        self.horizontalLayout_29.setContentsMargins(15, 10, 15, 10)
        self.label_66 = QLabel(self.statOccupancyRateCard_2)
        self.label_66.setObjectName(u"label_66")
        self.label_66.setMinimumSize(QSize(45, 45))
        self.label_66.setMaximumSize(QSize(45, 45))
        self.label_66.setStyleSheet(u"padding : 10px;\n"
"background-color :rgba(73, 104, 244, 20);\n"
"border : 1px solid rgba(73, 104, 244, 20);\n"
"border-radius : 20px")
        self.label_66.setPixmap(QPixmap(u":/Images/Images/chart_icon.png"))
        self.label_66.setScaledContents(True)
        self.label_66.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_29.addWidget(self.label_66)

        self.widget_34 = QWidget(self.statOccupancyRateCard_2)
        self.widget_34.setObjectName(u"widget_34")
        self.widget_34.setStyleSheet(u"")
        self.verticalLayout_38 = QVBoxLayout(self.widget_34)
        self.verticalLayout_38.setSpacing(3)
        self.verticalLayout_38.setObjectName(u"verticalLayout_38")
        self.label_67 = QLabel(self.widget_34)
        self.label_67.setObjectName(u"label_67")
        self.label_67.setStyleSheet(u"font: 600 16pt \"Inter 24pt\";")

        self.verticalLayout_38.addWidget(self.label_67)

        self.label_68 = QLabel(self.widget_34)
        self.label_68.setObjectName(u"label_68")
        self.label_68.setStyleSheet(u"font: 8pt \"Inter 24pt\";\n"
"color : #9c98d5;")

        self.verticalLayout_38.addWidget(self.label_68)


        self.horizontalLayout_29.addWidget(self.widget_34)


        self.gridLayout_2.addWidget(self.statOccupancyRateCard_2, 1, 0, 1, 1)

        self.statCustomerRateCard_2 = QWidget(self.content_4)
        self.statCustomerRateCard_2.setObjectName(u"statCustomerRateCard_2")
        self.statCustomerRateCard_2.setStyleSheet(u"#statCustomerRateCard_2 {\n"
"    background-color: qlineargradient(\n"
"        x1:0, y1:0, x2:1, y2:1,\n"
"        stop:0   rgba(33, 20, 111, 178),\n"
"        stop:0.5 rgba(28, 20, 89, 178),\n"
"        stop:1   rgba(22, 19, 75, 178)\n"
"    );\n"
"    border: 1px solid rgba(90, 77, 220, 90);\n"
"    border-radius: 18px;\n"
"}")
        self.horizontalLayout_30 = QHBoxLayout(self.statCustomerRateCard_2)
        self.horizontalLayout_30.setSpacing(5)
        self.horizontalLayout_30.setObjectName(u"horizontalLayout_30")
        self.horizontalLayout_30.setContentsMargins(15, 10, 15, 10)
        self.label_69 = QLabel(self.statCustomerRateCard_2)
        self.label_69.setObjectName(u"label_69")
        self.label_69.setMinimumSize(QSize(45, 45))
        self.label_69.setMaximumSize(QSize(45, 45))
        self.label_69.setStyleSheet(u"padding : 10px;\n"
"background-color : rgba(254, 193, 58, 20);\n"
"border : 1px solid rgba(254, 193, 58, 20);\n"
"border-radius : 20px")
        self.label_69.setPixmap(QPixmap(u":/Images/Images/star_icon.png"))
        self.label_69.setScaledContents(True)
        self.label_69.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_30.addWidget(self.label_69)

        self.widget_35 = QWidget(self.statCustomerRateCard_2)
        self.widget_35.setObjectName(u"widget_35")
        self.widget_35.setStyleSheet(u"")
        self.verticalLayout_39 = QVBoxLayout(self.widget_35)
        self.verticalLayout_39.setSpacing(3)
        self.verticalLayout_39.setObjectName(u"verticalLayout_39")
        self.label_70 = QLabel(self.widget_35)
        self.label_70.setObjectName(u"label_70")
        self.label_70.setStyleSheet(u"font: 600 16pt \"Inter 24pt\";")

        self.verticalLayout_39.addWidget(self.label_70)

        self.label_71 = QLabel(self.widget_35)
        self.label_71.setObjectName(u"label_71")
        self.label_71.setStyleSheet(u"font: 8pt \"Inter 24pt\";\n"
"color : #9c98d5;")

        self.verticalLayout_39.addWidget(self.label_71)


        self.horizontalLayout_30.addWidget(self.widget_35)


        self.gridLayout_2.addWidget(self.statCustomerRateCard_2, 1, 1, 1, 1)


        self.verticalLayout_35.addWidget(self.content_4)


        self.horizontalLayout_17.addWidget(self.quickStatsCard_2, 0, Qt.AlignmentFlag.AlignTop)

        self.bellCard_2 = CustomBellFrameBackground(self.liste_cards_2)
        self.bellCard_2.setObjectName(u"bellCard_2")
        sizePolicy.setHeightForWidth(self.bellCard_2.sizePolicy().hasHeightForWidth())
        self.bellCard_2.setSizePolicy(sizePolicy)
        self.bellCard_2.setMinimumSize(QSize(280, 250))
        self.bellCard_2.setMaximumSize(QSize(400, 16777215))
        self.bellCard_2.setStyleSheet(u"QFrame#bellCard_2 {\n"
"    border: 1px solid rgba(90, 77, 220, 90);\n"
"    border-radius: 20px;\n"
"padding : 10px;\n"
"}\n"
"\n"
"QFrame#bellCard_2 * {\n"
"	background-color:transparent;\n"
"}")
        self.bellCard_2.setFrameShape(QFrame.Shape.StyledPanel)
        self.bellCard_2.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_40 = QVBoxLayout(self.bellCard_2)
        self.verticalLayout_40.setObjectName(u"verticalLayout_40")
        self.widget_36 = QWidget(self.bellCard_2)
        self.widget_36.setObjectName(u"widget_36")
        self.widget_36.setMaximumSize(QSize(300, 16777215))
        self.verticalLayout_41 = QVBoxLayout(self.widget_36)
        self.verticalLayout_41.setObjectName(u"verticalLayout_41")
        self.widget_37 = QWidget(self.widget_36)
        self.widget_37.setObjectName(u"widget_37")
        self.horizontalLayout_31 = QHBoxLayout(self.widget_37)
        self.horizontalLayout_31.setSpacing(10)
        self.horizontalLayout_31.setObjectName(u"horizontalLayout_31")
        self.horizontalLayout_31.setContentsMargins(0, 0, 0, 0)
        self.label_72 = QLabel(self.widget_37)
        self.label_72.setObjectName(u"label_72")
        self.label_72.setMinimumSize(QSize(40, 40))
        self.label_72.setMaximumSize(QSize(40, 40))
        self.label_72.setPixmap(QPixmap(u":/Images/Images/light_icon.png"))
        self.label_72.setScaledContents(True)

        self.horizontalLayout_31.addWidget(self.label_72)

        self.label_73 = QLabel(self.widget_37)
        self.label_73.setObjectName(u"label_73")
        self.label_73.setStyleSheet(u"font: 600 14pt \"Inter 24pt\";")

        self.horizontalLayout_31.addWidget(self.label_73)


        self.verticalLayout_41.addWidget(self.widget_37)

        self.label_74 = QLabel(self.widget_36)
        self.label_74.setObjectName(u"label_74")
        self.label_74.setStyleSheet(u"font: 10pt \"Inter 24pt\";\n"
"color : #B0B0BE;")
        self.label_74.setWordWrap(True)

        self.verticalLayout_41.addWidget(self.label_74, 0, Qt.AlignmentFlag.AlignTop)

        self.viewGuideBtn_2 = QPushButton(self.widget_36)
        self.viewGuideBtn_2.setObjectName(u"viewGuideBtn_2")
        self.viewGuideBtn_2.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.viewGuideBtn_2.setStyleSheet(u"QPushButton#viewGuideBtn_2 {\n"
"    background-color: qlineargradient(\n"
"        x1:0, y1:0, x2:1, y2:0,\n"
"        stop:0   rgba(59, 17, 180, 178),\n"
"        stop:0.5 rgba(36, 11, 120, 178),\n"
"        stop:1   rgba(39, 14, 144, 178)\n"
"    );\n"
"    border: 1px solid #663BFF;\n"
"    border-radius: 22px;\n"
"    min-height: 44px;\n"
"    padding: 0px 28px;\n"
"    color: #aa8bfc;\n"
"    font-size: 15px;\n"
"    margin-top: 20px;\n"
"}\n"
"\n"
"QPushButton#viewGuideBtn_2:hover {\n"
"    background-color: qlineargradient(\n"
"        x1:0, y1:0, x2:1, y2:0,\n"
"        stop:0   rgba(85, 35, 220, 210),\n"
"        stop:0.5 rgba(60, 25, 170, 210),\n"
"        stop:1   rgba(70, 30, 200, 210)\n"
"    );\n"
"    border: 1px solid #8F6BFF;\n"
"    color: #ffffff;\n"
"}")
        icon4 = QIcon()
        icon4.addFile(u":/Images/Images/openBook_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.viewGuideBtn_2.setIcon(icon4)

        self.verticalLayout_41.addWidget(self.viewGuideBtn_2, 0, Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)


        self.verticalLayout_40.addWidget(self.widget_36)


        self.horizontalLayout_17.addWidget(self.bellCard_2, 0, Qt.AlignmentFlag.AlignTop)


        self.verticalLayout_16.addWidget(self.liste_cards_2)


        self.horizontalLayout.addWidget(self.body)


        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.label_17.setText(QCoreApplication.translate("Form", u"Face Recognition", None))
        self.label_20.setText(QCoreApplication.translate("Form", u"Find Or Identify Guests Instantly", None))
        self.label_21.setText("")
        self.label_22.setText(QCoreApplication.translate("Form", u"Choose an option below the search for a client using theire or start the camera for live detection", None))
        self.label_23.setText("")
        self.label_24.setText(QCoreApplication.translate("Form", u"Search by Photo", None))
        self.description_search_by_file_2.setText(QCoreApplication.translate("Form", u"Upload a guest photo from your device", None))
        self.pushButton_4.setText(QCoreApplication.translate("Form", u"  Choose Photo", None))
        self.label_25.setText("")
        self.label_26.setText(QCoreApplication.translate("Form", u"Open Camera", None))
        self.description_search_by_live_camera_2.setText(QCoreApplication.translate("Form", u"Start live camera for face detection", None))
        self.pushButton_5.setText(QCoreApplication.translate("Form", u"  Open Camera", None))
        self.label_27.setText("")
        self.label_34.setText(QCoreApplication.translate("Form", u"Recent Activity", None))
        self.pushButton_6.setText(QCoreApplication.translate("Form", u"View All  ", None))
        self.label_53.setText("")
        self.label_54.setText("")
        self.label_55.setText(QCoreApplication.translate("Form", u"Haider Haj Ali", None))
        self.label_56.setText(QCoreApplication.translate("Form", u"Check In \u2022 14:37", None))
        self.label_57.setText(QCoreApplication.translate("Form", u"Room 18", None))
        self.label_35.setText("")
        self.label_36.setText("")
        self.label_37.setText(QCoreApplication.translate("Form", u"Alert : Suspicious Persone", None))
        self.label_58.setText(QCoreApplication.translate("Form", u"13:50 \u2022 Blacklisted", None))
        self.label_59.setText(QCoreApplication.translate("Form", u"(Attempted Access)", None))
        self.label_38.setText("")
        self.label_39.setText(QCoreApplication.translate("Form", u"Quick Stats", None))
        self.label_60.setText("")
        self.label_61.setText(QCoreApplication.translate("Form", u"126", None))
        self.label_62.setText(QCoreApplication.translate("Form", u"Total Stays", None))
        self.pushButton_10.setText(QCoreApplication.translate("Form", u"12%", None))
        self.label_63.setText("")
        self.label_64.setText(QCoreApplication.translate("Form", u"349", None))
        self.label_65.setText(QCoreApplication.translate("Form", u"Total Guests", None))
        self.pushButton_11.setText(QCoreApplication.translate("Form", u"8%", None))
        self.label_66.setText("")
        self.label_67.setText(QCoreApplication.translate("Form", u"84%", None))
        self.label_68.setText(QCoreApplication.translate("Form", u"Occupancy Rate", None))
        self.label_69.setText("")
        self.label_70.setText(QCoreApplication.translate("Form", u"4.8", None))
        self.label_71.setText(QCoreApplication.translate("Form", u"Customer Rating", None))
        self.label_72.setText("")
        self.label_73.setText(QCoreApplication.translate("Form", u"Need Help ?", None))
        self.label_74.setText(QCoreApplication.translate("Form", u"Use the sidebar to manage the reservations, search clients or view reports", None))
        self.viewGuideBtn_2.setText(QCoreApplication.translate("Form", u"  View Guide", None))
    # retranslateUi

