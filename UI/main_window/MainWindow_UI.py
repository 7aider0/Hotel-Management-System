# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'MainWindow.ui'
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
    QLabel, QMainWindow, QPushButton, QSizePolicy,
    QStackedWidget, QVBoxLayout, QWidget)

from UI.components.Custom_Widget_Background import (CustomBellFrameBackground, CustomSideBarWidgetBackground, CustomWidgetBackground)
from . import MainWindow_Resources_rc

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1352, 768)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.centralwidget.setStyleSheet(u"#SideBar{\n"
"	background-color:red;\n"
"}\n"
"\n"
"QWidget {\n"
"    font-family: \"Inter\";\n"
"    font-size: 14px;\n"
"    color: #FFFFFF;\n"
"}\n"
"\n"
"* {\n"
"	padding : 0;\n"
"	margin : 0;\n"
"}")
        self.horizontalLayout = QHBoxLayout(self.centralwidget)
        self.horizontalLayout.setSpacing(0)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
        self.sideBar = CustomSideBarWidgetBackground(self.centralwidget)
        self.sideBar.setObjectName(u"sideBar")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.sideBar.sizePolicy().hasHeightForWidth())
        self.sideBar.setSizePolicy(sizePolicy)
        self.sideBar.setMinimumSize(QSize(200, 0))
        self.sideBar.setMaximumSize(QSize(200, 16777215))
        self.sideBar.setStyleSheet(u"#sideBar{\n"
"	background-color:#0b0b34;\n"
"	border: 1px solid rgba(90, 77, 220, 90);\n"
"}")
        self.verticalLayout_29 = QVBoxLayout(self.sideBar)
        self.verticalLayout_29.setSpacing(40)
        self.verticalLayout_29.setObjectName(u"verticalLayout_29")
        self.verticalLayout_29.setContentsMargins(-1, 50, -1, -1)
        self.widget_31 = QWidget(self.sideBar)
        self.widget_31.setObjectName(u"widget_31")
        self.verticalLayout_31 = QVBoxLayout(self.widget_31)
        self.verticalLayout_31.setSpacing(20)
        self.verticalLayout_31.setObjectName(u"verticalLayout_31")
        self.verticalLayout_31.setContentsMargins(0, -1, 0, -1)
        self.logo = QLabel(self.widget_31)
        self.logo.setObjectName(u"logo")
        self.logo.setMinimumSize(QSize(100, 100))
        self.logo.setMaximumSize(QSize(150, 100))
        self.logo.setPixmap(QPixmap(u":/Images/Images/logo.png"))
        self.logo.setScaledContents(True)

        self.verticalLayout_31.addWidget(self.logo)

        self.widget_30 = QWidget(self.widget_31)
        self.widget_30.setObjectName(u"widget_30")
        sizePolicy.setHeightForWidth(self.widget_30.sizePolicy().hasHeightForWidth())
        self.widget_30.setSizePolicy(sizePolicy)
        self.verticalLayout_30 = QVBoxLayout(self.widget_30)
        self.verticalLayout_30.setSpacing(15)
        self.verticalLayout_30.setObjectName(u"verticalLayout_30")
        self.verticalLayout_30.setContentsMargins(0, -1, 0, -1)
        self.homeBtn = QPushButton(self.widget_30)
        self.homeBtn.setObjectName(u"homeBtn")
        self.homeBtn.setMinimumSize(QSize(0, 46))
        self.homeBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.homeBtn.setStyleSheet(u"QPushButton#homeBtn {\n"
"    border-width: 1px;\n"
"    border-style: solid;\n"
"	border-color:transparent;\n"
"    border-radius: 14px;\n"
"    min-height: 44px;\n"
"    padding-left: 20px;\n"
"	color : #aa9cfc;\n"
"    font-size: 15px;\n"
"    text-align: left;\n"
"\n"
"}\n"
"\n"
"QPushButton#homeBtn:checked {\n"
"    background-color: qlineargradient(\n"
"        x1:0, y1:0, x2:1, y2:0,\n"
"        stop:0    #7640FC,\n"
"        stop:0.3  #4C16EE,\n"
"        stop:0.55 #3A13BF,\n"
"        stop:0.8  #270F82,\n"
"        stop:1    #290F84\n"
"    );\n"
"    	border: 1px solid #663BFF;\n"
"		color:#fff;\n"
"}")
        icon = QIcon()
        icon.addFile(u":/Images/Images/home_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        icon.addFile(u":/Images/Images/home2_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.On)
        self.homeBtn.setIcon(icon)
        self.homeBtn.setIconSize(QSize(20, 20))
        self.homeBtn.setCheckable(True)
        self.homeBtn.setChecked(True)
        self.homeBtn.setAutoExclusive(True)

        self.verticalLayout_30.addWidget(self.homeBtn)

        self.reservationBtn = QPushButton(self.widget_30)
        self.reservationBtn.setObjectName(u"reservationBtn")
        self.reservationBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.reservationBtn.setStyleSheet(u"QPushButton#reservationBtn {\n"
"    border-width: 1px;\n"
"    border-style: solid;\n"
"	border-color:transparent;\n"
"    border-radius: 14px;\n"
"    min-height: 44px;\n"
"    padding-left: 20px;\n"
"	color : #aa9cfc;\n"
"    font-size: 15px;\n"
"    text-align: left;\n"
"}\n"
"\n"
"QPushButton#reservationBtn:checked {\n"
"    background-color: qlineargradient(\n"
"        x1:0, y1:0, x2:1, y2:0,\n"
"        stop:0    #7640FC,\n"
"        stop:0.3  #4C16EE,\n"
"        stop:0.55 #3A13BF,\n"
"        stop:0.8  #270F82,\n"
"        stop:1    #290F84\n"
"    );\n"
"    border: 1px solid #663BFF;\n"
"		color:#fff;\n"
"}")
        icon1 = QIcon()
        icon1.addFile(u":/Images/Images/booking_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        icon1.addFile(u":/Images/Images/booking2_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.On)
        self.reservationBtn.setIcon(icon1)
        self.reservationBtn.setIconSize(QSize(20, 20))
        self.reservationBtn.setCheckable(True)
        self.reservationBtn.setAutoExclusive(True)

        self.verticalLayout_30.addWidget(self.reservationBtn)

        self.searchBtn = QPushButton(self.widget_30)
        self.searchBtn.setObjectName(u"searchBtn")
        self.searchBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.searchBtn.setStyleSheet(u"QPushButton#searchBtn {\n"
"    border-width: 1px;\n"
"    border-style: solid;\n"
"	border-color:transparent;\n"
"    border-radius: 14px;\n"
"    min-height: 44px;\n"
"    padding-left: 20px;\n"
"	color : #aa9cfc;\n"
"    font-size: 15px;\n"
"    text-align: left;\n"
"}\n"
"\n"
"QPushButton#searchBtn:checked {\n"
"    background-color: qlineargradient(\n"
"        x1:0, y1:0, x2:1, y2:0,\n"
"        stop:0    #7640FC,\n"
"        stop:0.3  #4C16EE,\n"
"        stop:0.55 #3A13BF,\n"
"        stop:0.8  #270F82,\n"
"        stop:1    #290F84\n"
"    );\n"
"    border: 1px solid #663BFF;\n"
"		color:#fff;\n"
"}")
        icon2 = QIcon()
        icon2.addFile(u":/Images/Images/face_scanner_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        icon2.addFile(u":/Images/Images/face_scanner2_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.On)
        self.searchBtn.setIcon(icon2)
        self.searchBtn.setIconSize(QSize(25, 25))
        self.searchBtn.setCheckable(True)
        self.searchBtn.setAutoExclusive(True)

        self.verticalLayout_30.addWidget(self.searchBtn)

        self.guestsBtn = QPushButton(self.widget_30)
        self.guestsBtn.setObjectName(u"guestsBtn")
        self.guestsBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.guestsBtn.setStyleSheet(u"QPushButton#guestsBtn {\n"
"    border-width: 1px;\n"
"    border-style: solid;\n"
"	border-color:transparent;\n"
"    border-radius: 14px;\n"
"    min-height: 44px;\n"
"    padding-left: 20px;\n"
"	color : #aa9cfc;\n"
"    font-size: 15px;\n"
"    text-align: left;\n"
"}\n"
"\n"
"QPushButton#guestsBtn:checked {\n"
"    background-color: qlineargradient(\n"
"        x1:0, y1:0, x2:1, y2:0,\n"
"        stop:0    #7640FC,\n"
"        stop:0.3  #4C16EE,\n"
"        stop:0.55 #3A13BF,\n"
"        stop:0.8  #270F82,\n"
"        stop:1    #290F84\n"
"    );\n"
"   border: 1px solid #663BFF;\n"
"		color:#fff;\n"
"}")
        icon3 = QIcon()
        icon3.addFile(u":/Images/Images/group_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        icon3.addFile(u":/Images/Images/group2_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.On)
        self.guestsBtn.setIcon(icon3)
        self.guestsBtn.setIconSize(QSize(25, 25))
        self.guestsBtn.setCheckable(True)
        self.guestsBtn.setAutoExclusive(True)

        self.verticalLayout_30.addWidget(self.guestsBtn)

        self.checkInBtn = QPushButton(self.widget_30)
        self.checkInBtn.setObjectName(u"checkInBtn")
        self.checkInBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.checkInBtn.setStyleSheet(u"QPushButton#checkInBtn {\n"
"    border-width: 1px;\n"
"    border-style: solid;\n"
"	border-color:transparent;\n"
"    border-radius: 14px;\n"
"    min-height: 44px;\n"
"    padding-left: 20px;\n"
"	color : #aa9cfc;\n"
"    font-size: 15px;\n"
"    text-align: left;\n"
"}\n"
"\n"
"QPushButton#checkInBtn:checked {\n"
"    background-color: qlineargradient(\n"
"        x1:0, y1:0, x2:1, y2:0,\n"
"        stop:0    #7640FC,\n"
"        stop:0.3  #4C16EE,\n"
"        stop:0.55 #3A13BF,\n"
"        stop:0.8  #270F82,\n"
"        stop:1    #290F84\n"
"    );\n"
"    border: 1px solid #663BFF;\n"
"		color:#fff;\n"
"}")
        icon4 = QIcon()
        icon4.addFile(u":/Images/Images/billing_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        icon4.addFile(u":/Images/Images/billing2_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.On)
        self.checkInBtn.setIcon(icon4)
        self.checkInBtn.setIconSize(QSize(25, 25))
        self.checkInBtn.setCheckable(True)
        self.checkInBtn.setAutoExclusive(True)

        self.verticalLayout_30.addWidget(self.checkInBtn)

        self.reportsBtn = QPushButton(self.widget_30)
        self.reportsBtn.setObjectName(u"reportsBtn")
        self.reportsBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.reportsBtn.setStyleSheet(u"QPushButton#reportsBtn {\n"
"    border-width: 1px;\n"
"    border-style: solid;\n"
"	border-color:transparent;\n"
"    border-radius: 14px;\n"
"    min-height: 44px;\n"
"    padding-left: 20px;\n"
"	color : #aa9cfc;\n"
"    font-size: 15px;\n"
"    text-align: left;\n"
"}\n"
"\n"
"QPushButton#reportsBtn:checked {\n"
"    background-color: qlineargradient(\n"
"        x1:0, y1:0, x2:1, y2:0,\n"
"        stop:0    #7640FC,\n"
"        stop:0.3  #4C16EE,\n"
"        stop:0.55 #3A13BF,\n"
"        stop:0.8  #270F82,\n"
"        stop:1    #290F84\n"
"    );\n"
"   border: 1px solid #663BFF;\n"
"		color:#fff;\n"
"}")
        icon5 = QIcon()
        icon5.addFile(u":/Images/Images/report_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        icon5.addFile(u":/Images/Images/report2_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.On)
        self.reportsBtn.setIcon(icon5)
        self.reportsBtn.setIconSize(QSize(25, 25))
        self.reportsBtn.setCheckable(True)
        self.reportsBtn.setAutoExclusive(True)

        self.verticalLayout_30.addWidget(self.reportsBtn)

        self.settingsBtn = QPushButton(self.widget_30)
        self.settingsBtn.setObjectName(u"settingsBtn")
        self.settingsBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.settingsBtn.setStyleSheet(u"QPushButton#settingsBtn {\n"
"    border-width: 1px;\n"
"    border-style: solid;\n"
"	border-color:transparent;\n"
"    border-radius: 14px;\n"
"    min-height: 44px;\n"
"    padding-left: 20px;\n"
"	color : #aa9cfc;\n"
"    font-size: 15px;\n"
"    text-align: left;\n"
"}\n"
"\n"
"QPushButton#settingsBtn:checked {\n"
"    background-color: qlineargradient(\n"
"        x1:0, y1:0, x2:1, y2:0,\n"
"        stop:0    #7640FC,\n"
"        stop:0.3  #4C16EE,\n"
"        stop:0.55 #3A13BF,\n"
"        stop:0.8  #270F82,\n"
"        stop:1    #290F84\n"
"    );\n"
"    border: 1px solid #663BFF;\n"
"		color:#fff;\n"
"}")
        icon6 = QIcon()
        icon6.addFile(u":/Images/Images/settings_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        icon6.addFile(u":/Images/Images/settings2_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.On)
        self.settingsBtn.setIcon(icon6)
        self.settingsBtn.setIconSize(QSize(20, 20))
        self.settingsBtn.setCheckable(True)
        self.settingsBtn.setAutoExclusive(True)

        self.verticalLayout_30.addWidget(self.settingsBtn)


        self.verticalLayout_31.addWidget(self.widget_30, 0, Qt.AlignmentFlag.AlignTop)


        self.verticalLayout_29.addWidget(self.widget_31)


        self.horizontalLayout.addWidget(self.sideBar)

        self.main_content = QWidget(self.centralwidget)
        self.main_content.setObjectName(u"main_content")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.main_content.sizePolicy().hasHeightForWidth())
        self.main_content.setSizePolicy(sizePolicy1)
        self.main_content.setStyleSheet(u"background-color:#070a23")
        self.verticalLayout = QVBoxLayout(self.main_content)
        self.verticalLayout.setSpacing(0)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(-1, -1, -1, 0)
        self.header = QWidget(self.main_content)
        self.header.setObjectName(u"header")
        sizePolicy1.setHeightForWidth(self.header.sizePolicy().hasHeightForWidth())
        self.header.setSizePolicy(sizePolicy1)
        self.header.setMinimumSize(QSize(0, 0))
        self.header.setMaximumSize(QSize(16777215, 80))
        self.horizontalLayout_23 = QHBoxLayout(self.header)
        self.horizontalLayout_23.setObjectName(u"horizontalLayout_23")
        self.horizontalLayout_23.setContentsMargins(-1, 20, 20, 10)
        self.widget_13 = QWidget(self.header)
        self.widget_13.setObjectName(u"widget_13")
        self.verticalLayout_28 = QVBoxLayout(self.widget_13)
        self.verticalLayout_28.setObjectName(u"verticalLayout_28")
        self.verticalLayout_28.setContentsMargins(-1, 0, -1, 0)
        self.label_58 = QLabel(self.widget_13)
        self.label_58.setObjectName(u"label_58")
        self.label_58.setStyleSheet(u"font: 600 16pt \"Inter 24pt 20pt Medium\";")

        self.verticalLayout_28.addWidget(self.label_58, 0, Qt.AlignmentFlag.AlignVCenter)

        self.label_59 = QLabel(self.widget_13)
        self.label_59.setObjectName(u"label_59")
        self.label_59.setStyleSheet(u"color : #9c98d5;\n"
"font-size : 13px")

        self.verticalLayout_28.addWidget(self.label_59)


        self.horizontalLayout_23.addWidget(self.widget_13, 0, Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)

        self.widget_26 = QWidget(self.header)
        self.widget_26.setObjectName(u"widget_26")
        self.horizontalLayout_24 = QHBoxLayout(self.widget_26)
        self.horizontalLayout_24.setSpacing(20)
        self.horizontalLayout_24.setObjectName(u"horizontalLayout_24")
        self.horizontalLayout_24.setContentsMargins(0, 0, 0, 0)
        self.pushButton_4 = QPushButton(self.widget_26)
        self.pushButton_4.setObjectName(u"pushButton_4")
        self.pushButton_4.setStyleSheet(u"border : none;\n"
"padding:5px 0;")
        icon7 = QIcon()
        icon7.addFile(u":/Images/Images/calendar_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton_4.setIcon(icon7)

        self.horizontalLayout_24.addWidget(self.pushButton_4)

        self.widget_29 = QWidget(self.widget_26)
        self.widget_29.setObjectName(u"widget_29")
        self.widget_29.setMinimumSize(QSize(1, 0))
        self.widget_29.setMaximumSize(QSize(1, 20))
        self.widget_29.setStyleSheet(u"background-color:rgba(90, 77, 220, 90);")

        self.horizontalLayout_24.addWidget(self.widget_29)

        self.pushButton_13 = QPushButton(self.widget_26)
        self.pushButton_13.setObjectName(u"pushButton_13")
        self.pushButton_13.setStyleSheet(u"border : none;\n"
"padding:5px 0;")
        icon8 = QIcon()
        icon8.addFile(u":/Images/Images/time_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton_13.setIcon(icon8)

        self.horizontalLayout_24.addWidget(self.pushButton_13)

        self.widget_28 = QWidget(self.widget_26)
        self.widget_28.setObjectName(u"widget_28")
        self.widget_28.setMaximumSize(QSize(1, 20))
        self.widget_28.setStyleSheet(u"background-color:rgba(90, 77, 220, 90);")

        self.horizontalLayout_24.addWidget(self.widget_28)

        self.account = QWidget(self.widget_26)
        self.account.setObjectName(u"account")
        self.account.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.account.setStyleSheet(u"#account{\n"
"	border-radius : 10px;\n"
"	background-color :rgba(142, 12, 255, 20);\n"
"	padding : 2px 10px \n"
"}\n"
"\n"
"#account *{\n"
"	background-color : transparent\n"
"}")
        self.horizontalLayout_25 = QHBoxLayout(self.account)
        self.horizontalLayout_25.setSpacing(10)
        self.horizontalLayout_25.setObjectName(u"horizontalLayout_25")
        self.horizontalLayout_25.setContentsMargins(20, -1, 20, 9)
        self.label_60 = QLabel(self.account)
        self.label_60.setObjectName(u"label_60")
        self.label_60.setMinimumSize(QSize(35, 35))
        self.label_60.setMaximumSize(QSize(35, 35))
        self.label_60.setStyleSheet(u"border-radius : 5px")
        self.label_60.setPixmap(QPixmap(u":/Images/Images/haider_photo.png"))
        self.label_60.setScaledContents(True)

        self.horizontalLayout_25.addWidget(self.label_60)

        self.label_61 = QLabel(self.account)
        self.label_61.setObjectName(u"label_61")
        self.label_61.setStyleSheet(u"font: 500 10pt \"Inter 24pt\";")

        self.horizontalLayout_25.addWidget(self.label_61)


        self.horizontalLayout_24.addWidget(self.account, 0, Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignVCenter)


        self.horizontalLayout_23.addWidget(self.widget_26, 0, Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTop)


        self.verticalLayout.addWidget(self.header)

        self.stackedWidget = QStackedWidget(self.main_content)
        self.stackedWidget.setObjectName(u"stackedWidget")
        self.homePage = QWidget()
        self.homePage.setObjectName(u"homePage")
        self.horizontalLayout_12 = QHBoxLayout(self.homePage)
        self.horizontalLayout_12.setSpacing(0)
        self.horizontalLayout_12.setObjectName(u"horizontalLayout_12")
        self.horizontalLayout_12.setContentsMargins(0, 0, 0, 0)
        self.body = QWidget(self.homePage)
        self.body.setObjectName(u"body")
        sizePolicy1.setHeightForWidth(self.body.sizePolicy().hasHeightForWidth())
        self.body.setSizePolicy(sizePolicy1)
        self.body.setStyleSheet(u"")
        self.verticalLayout_2 = QVBoxLayout(self.body)
        self.verticalLayout_2.setSpacing(10)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(-1, -1, 15, 0)
        self.hero_banner = CustomWidgetBackground(self.body)
        self.hero_banner.setObjectName(u"hero_banner")
        self.hero_banner.setMinimumSize(QSize(0, 370))
        self.hero_banner.setStyleSheet(u"background-color:#0b0b34;")
        self.verticalLayout_3 = QVBoxLayout(self.hero_banner)
        self.verticalLayout_3.setSpacing(0)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.verticalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.widget_4 = QWidget(self.hero_banner)
        self.widget_4.setObjectName(u"widget_4")
        self.widget_4.setMaximumSize(QSize(620, 16777215))
        self.widget_4.setStyleSheet(u"background:transparent")
        self.verticalLayout_4 = QVBoxLayout(self.widget_4)
        self.verticalLayout_4.setSpacing(0)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.verticalLayout_4.setContentsMargins(9, -1, -1, -1)
        self.widget_6 = QWidget(self.widget_4)
        self.widget_6.setObjectName(u"widget_6")
        self.widget_6.setStyleSheet(u"background:transparent")
        self.verticalLayout_6 = QVBoxLayout(self.widget_6)
        self.verticalLayout_6.setSpacing(15)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.verticalLayout_6.setContentsMargins(30, 30, -1, -1)
        self.widget_10 = QWidget(self.widget_6)
        self.widget_10.setObjectName(u"widget_10")
        self.verticalLayout_11 = QVBoxLayout(self.widget_10)
        self.verticalLayout_11.setSpacing(0)
        self.verticalLayout_11.setObjectName(u"verticalLayout_11")
        self.verticalLayout_11.setContentsMargins(0, 0, -1, 0)
        self.label_2 = QLabel(self.widget_10)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setStyleSheet(u"font: 700 24pt \"Inter 28pt 28pt SemiBold\";")

        self.verticalLayout_11.addWidget(self.label_2)

        self.label_3 = QLabel(self.widget_10)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setStyleSheet(u"font: 500 16pt \"Inter 24pt 20pt Medium\";")

        self.verticalLayout_11.addWidget(self.label_3)


        self.verticalLayout_6.addWidget(self.widget_10)

        self.label_9 = QLabel(self.widget_6)
        self.label_9.setObjectName(u"label_9")
        self.label_9.setMinimumSize(QSize(0, 2))
        self.label_9.setMaximumSize(QSize(70, 2))
        self.label_9.setStyleSheet(u"border-bottom : 3px solid #5017ea;\n"
"max-width : 70px;")

        self.verticalLayout_6.addWidget(self.label_9, 0, Qt.AlignmentFlag.AlignTop)

        self.label_4 = QLabel(self.widget_6)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setMaximumSize(QSize(400, 16777215))
        self.label_4.setStyleSheet(u"\n"
"font: 12pt \"Inter 18pt\";\n"
"color : #9c98d5;\n"
"font-weight:400;")
        self.label_4.setWordWrap(True)

        self.verticalLayout_6.addWidget(self.label_4)


        self.verticalLayout_4.addWidget(self.widget_6, 0, Qt.AlignmentFlag.AlignTop)

        self.widget_3 = QWidget(self.widget_4)
        self.widget_3.setObjectName(u"widget_3")
        self.widget_3.setStyleSheet(u"background:transparent")
        self.horizontalLayout_3 = QHBoxLayout(self.widget_3)
        self.horizontalLayout_3.setSpacing(40)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.searchByPhotoCard = QFrame(self.widget_3)
        self.searchByPhotoCard.setObjectName(u"searchByPhotoCard")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.searchByPhotoCard.sizePolicy().hasHeightForWidth())
        self.searchByPhotoCard.setSizePolicy(sizePolicy2)
        self.searchByPhotoCard.setMinimumSize(QSize(280, 150))
        self.searchByPhotoCard.setMaximumSize(QSize(280, 200))
        self.searchByPhotoCard.setStyleSheet(u"#searchByPhotoCard {\n"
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
"#searchByPhotoCard:hover {\n"
"    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,\n"
"        stop:0 rgba(57, 12, 235, 235),\n"
"        stop:0.35 rgba(34, 30, 120, 235),\n"
"        stop:0.7 rgba(26, 26, 90, 235),\n"
"        stop:1 rgba(14, 18, 70, 235));\n"
"    border: 1px solid #a47dff;\n"
"}")
        self.searchByPhotoCard.setFrameShape(QFrame.Shape.StyledPanel)
        self.searchByPhotoCard.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_5 = QVBoxLayout(self.searchByPhotoCard)
        self.verticalLayout_5.setSpacing(0)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.verticalLayout_5.setContentsMargins(0, 0, 0, 0)
        self.widget_5 = QWidget(self.searchByPhotoCard)
        self.widget_5.setObjectName(u"widget_5")
        sizePolicy2.setHeightForWidth(self.widget_5.sizePolicy().hasHeightForWidth())
        self.widget_5.setSizePolicy(sizePolicy2)
        self.widget_5.setMinimumSize(QSize(250, 60))
        self.widget_5.setMaximumSize(QSize(16777215, 100))
        self.widget_5.setStyleSheet(u"background-color : transparent;")
        self.horizontalLayout_4 = QHBoxLayout(self.widget_5)
        self.horizontalLayout_4.setSpacing(10)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.horizontalLayout_4.setContentsMargins(0, 0, 0, 0)
        self.label_5 = QLabel(self.widget_5)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setMinimumSize(QSize(50, 50))
        self.label_5.setMaximumSize(QSize(50, 50))
        self.label_5.setStyleSheet(u"#label_5{\n"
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
        self.label_5.setPixmap(QPixmap(u":/Images/Images/Image_icon.png"))
        self.label_5.setScaledContents(True)

        self.horizontalLayout_4.addWidget(self.label_5)

        self.widget_7 = QWidget(self.widget_5)
        self.widget_7.setObjectName(u"widget_7")
        self.verticalLayout_9 = QVBoxLayout(self.widget_7)
        self.verticalLayout_9.setSpacing(5)
        self.verticalLayout_9.setObjectName(u"verticalLayout_9")
        self.verticalLayout_9.setContentsMargins(0, 0, 30, 0)
        self.label_8 = QLabel(self.widget_7)
        self.label_8.setObjectName(u"label_8")
        self.label_8.setStyleSheet(u"font: 600 12pt \"Inter 18pt 18pt SemiBold\";\n"
"border : none;")

        self.verticalLayout_9.addWidget(self.label_8, 0, Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.description_search_by_file = QLabel(self.widget_7)
        self.description_search_by_file.setObjectName(u"description_search_by_file")
        sizePolicy1.setHeightForWidth(self.description_search_by_file.sizePolicy().hasHeightForWidth())
        self.description_search_by_file.setSizePolicy(sizePolicy1)
        self.description_search_by_file.setMinimumSize(QSize(150, 30))
        self.description_search_by_file.setMaximumSize(QSize(180, 30))
        self.description_search_by_file.setToolTipDuration(-1)
        self.description_search_by_file.setStyleSheet(u"#description_search_by_file{\n"
"font: 9pt \"Inter 24pt\";\n"
"color : #9c98d5;\n"
"border : none;\n"
"padding : 0;\n"
"}")
        self.description_search_by_file.setWordWrap(True)

        self.verticalLayout_9.addWidget(self.description_search_by_file)


        self.horizontalLayout_4.addWidget(self.widget_7, 0, Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignVCenter)


        self.verticalLayout_5.addWidget(self.widget_5, 0, Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignTop)

        self.pushButton = QPushButton(self.searchByPhotoCard)
        self.pushButton.setObjectName(u"pushButton")
        sizePolicy3 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        sizePolicy3.setHorizontalStretch(0)
        sizePolicy3.setVerticalStretch(0)
        sizePolicy3.setHeightForWidth(self.pushButton.sizePolicy().hasHeightForWidth())
        self.pushButton.setSizePolicy(sizePolicy3)
        self.pushButton.setMinimumSize(QSize(230, 40))
        self.pushButton.setMaximumSize(QSize(250, 40))
        self.pushButton.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.pushButton.setStyleSheet(u"background: qlineargradient(\n"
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
        icon9 = QIcon()
        icon9.addFile(u":/Images/Images/upload_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton.setIcon(icon9)

        self.verticalLayout_5.addWidget(self.pushButton, 0, Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignVCenter)


        self.horizontalLayout_3.addWidget(self.searchByPhotoCard)

        self.openCameraCard = QFrame(self.widget_3)
        self.openCameraCard.setObjectName(u"openCameraCard")
        sizePolicy2.setHeightForWidth(self.openCameraCard.sizePolicy().hasHeightForWidth())
        self.openCameraCard.setSizePolicy(sizePolicy2)
        self.openCameraCard.setMinimumSize(QSize(280, 150))
        self.openCameraCard.setMaximumSize(QSize(280, 200))
        self.openCameraCard.setStyleSheet(u"#openCameraCard {\n"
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
"#openCameraCard:hover{\n"
"		background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0,\n"
"        stop:0 rgba(20, 62, 145, 235),\n"
"        stop:0.15 rgba(16, 46, 115, 235),\n"
"        stop:0.5 rgba(15, 26, 85, 235),\n"
"        stop:0.75 rgba(24, 34, 102, 235),\n"
"        stop:1 rgba(42, 71, 170, 235));\n"
"    	border: 1px solid #5aa9ff;\n"
"}")
        self.openCameraCard.setFrameShape(QFrame.Shape.StyledPanel)
        self.openCameraCard.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_7 = QVBoxLayout(self.openCameraCard)
        self.verticalLayout_7.setSpacing(0)
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.verticalLayout_7.setContentsMargins(0, 0, 0, 0)
        self.widget_8 = QWidget(self.openCameraCard)
        self.widget_8.setObjectName(u"widget_8")
        sizePolicy2.setHeightForWidth(self.widget_8.sizePolicy().hasHeightForWidth())
        self.widget_8.setSizePolicy(sizePolicy2)
        self.widget_8.setMinimumSize(QSize(250, 60))
        self.widget_8.setMaximumSize(QSize(16777215, 100))
        self.widget_8.setStyleSheet(u"background-color : transparent;")
        self.horizontalLayout_5 = QHBoxLayout(self.widget_8)
        self.horizontalLayout_5.setSpacing(10)
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.horizontalLayout_5.setContentsMargins(0, 0, 0, 0)
        self.label_6 = QLabel(self.widget_8)
        self.label_6.setObjectName(u"label_6")
        self.label_6.setMinimumSize(QSize(50, 50))
        self.label_6.setMaximumSize(QSize(50, 50))
        self.label_6.setStyleSheet(u"#label_6{\n"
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
        self.label_6.setPixmap(QPixmap(u":/Images/Images/camera_icon.png"))
        self.label_6.setScaledContents(True)

        self.horizontalLayout_5.addWidget(self.label_6)

        self.widget_9 = QWidget(self.widget_8)
        self.widget_9.setObjectName(u"widget_9")
        self.verticalLayout_10 = QVBoxLayout(self.widget_9)
        self.verticalLayout_10.setSpacing(5)
        self.verticalLayout_10.setObjectName(u"verticalLayout_10")
        self.verticalLayout_10.setContentsMargins(0, 0, 30, 0)
        self.label_10 = QLabel(self.widget_9)
        self.label_10.setObjectName(u"label_10")
        self.label_10.setStyleSheet(u"font: 600 12pt \"Inter 18pt 18pt SemiBold\";\n"
"border : none;")

        self.verticalLayout_10.addWidget(self.label_10, 0, Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.description_search_by_live_camera = QLabel(self.widget_9)
        self.description_search_by_live_camera.setObjectName(u"description_search_by_live_camera")
        sizePolicy1.setHeightForWidth(self.description_search_by_live_camera.sizePolicy().hasHeightForWidth())
        self.description_search_by_live_camera.setSizePolicy(sizePolicy1)
        self.description_search_by_live_camera.setMinimumSize(QSize(150, 30))
        self.description_search_by_live_camera.setMaximumSize(QSize(180, 30))
        self.description_search_by_live_camera.setToolTipDuration(-1)
        self.description_search_by_live_camera.setStyleSheet(u"#description_search_by_live_camera{\n"
"font: 9pt \"Inter 24pt\";\n"
"color : #B0B0BE;\n"
"border : none;\n"
"padding : 0;\n"
"}")
        self.description_search_by_live_camera.setWordWrap(True)

        self.verticalLayout_10.addWidget(self.description_search_by_live_camera)


        self.horizontalLayout_5.addWidget(self.widget_9, 0, Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignVCenter)


        self.verticalLayout_7.addWidget(self.widget_8, 0, Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignTop)

        self.pushButton_2 = QPushButton(self.openCameraCard)
        self.pushButton_2.setObjectName(u"pushButton_2")
        sizePolicy3.setHeightForWidth(self.pushButton_2.sizePolicy().hasHeightForWidth())
        self.pushButton_2.setSizePolicy(sizePolicy3)
        self.pushButton_2.setMinimumSize(QSize(230, 40))
        self.pushButton_2.setMaximumSize(QSize(250, 40))
        self.pushButton_2.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.pushButton_2.setStyleSheet(u"background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0,\n"
"        stop:0 #1346ba, stop:0.35 #0f40aa,\n"
"        stop:0.7 #1450bc, stop:1 #126bde);\n"
"    color: white;\n"
"    border: 1px solid #3d8be8;\n"
"    border-radius: 10px;\n"
"	cursor : pointer;\n"
"\n"
"")
        icon10 = QIcon()
        icon10.addFile(u":/Images/Images/camera_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton_2.setIcon(icon10)

        self.verticalLayout_7.addWidget(self.pushButton_2, 0, Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignVCenter)


        self.horizontalLayout_3.addWidget(self.openCameraCard)


        self.verticalLayout_4.addWidget(self.widget_3, 0, Qt.AlignmentFlag.AlignVCenter)


        self.verticalLayout_3.addWidget(self.widget_4)


        self.verticalLayout_2.addWidget(self.hero_banner)

        self.liste_cards = QWidget(self.body)
        self.liste_cards.setObjectName(u"liste_cards")
        sizePolicy1.setHeightForWidth(self.liste_cards.sizePolicy().hasHeightForWidth())
        self.liste_cards.setSizePolicy(sizePolicy1)
        self.liste_cards.setMinimumSize(QSize(0, 250))
        self.liste_cards.setMaximumSize(QSize(5000, 16777215))
        self.liste_cards.setStyleSheet(u"")
        self.horizontalLayout_2 = QHBoxLayout(self.liste_cards)
        self.horizontalLayout_2.setSpacing(15)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(0, -1, 0, 5)
        self.recentCard = QFrame(self.liste_cards)
        self.recentCard.setObjectName(u"recentCard")
        self.recentCard.setMinimumSize(QSize(400, 200))
        self.recentCard.setMaximumSize(QSize(400, 16777215))
        self.recentCard.setStyleSheet(u"QFrame#recentCard {\n"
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
"QFrame#recentCard * {\n"
"	background-color:transparent;\n"
"}")
        self.recentCard.setFrameShape(QFrame.Shape.StyledPanel)
        self.recentCard.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_8 = QVBoxLayout(self.recentCard)
        self.verticalLayout_8.setSpacing(0)
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.verticalLayout_8.setContentsMargins(0, 0, 0, 0)
        self.header_recentActivity = QWidget(self.recentCard)
        self.header_recentActivity.setObjectName(u"header_recentActivity")
        self.header_recentActivity.setStyleSheet(u"")
        self.horizontalLayout_7 = QHBoxLayout(self.header_recentActivity)
        self.horizontalLayout_7.setSpacing(0)
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.horizontalLayout_7.setContentsMargins(0, 0, 5, 0)
        self.widget_2 = QWidget(self.header_recentActivity)
        self.widget_2.setObjectName(u"widget_2")
        self.horizontalLayout_6 = QHBoxLayout(self.widget_2)
        self.horizontalLayout_6.setSpacing(10)
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.label = QLabel(self.widget_2)
        self.label.setObjectName(u"label")
        self.label.setPixmap(QPixmap(u":/Images/Images/activity_icon.png"))

        self.horizontalLayout_6.addWidget(self.label)

        self.label_7 = QLabel(self.widget_2)
        self.label_7.setObjectName(u"label_7")
        self.label_7.setStyleSheet(u"font-size : 16px")

        self.horizontalLayout_6.addWidget(self.label_7)


        self.horizontalLayout_7.addWidget(self.widget_2, 0, Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.pushButton_3 = QPushButton(self.header_recentActivity)
        self.pushButton_3.setObjectName(u"pushButton_3")
        self.pushButton_3.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.pushButton_3.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.pushButton_3.setStyleSheet(u"border : none;\n"
"color : #8b7cf6;\n"
"font-size : 12px")
        icon11 = QIcon()
        icon11.addFile(u":/Images/Images/rightArrow_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton_3.setIcon(icon11)

        self.horizontalLayout_7.addWidget(self.pushButton_3, 0, Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)


        self.verticalLayout_8.addWidget(self.header_recentActivity, 0, Qt.AlignmentFlag.AlignTop)

        self.content = QWidget(self.recentCard)
        self.content.setObjectName(u"content")
        sizePolicy.setHeightForWidth(self.content.sizePolicy().hasHeightForWidth())
        self.content.setSizePolicy(sizePolicy)
        self.content.setStyleSheet(u"")
        self.verticalLayout_15 = QVBoxLayout(self.content)
        self.verticalLayout_15.setSpacing(2)
        self.verticalLayout_15.setObjectName(u"verticalLayout_15")
        self.verticalLayout_15.setContentsMargins(-1, -1, 4, -1)
        self.activity1 = QWidget(self.content)
        self.activity1.setObjectName(u"activity1")
        self.activity1.setStyleSheet(u"#activity1{\n"
"	border:none;\n"
"	border-top : 1px solid rgba(58, 52, 103,100);\n"
"}\n"
"\n"
"#activity1:hover {\n"
"	background-color: qlineargradient(\n"
"       	 	x1:0, y1:0, x2:1, y2:1,\n"
"       		 stop:0   rgba(38, 30, 140, 185),\n"
"        	 stop:0.5 rgba(22, 22, 75, 185),\n"
"       		 stop:1   rgba(42, 33, 115, 185)\n"
"    );\n"
"}")
        self.horizontalLayout_21 = QHBoxLayout(self.activity1)
        self.horizontalLayout_21.setSpacing(18)
        self.horizontalLayout_21.setObjectName(u"horizontalLayout_21")
        self.horizontalLayout_21.setContentsMargins(-1, 9, -1, 0)
        self.label_48 = QLabel(self.activity1)
        self.label_48.setObjectName(u"label_48")
        self.label_48.setMinimumSize(QSize(40, 40))
        self.label_48.setMaximumSize(QSize(40, 40))
        self.label_48.setPixmap(QPixmap(u":/Images/Images/checkmark_icon.png"))
        self.label_48.setScaledContents(True)

        self.horizontalLayout_21.addWidget(self.label_48)

        self.label_49 = QLabel(self.activity1)
        self.label_49.setObjectName(u"label_49")
        self.label_49.setMinimumSize(QSize(65, 65))
        self.label_49.setMaximumSize(QSize(65, 65))
        self.label_49.setPixmap(QPixmap(u":/Images/Images/haider_photo.png"))
        self.label_49.setScaledContents(True)

        self.horizontalLayout_21.addWidget(self.label_49)

        self.widget_24 = QWidget(self.activity1)
        self.widget_24.setObjectName(u"widget_24")
        self.verticalLayout_26 = QVBoxLayout(self.widget_24)
        self.verticalLayout_26.setSpacing(4)
        self.verticalLayout_26.setObjectName(u"verticalLayout_26")
        self.label_50 = QLabel(self.widget_24)
        self.label_50.setObjectName(u"label_50")
        self.label_50.setStyleSheet(u"font: 500 11pt \"Inter 18pt 18pt Medium\";")

        self.verticalLayout_26.addWidget(self.label_50)

        self.label_51 = QLabel(self.widget_24)
        self.label_51.setObjectName(u"label_51")
        self.label_51.setStyleSheet(u"font: 9pt \"Inter 24pt\";\n"
"color : #9c98d5;")

        self.verticalLayout_26.addWidget(self.label_51)

        self.label_52 = QLabel(self.widget_24)
        self.label_52.setObjectName(u"label_52")
        self.label_52.setStyleSheet(u"font: 9pt \"Inter 24pt\";\n"
"color : #9c98d5;")

        self.verticalLayout_26.addWidget(self.label_52)


        self.horizontalLayout_21.addWidget(self.widget_24, 0, Qt.AlignmentFlag.AlignTop)


        self.verticalLayout_15.addWidget(self.activity1, 0, Qt.AlignmentFlag.AlignVCenter)

        self.activity2 = QWidget(self.content)
        self.activity2.setObjectName(u"activity2")
        self.activity2.setCursor(QCursor(Qt.CursorShape.ForbiddenCursor))
        self.activity2.setStyleSheet(u"#activity2{\n"
"	border-top : 1px solid rgba(58, 52, 103,100);\n"
"}\n"
"\n"
"#activity2:hover{\n"
"	background-color : rgba(247, 86, 94, 20)\n"
"}")
        self.horizontalLayout_11 = QHBoxLayout(self.activity2)
        self.horizontalLayout_11.setSpacing(18)
        self.horizontalLayout_11.setObjectName(u"horizontalLayout_11")
        self.horizontalLayout_11.setContentsMargins(-1, 9, -1, 0)
        self.label_16 = QLabel(self.activity2)
        self.label_16.setObjectName(u"label_16")
        self.label_16.setMinimumSize(QSize(40, 40))
        self.label_16.setMaximumSize(QSize(40, 40))
        self.label_16.setPixmap(QPixmap(u":/Images/Images/warning_icon.png"))
        self.label_16.setScaledContents(True)

        self.horizontalLayout_11.addWidget(self.label_16)

        self.label_18 = QLabel(self.activity2)
        self.label_18.setObjectName(u"label_18")
        self.label_18.setMinimumSize(QSize(65, 65))
        self.label_18.setMaximumSize(QSize(65, 65))
        self.label_18.setPixmap(QPixmap(u":/Images/Images/maskedMan_photo.png"))
        self.label_18.setScaledContents(True)

        self.horizontalLayout_11.addWidget(self.label_18)

        self.widget_14 = QWidget(self.activity2)
        self.widget_14.setObjectName(u"widget_14")
        self.verticalLayout_25 = QVBoxLayout(self.widget_14)
        self.verticalLayout_25.setSpacing(4)
        self.verticalLayout_25.setObjectName(u"verticalLayout_25")
        self.label_19 = QLabel(self.widget_14)
        self.label_19.setObjectName(u"label_19")
        self.label_19.setStyleSheet(u"font: 500 11pt \"Inter 18pt 18pt Medium\";\n"
"color : #f7565e")

        self.verticalLayout_25.addWidget(self.label_19)

        self.label_46 = QLabel(self.widget_14)
        self.label_46.setObjectName(u"label_46")
        self.label_46.setStyleSheet(u"font: 9pt \"Inter 24pt\";\n"
"color : #9c98d5;")

        self.verticalLayout_25.addWidget(self.label_46)

        self.label_47 = QLabel(self.widget_14)
        self.label_47.setObjectName(u"label_47")
        self.label_47.setStyleSheet(u"font: 9pt \"Inter 24pt\";\n"
"color : #9c98d5;")

        self.verticalLayout_25.addWidget(self.label_47)


        self.horizontalLayout_11.addWidget(self.widget_14, 0, Qt.AlignmentFlag.AlignTop)


        self.verticalLayout_15.addWidget(self.activity2, 0, Qt.AlignmentFlag.AlignVCenter)


        self.verticalLayout_8.addWidget(self.content)


        self.horizontalLayout_2.addWidget(self.recentCard, 0, Qt.AlignmentFlag.AlignTop)

        self.quickStatsCard = QFrame(self.liste_cards)
        self.quickStatsCard.setObjectName(u"quickStatsCard")
        sizePolicy1.setHeightForWidth(self.quickStatsCard.sizePolicy().hasHeightForWidth())
        self.quickStatsCard.setSizePolicy(sizePolicy1)
        self.quickStatsCard.setMinimumSize(QSize(400, 200))
        self.quickStatsCard.setMaximumSize(QSize(1000, 16777215))
        self.quickStatsCard.setStyleSheet(u"QFrame#quickStatsCard {\n"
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
"QFrame#quickStatsCard * {\n"
"	background-color:transparent;\n"
"}")
        self.quickStatsCard.setFrameShape(QFrame.Shape.StyledPanel)
        self.quickStatsCard.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_12 = QVBoxLayout(self.quickStatsCard)
        self.verticalLayout_12.setSpacing(0)
        self.verticalLayout_12.setObjectName(u"verticalLayout_12")
        self.verticalLayout_12.setContentsMargins(0, 0, 0, 0)
        self.header_recentActivity_2 = QWidget(self.quickStatsCard)
        self.header_recentActivity_2.setObjectName(u"header_recentActivity_2")
        self.header_recentActivity_2.setStyleSheet(u"#header_recentActivity{\n"
"border:none;\n"
"border-bottom : 1px solid rgb(58, 52, 103);\n"
"}")
        self.horizontalLayout_8 = QHBoxLayout(self.header_recentActivity_2)
        self.horizontalLayout_8.setSpacing(0)
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.horizontalLayout_8.setContentsMargins(0, 0, 5, 7)
        self.widget_11 = QWidget(self.header_recentActivity_2)
        self.widget_11.setObjectName(u"widget_11")
        self.horizontalLayout_9 = QHBoxLayout(self.widget_11)
        self.horizontalLayout_9.setSpacing(15)
        self.horizontalLayout_9.setObjectName(u"horizontalLayout_9")
        self.horizontalLayout_9.setContentsMargins(-1, -1, -1, 9)
        self.label_11 = QLabel(self.widget_11)
        self.label_11.setObjectName(u"label_11")
        self.label_11.setPixmap(QPixmap(u":/Images/Images/stat_icon.png"))

        self.horizontalLayout_9.addWidget(self.label_11)

        self.label_12 = QLabel(self.widget_11)
        self.label_12.setObjectName(u"label_12")
        self.label_12.setStyleSheet(u"font-size : 16px")

        self.horizontalLayout_9.addWidget(self.label_12, 0, Qt.AlignmentFlag.AlignVCenter)


        self.horizontalLayout_8.addWidget(self.widget_11, 0, Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)


        self.verticalLayout_12.addWidget(self.header_recentActivity_2, 0, Qt.AlignmentFlag.AlignTop)

        self.content_2 = QWidget(self.quickStatsCard)
        self.content_2.setObjectName(u"content_2")
        sizePolicy.setHeightForWidth(self.content_2.sizePolicy().hasHeightForWidth())
        self.content_2.setSizePolicy(sizePolicy)
        self.content_2.setStyleSheet(u"")
        self.gridLayout = QGridLayout(self.content_2)
        self.gridLayout.setSpacing(10)
        self.gridLayout.setObjectName(u"gridLayout")
        self.statStaysCard = QWidget(self.content_2)
        self.statStaysCard.setObjectName(u"statStaysCard")
        self.statStaysCard.setStyleSheet(u"#statStaysCard {\n"
"    background-color: qlineargradient(\n"
"        x1:0, y1:0, x2:1, y2:1,\n"
"        stop:0   rgba(33, 20, 111, 178),\n"
"        stop:0.5 rgba(28, 20, 89, 178),\n"
"        stop:1   rgba(22, 19, 75, 178)\n"
"    );\n"
"    border: 1px solid rgba(90, 77, 220, 90);\n"
"    border-radius: 18px;\n"
"}")
        self.horizontalLayout_16 = QHBoxLayout(self.statStaysCard)
        self.horizontalLayout_16.setSpacing(5)
        self.horizontalLayout_16.setObjectName(u"horizontalLayout_16")
        self.horizontalLayout_16.setContentsMargins(15, 10, 15, 10)
        self.label_31 = QLabel(self.statStaysCard)
        self.label_31.setObjectName(u"label_31")
        self.label_31.setMinimumSize(QSize(45, 45))
        self.label_31.setMaximumSize(QSize(45, 45))
        self.label_31.setStyleSheet(u"padding : 10px;\n"
"background-color : rgba(134, 71, 253, 20);\n"
"border : 1px solid rgba(134, 71, 253, 20);\n"
"border-radius : 20px")
        self.label_31.setPixmap(QPixmap(u":/Images/Images/bed_icon.png"))
        self.label_31.setScaledContents(True)
        self.label_31.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_16.addWidget(self.label_31)

        self.widget_19 = QWidget(self.statStaysCard)
        self.widget_19.setObjectName(u"widget_19")
        self.widget_19.setStyleSheet(u"")
        self.verticalLayout_20 = QVBoxLayout(self.widget_19)
        self.verticalLayout_20.setSpacing(3)
        self.verticalLayout_20.setObjectName(u"verticalLayout_20")
        self.label_32 = QLabel(self.widget_19)
        self.label_32.setObjectName(u"label_32")
        self.label_32.setStyleSheet(u"font: 600 16pt \"Inter 24pt\";")

        self.verticalLayout_20.addWidget(self.label_32)

        self.label_33 = QLabel(self.widget_19)
        self.label_33.setObjectName(u"label_33")
        self.label_33.setStyleSheet(u"font: 8pt \"Inter 24pt\";\n"
"color : #9c98d5;")

        self.verticalLayout_20.addWidget(self.label_33)


        self.horizontalLayout_16.addWidget(self.widget_19)

        self.pushButton_9 = QPushButton(self.statStaysCard)
        self.pushButton_9.setObjectName(u"pushButton_9")
        self.pushButton_9.setStyleSheet(u"color : #35d7ad;\n"
"background-color : rgba(53, 215, 173, 20);\n"
"border : 1px solid rgba(53, 215, 173, 20);\n"
"border-radius : 5px;\n"
"padding : 1px 2px;\n"
"font-size : 9px;\n"
"font-weight : 500;")
        icon12 = QIcon()
        icon12.addFile(u":/Images/Images/topArrow_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton_9.setIcon(icon12)
        self.pushButton_9.setIconSize(QSize(9, 9))

        self.horizontalLayout_16.addWidget(self.pushButton_9)


        self.gridLayout.addWidget(self.statStaysCard, 0, 0, 1, 1)

        self.statTotalGuestsCard = QWidget(self.content_2)
        self.statTotalGuestsCard.setObjectName(u"statTotalGuestsCard")
        self.statTotalGuestsCard.setStyleSheet(u"#statTotalGuestsCard {\n"
"    background-color: qlineargradient(\n"
"        x1:0, y1:0, x2:1, y2:1,\n"
"        stop:0   rgba(33, 20, 111, 178),\n"
"        stop:0.5 rgba(28, 20, 89, 178),\n"
"        stop:1   rgba(22, 19, 75, 178)\n"
"    );\n"
"    border: 1px solid rgba(90, 77, 220, 90);\n"
"    border-radius: 18px;\n"
"}")
        self.horizontalLayout_15 = QHBoxLayout(self.statTotalGuestsCard)
        self.horizontalLayout_15.setSpacing(0)
        self.horizontalLayout_15.setObjectName(u"horizontalLayout_15")
        self.horizontalLayout_15.setContentsMargins(15, 10, 15, 10)
        self.label_28 = QLabel(self.statTotalGuestsCard)
        self.label_28.setObjectName(u"label_28")
        self.label_28.setMinimumSize(QSize(45, 45))
        self.label_28.setMaximumSize(QSize(45, 45))
        self.label_28.setStyleSheet(u"padding : 10px;\n"
"background-color : rgba(107, 180, 254, 20);\n"
"border : 1px solid rgba(107, 180, 254, 20);\n"
"border-radius : 20px")
        self.label_28.setPixmap(QPixmap(u":/Images/Images/users_icon.png"))
        self.label_28.setScaledContents(True)
        self.label_28.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_15.addWidget(self.label_28, 0, Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignVCenter)

        self.widget_18 = QWidget(self.statTotalGuestsCard)
        self.widget_18.setObjectName(u"widget_18")
        self.widget_18.setStyleSheet(u"")
        self.verticalLayout_19 = QVBoxLayout(self.widget_18)
        self.verticalLayout_19.setSpacing(3)
        self.verticalLayout_19.setObjectName(u"verticalLayout_19")
        self.verticalLayout_19.setContentsMargins(13, -1, 5, -1)
        self.label_29 = QLabel(self.widget_18)
        self.label_29.setObjectName(u"label_29")
        self.label_29.setStyleSheet(u"font: 600 16pt \"Inter 24pt\";")

        self.verticalLayout_19.addWidget(self.label_29)

        self.label_30 = QLabel(self.widget_18)
        self.label_30.setObjectName(u"label_30")
        self.label_30.setStyleSheet(u"font: 8pt \"Inter 24pt\";\n"
"color : #9c98d5;")

        self.verticalLayout_19.addWidget(self.label_30)


        self.horizontalLayout_15.addWidget(self.widget_18, 0, Qt.AlignmentFlag.AlignVCenter)

        self.pushButton_8 = QPushButton(self.statTotalGuestsCard)
        self.pushButton_8.setObjectName(u"pushButton_8")
        self.pushButton_8.setStyleSheet(u"color : #35d7ad;\n"
"background-color : rgba(53, 215, 173, 20);\n"
"border : 1px solid rgba(53, 215, 173, 20);\n"
"border-radius : 5px;\n"
"padding : 1px 2px;\n"
"font-size : 9px;\n"
"font-weight : 500;")
        self.pushButton_8.setIcon(icon12)
        self.pushButton_8.setIconSize(QSize(9, 9))

        self.horizontalLayout_15.addWidget(self.pushButton_8, 0, Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignVCenter)


        self.gridLayout.addWidget(self.statTotalGuestsCard, 0, 1, 1, 1)

        self.statOccupancyRateCard = QWidget(self.content_2)
        self.statOccupancyRateCard.setObjectName(u"statOccupancyRateCard")
        self.statOccupancyRateCard.setStyleSheet(u"#statOccupancyRateCard {\n"
"    background-color: qlineargradient(\n"
"        x1:0, y1:0, x2:1, y2:1,\n"
"        stop:0   rgba(33, 20, 111, 178),\n"
"        stop:0.5 rgba(28, 20, 89, 178),\n"
"        stop:1   rgba(22, 19, 75, 178)\n"
"    );\n"
"    border: 1px solid rgba(90, 77, 220, 90);\n"
"    border-radius: 18px;\n"
"}")
        self.horizontalLayout_19 = QHBoxLayout(self.statOccupancyRateCard)
        self.horizontalLayout_19.setSpacing(5)
        self.horizontalLayout_19.setObjectName(u"horizontalLayout_19")
        self.horizontalLayout_19.setContentsMargins(15, 10, 15, 10)
        self.label_40 = QLabel(self.statOccupancyRateCard)
        self.label_40.setObjectName(u"label_40")
        self.label_40.setMinimumSize(QSize(45, 45))
        self.label_40.setMaximumSize(QSize(45, 45))
        self.label_40.setStyleSheet(u"padding : 10px;\n"
"background-color :rgba(73, 104, 244, 20);\n"
"border : 1px solid rgba(73, 104, 244, 20);\n"
"border-radius : 20px")
        self.label_40.setPixmap(QPixmap(u":/Images/Images/chart_icon.png"))
        self.label_40.setScaledContents(True)
        self.label_40.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_19.addWidget(self.label_40)

        self.widget_22 = QWidget(self.statOccupancyRateCard)
        self.widget_22.setObjectName(u"widget_22")
        self.widget_22.setStyleSheet(u"")
        self.verticalLayout_23 = QVBoxLayout(self.widget_22)
        self.verticalLayout_23.setSpacing(3)
        self.verticalLayout_23.setObjectName(u"verticalLayout_23")
        self.label_41 = QLabel(self.widget_22)
        self.label_41.setObjectName(u"label_41")
        self.label_41.setStyleSheet(u"font: 600 16pt \"Inter 24pt\";")

        self.verticalLayout_23.addWidget(self.label_41)

        self.label_42 = QLabel(self.widget_22)
        self.label_42.setObjectName(u"label_42")
        self.label_42.setStyleSheet(u"font: 8pt \"Inter 24pt\";\n"
"color : #9c98d5;")

        self.verticalLayout_23.addWidget(self.label_42)


        self.horizontalLayout_19.addWidget(self.widget_22)


        self.gridLayout.addWidget(self.statOccupancyRateCard, 1, 0, 1, 1)

        self.statCustomerRateCard = QWidget(self.content_2)
        self.statCustomerRateCard.setObjectName(u"statCustomerRateCard")
        self.statCustomerRateCard.setStyleSheet(u"#statCustomerRateCard {\n"
"    background-color: qlineargradient(\n"
"        x1:0, y1:0, x2:1, y2:1,\n"
"        stop:0   rgba(33, 20, 111, 178),\n"
"        stop:0.5 rgba(28, 20, 89, 178),\n"
"        stop:1   rgba(22, 19, 75, 178)\n"
"    );\n"
"    border: 1px solid rgba(90, 77, 220, 90);\n"
"    border-radius: 18px;\n"
"}")
        self.horizontalLayout_20 = QHBoxLayout(self.statCustomerRateCard)
        self.horizontalLayout_20.setSpacing(5)
        self.horizontalLayout_20.setObjectName(u"horizontalLayout_20")
        self.horizontalLayout_20.setContentsMargins(15, 10, 15, 10)
        self.label_43 = QLabel(self.statCustomerRateCard)
        self.label_43.setObjectName(u"label_43")
        self.label_43.setMinimumSize(QSize(45, 45))
        self.label_43.setMaximumSize(QSize(45, 45))
        self.label_43.setStyleSheet(u"padding : 10px;\n"
"background-color : rgba(254, 193, 58, 20);\n"
"border : 1px solid rgba(254, 193, 58, 20);\n"
"border-radius : 20px")
        self.label_43.setPixmap(QPixmap(u":/Images/Images/star_icon.png"))
        self.label_43.setScaledContents(True)
        self.label_43.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_20.addWidget(self.label_43)

        self.widget_23 = QWidget(self.statCustomerRateCard)
        self.widget_23.setObjectName(u"widget_23")
        self.widget_23.setStyleSheet(u"")
        self.verticalLayout_24 = QVBoxLayout(self.widget_23)
        self.verticalLayout_24.setSpacing(3)
        self.verticalLayout_24.setObjectName(u"verticalLayout_24")
        self.label_44 = QLabel(self.widget_23)
        self.label_44.setObjectName(u"label_44")
        self.label_44.setStyleSheet(u"font: 600 16pt \"Inter 24pt\";")

        self.verticalLayout_24.addWidget(self.label_44)

        self.label_45 = QLabel(self.widget_23)
        self.label_45.setObjectName(u"label_45")
        self.label_45.setStyleSheet(u"font: 8pt \"Inter 24pt\";\n"
"color : #9c98d5;")

        self.verticalLayout_24.addWidget(self.label_45)


        self.horizontalLayout_20.addWidget(self.widget_23)


        self.gridLayout.addWidget(self.statCustomerRateCard, 1, 1, 1, 1)


        self.verticalLayout_12.addWidget(self.content_2)


        self.horizontalLayout_2.addWidget(self.quickStatsCard, 0, Qt.AlignmentFlag.AlignTop)

        self.bellCard = CustomBellFrameBackground(self.liste_cards)
        self.bellCard.setObjectName(u"bellCard")
        sizePolicy1.setHeightForWidth(self.bellCard.sizePolicy().hasHeightForWidth())
        self.bellCard.setSizePolicy(sizePolicy1)
        self.bellCard.setMinimumSize(QSize(280, 250))
        self.bellCard.setMaximumSize(QSize(400, 16777215))
        self.bellCard.setStyleSheet(u"QFrame#bellCard {\n"
"    border: 1px solid rgba(90, 77, 220, 90);\n"
"    border-radius: 20px;\n"
"padding : 10px;\n"
"}\n"
"\n"
"QFrame#bellCard * {\n"
"	background-color:transparent;\n"
"}")
        self.bellCard.setFrameShape(QFrame.Shape.StyledPanel)
        self.bellCard.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_13 = QVBoxLayout(self.bellCard)
        self.verticalLayout_13.setObjectName(u"verticalLayout_13")
        self.widget_12 = QWidget(self.bellCard)
        self.widget_12.setObjectName(u"widget_12")
        self.widget_12.setMaximumSize(QSize(300, 16777215))
        self.verticalLayout_14 = QVBoxLayout(self.widget_12)
        self.verticalLayout_14.setObjectName(u"verticalLayout_14")
        self.widget_15 = QWidget(self.widget_12)
        self.widget_15.setObjectName(u"widget_15")
        self.horizontalLayout_10 = QHBoxLayout(self.widget_15)
        self.horizontalLayout_10.setSpacing(10)
        self.horizontalLayout_10.setObjectName(u"horizontalLayout_10")
        self.horizontalLayout_10.setContentsMargins(0, 0, 0, 0)
        self.label_14 = QLabel(self.widget_15)
        self.label_14.setObjectName(u"label_14")
        self.label_14.setMinimumSize(QSize(40, 40))
        self.label_14.setMaximumSize(QSize(40, 40))
        self.label_14.setPixmap(QPixmap(u":/Images/Images/light_icon.png"))
        self.label_14.setScaledContents(True)

        self.horizontalLayout_10.addWidget(self.label_14)

        self.label_15 = QLabel(self.widget_15)
        self.label_15.setObjectName(u"label_15")
        self.label_15.setStyleSheet(u"font: 600 14pt \"Inter 24pt\";")

        self.horizontalLayout_10.addWidget(self.label_15)


        self.verticalLayout_14.addWidget(self.widget_15)

        self.label_13 = QLabel(self.widget_12)
        self.label_13.setObjectName(u"label_13")
        self.label_13.setStyleSheet(u"font: 10pt \"Inter 24pt\";\n"
"color : #B0B0BE;")
        self.label_13.setWordWrap(True)

        self.verticalLayout_14.addWidget(self.label_13, 0, Qt.AlignmentFlag.AlignTop)

        self.viewGuideBtn = QPushButton(self.widget_12)
        self.viewGuideBtn.setObjectName(u"viewGuideBtn")
        self.viewGuideBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.viewGuideBtn.setStyleSheet(u"QPushButton#viewGuideBtn {\n"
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
"QPushButton#viewGuideBtn:hover {\n"
"    background-color: qlineargradient(\n"
"        x1:0, y1:0, x2:1, y2:0,\n"
"        stop:0   rgba(85, 35, 220, 210),\n"
"        stop:0.5 rgba(60, 25, 170, 210),\n"
"        stop:1   rgba(70, 30, 200, 210)\n"
"    );\n"
"    border: 1px solid #8F6BFF;\n"
"    color: #ffffff;\n"
"}")
        icon13 = QIcon()
        icon13.addFile(u":/Images/Images/openBook_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.viewGuideBtn.setIcon(icon13)

        self.verticalLayout_14.addWidget(self.viewGuideBtn, 0, Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)


        self.verticalLayout_13.addWidget(self.widget_12)


        self.horizontalLayout_2.addWidget(self.bellCard, 0, Qt.AlignmentFlag.AlignTop)


        self.verticalLayout_2.addWidget(self.liste_cards)


        self.horizontalLayout_12.addWidget(self.body)

        self.stackedWidget.addWidget(self.homePage)
        self.reservationPage = QWidget()
        self.reservationPage.setObjectName(u"reservationPage")
        self.stackedWidget.addWidget(self.reservationPage)
        self.searchClientPage = QWidget()
        self.searchClientPage.setObjectName(u"searchClientPage")
        self.horizontalLayout_26 = QHBoxLayout(self.searchClientPage)
        self.horizontalLayout_26.setObjectName(u"horizontalLayout_26")
        self.horizontalLayout_26.setContentsMargins(-1, -1, -1, 0)
        self.stackedWidget.addWidget(self.searchClientPage)
        self.GuestsPage = QWidget()
        self.GuestsPage.setObjectName(u"GuestsPage")
        self.stackedWidget.addWidget(self.GuestsPage)
        self.checkInPage = QWidget()
        self.checkInPage.setObjectName(u"checkInPage")
        self.stackedWidget.addWidget(self.checkInPage)
        self.reportsPage = QWidget()
        self.reportsPage.setObjectName(u"reportsPage")
        self.stackedWidget.addWidget(self.reportsPage)
        self.settingsPage = QWidget()
        self.settingsPage.setObjectName(u"settingsPage")
        self.stackedWidget.addWidget(self.settingsPage)

        self.verticalLayout.addWidget(self.stackedWidget)


        self.horizontalLayout.addWidget(self.main_content)

        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.logo.setText("")
        self.homeBtn.setText(QCoreApplication.translate("MainWindow", u"  Home", None))
        self.reservationBtn.setText(QCoreApplication.translate("MainWindow", u"  Reservations", None))
        self.searchBtn.setText(QCoreApplication.translate("MainWindow", u"  Search Client", None))
        self.guestsBtn.setText(QCoreApplication.translate("MainWindow", u"  Guests", None))
        self.checkInBtn.setText(QCoreApplication.translate("MainWindow", u"  Chec-in", None))
        self.reportsBtn.setText(QCoreApplication.translate("MainWindow", u"  Reports", None))
        self.settingsBtn.setText(QCoreApplication.translate("MainWindow", u"  Settings", None))
        self.label_58.setText(QCoreApplication.translate("MainWindow", u"Welcome Back, Admin", None))
        self.label_59.setText(QCoreApplication.translate("MainWindow", u"Manage your hotel with ease and effeciency", None))
        self.pushButton_4.setText(QCoreApplication.translate("MainWindow", u"  Mon, Apr 28,2026", None))
        self.pushButton_13.setText(QCoreApplication.translate("MainWindow", u"  14:37:20", None))
        self.label_60.setText("")
        self.label_61.setText(QCoreApplication.translate("MainWindow", u"Admin", None))
        self.label_2.setText(QCoreApplication.translate("MainWindow", u"Face Recognition", None))
        self.label_3.setText(QCoreApplication.translate("MainWindow", u"Find Or Identify Guests Instantly", None))
        self.label_9.setText("")
        self.label_4.setText(QCoreApplication.translate("MainWindow", u"Choose an option below the search for a client using theire or start the camera for live detection", None))
        self.label_5.setText("")
        self.label_8.setText(QCoreApplication.translate("MainWindow", u"Search by Photo", None))
        self.description_search_by_file.setText(QCoreApplication.translate("MainWindow", u"Upload a guest photo from your device", None))
        self.pushButton.setText(QCoreApplication.translate("MainWindow", u"  Choose Photo", None))
        self.label_6.setText("")
        self.label_10.setText(QCoreApplication.translate("MainWindow", u"Open Camera", None))
        self.description_search_by_live_camera.setText(QCoreApplication.translate("MainWindow", u"Start live camera for face detection", None))
        self.pushButton_2.setText(QCoreApplication.translate("MainWindow", u"  Open Camera", None))
        self.label.setText("")
        self.label_7.setText(QCoreApplication.translate("MainWindow", u"Recent Activity", None))
        self.pushButton_3.setText(QCoreApplication.translate("MainWindow", u"View All  ", None))
        self.label_48.setText("")
        self.label_49.setText("")
        self.label_50.setText(QCoreApplication.translate("MainWindow", u"Haider Haj Ali", None))
        self.label_51.setText(QCoreApplication.translate("MainWindow", u"Check In \u2022 14:37", None))
        self.label_52.setText(QCoreApplication.translate("MainWindow", u"Room 18", None))
        self.label_16.setText("")
        self.label_18.setText("")
        self.label_19.setText(QCoreApplication.translate("MainWindow", u"Alert : Suspicious Persone", None))
        self.label_46.setText(QCoreApplication.translate("MainWindow", u"13:50 \u2022 Blacklisted", None))
        self.label_47.setText(QCoreApplication.translate("MainWindow", u"(Attempted Access)", None))
        self.label_11.setText("")
        self.label_12.setText(QCoreApplication.translate("MainWindow", u"Quick Stats", None))
        self.label_31.setText("")
        self.label_32.setText(QCoreApplication.translate("MainWindow", u"126", None))
        self.label_33.setText(QCoreApplication.translate("MainWindow", u"Total Stays", None))
        self.pushButton_9.setText(QCoreApplication.translate("MainWindow", u"12%", None))
        self.label_28.setText("")
        self.label_29.setText(QCoreApplication.translate("MainWindow", u"349", None))
        self.label_30.setText(QCoreApplication.translate("MainWindow", u"Total Guests", None))
        self.pushButton_8.setText(QCoreApplication.translate("MainWindow", u"8%", None))
        self.label_40.setText("")
        self.label_41.setText(QCoreApplication.translate("MainWindow", u"84%", None))
        self.label_42.setText(QCoreApplication.translate("MainWindow", u"Occupancy Rate", None))
        self.label_43.setText("")
        self.label_44.setText(QCoreApplication.translate("MainWindow", u"4.8", None))
        self.label_45.setText(QCoreApplication.translate("MainWindow", u"Customer Rating", None))
        self.label_14.setText("")
        self.label_15.setText(QCoreApplication.translate("MainWindow", u"Need Help ?", None))
        self.label_13.setText(QCoreApplication.translate("MainWindow", u"Use the sidebar to manage the reservations, search clients or view reports", None))
        self.viewGuideBtn.setText(QCoreApplication.translate("MainWindow", u"  View Guide", None))
    # retranslateUi

