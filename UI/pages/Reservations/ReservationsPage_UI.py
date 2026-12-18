# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'ReservationsPage.ui'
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
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QCalendarWidget, QFrame,
    QHBoxLayout, QHeaderView, QLabel, QLineEdit,
    QPushButton, QSizePolicy, QSpacerItem, QStackedWidget,
    QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget)

from UI.components.ReservationCalendar import ReservationCalendar
from . import ReservationsPage_Resources_rc

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.setStyleSheet(u"QWidget#Form { background-color: #0b0b34; }")
        Form.resize(1240, 780)
        self.layout_104 = QVBoxLayout(Form)
        self.layout_104.setSpacing(0)
        self.layout_104.setObjectName(u"layout_104")
        self.layout_104.setContentsMargins(22, 18, 22, 16)
        self.pageContent = QWidget(Form)
        self.pageContent.setObjectName(u"pageContent")
        self.pageContent.setStyleSheet(u"background: transparent;")
        self.layout_103 = QVBoxLayout(self.pageContent)
        self.layout_103.setSpacing(16)
        self.layout_103.setObjectName(u"layout_103")
        self.layout_103.setContentsMargins(0, 0, 0, 0)
        self.header = QWidget(self.pageContent)
        self.header.setObjectName(u"header")
        self.header.setStyleSheet(u"background: transparent;")
        self.layout_6 = QHBoxLayout(self.header)
        self.layout_6.setSpacing(10)
        self.layout_6.setObjectName(u"layout_6")
        self.layout_6.setContentsMargins(0, 0, 0, 0)
        self.widget_4 = QWidget(self.header)
        self.widget_4.setObjectName(u"widget_4")
        self.widget_4.setStyleSheet(u"background: transparent;")
        self.layout_3 = QVBoxLayout(self.widget_4)
        self.layout_3.setSpacing(2)
        self.layout_3.setObjectName(u"layout_3")
        self.layout_3.setContentsMargins(0, 0, 0, 0)
        self.label_1 = QLabel(self.widget_4)
        self.label_1.setObjectName(u"label_1")
        self.label_1.setStyleSheet(u"font: 700 21pt \"Inter\"; color: #ffffff; background: transparent; border: none;")

        self.layout_3.addWidget(self.label_1)

        self.label_2 = QLabel(self.widget_4)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setStyleSheet(u"font: 400 10pt \"Inter\"; color: #9c98d5; background: transparent; border: none;")

        self.layout_3.addWidget(self.label_2)


        self.layout_6.addWidget(self.widget_4)

        self.spacer_5 = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layout_6.addItem(self.spacer_5)

        self.dateBtn = QPushButton(self.header)
        self.dateBtn.setObjectName(u"dateBtn")
        self.dateBtn.setMinimumSize(QSize(0, 38))
        self.dateBtn.setMaximumSize(QSize(16777215, 38))
        self.dateBtn.setStyleSheet(u"QPushButton { background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #241A72, stop:0.5 #2E1797, stop:1 #2A1C86);\n"
"  border: 1px solid #3D2BA8; border-radius: 13px; color: #dccef9; font: 500 9pt \"Inter\"; padding: 0 10px; }\n"
"QPushButton:hover { border-color: #5A45D6; }\n"
"QPushButton:checked { background-color: #4920ED; border-color: #663BFF; color: white; }\n"
"QPushButton:disabled { color: #6d69a3; }")
        self.dateBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        icon = QIcon()
        icon.addFile(u":/Images/Images/calendar_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.dateBtn.setIcon(icon)

        self.layout_6.addWidget(self.dateBtn)

        self.newReservationBtn = QPushButton(self.header)
        self.newReservationBtn.setObjectName(u"newReservationBtn")
        self.newReservationBtn.setMinimumSize(QSize(0, 38))
        self.newReservationBtn.setMaximumSize(QSize(16777215, 38))
        self.newReservationBtn.setStyleSheet(u"QPushButton { background-color: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #7628FF, stop:0.45 #4920ED, stop:1 #2110B9);\n"
"  border: 1px solid #663BFF; border-radius: 13px; color: white; font: 600 10pt \"Inter\"; padding: 0 14px; }\n"
"QPushButton:hover { border-color: #9775EA; }\n"
"QPushButton:pressed { background-color: #3010AF; }")
        self.newReservationBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.layout_6.addWidget(self.newReservationBtn)


        self.layout_103.addWidget(self.header)

        self.statsRow = QWidget(self.pageContent)
        self.statsRow.setObjectName(u"statsRow")
        self.statsRow.setStyleSheet(u"background: transparent;")
        self.layout_27 = QHBoxLayout(self.statsRow)
        self.layout_27.setSpacing(12)
        self.layout_27.setObjectName(u"layout_27")
        self.layout_27.setContentsMargins(0, 0, 0, 0)
        self.arrivalsCard = QFrame(self.statsRow)
        self.arrivalsCard.setObjectName(u"arrivalsCard")
        self.arrivalsCard.setStyleSheet(u"QFrame#arrivalsCard {\n"
"  background-color: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 rgba(24,20,106,153), stop:0.5 rgba(14,15,53,153), stop:1 rgba(29,23,89,153));\n"
"  border: 1px solid rgba(90,77,220,90);\n"
"  border-radius: 20px;\n"
"}")
        self.layout_11 = QHBoxLayout(self.arrivalsCard)
        self.layout_11.setSpacing(12)
        self.layout_11.setObjectName(u"layout_11")
        self.layout_11.setContentsMargins(14, 10, 14, 10)
        self.label_7 = QLabel(self.arrivalsCard)
        self.label_7.setObjectName(u"label_7")
        self.label_7.setMinimumSize(QSize(42, 42))
        self.label_7.setMaximumSize(QSize(42, 42))
        self.label_7.setStyleSheet(u"background-color: rgba(107,180,254,35); border-radius: 10px; padding: 9px;")
        self.label_7.setPixmap(QPixmap(u":/Images/Images/hotel_bell_icon.png"))
        self.label_7.setScaledContents(True)

        self.layout_11.addWidget(self.label_7)

        self.widget_10 = QWidget(self.arrivalsCard)
        self.widget_10.setObjectName(u"widget_10")
        self.widget_10.setStyleSheet(u"background: transparent;")
        self.layout_9 = QVBoxLayout(self.widget_10)
        self.layout_9.setSpacing(0)
        self.layout_9.setObjectName(u"layout_9")
        self.layout_9.setContentsMargins(0, 0, 0, 0)
        self.label_8 = QLabel(self.widget_10)
        self.label_8.setObjectName(u"label_8")
        self.label_8.setStyleSheet(u"font: 400 9pt \"Inter\"; color: #9c98d5; background: transparent; border: none;")

        self.layout_9.addWidget(self.label_8)

        self.arrivalsValue = QLabel(self.widget_10)
        self.arrivalsValue.setObjectName(u"arrivalsValue")
        self.arrivalsValue.setStyleSheet(u"font: 700 17pt \"Inter\"; color: #ffffff; background: transparent; border: none;")

        self.layout_9.addWidget(self.arrivalsValue)


        self.layout_11.addWidget(self.widget_10)


        self.layout_27.addWidget(self.arrivalsCard)

        self.departuresCard = QFrame(self.statsRow)
        self.departuresCard.setObjectName(u"departuresCard")
        self.departuresCard.setStyleSheet(u"QFrame#departuresCard {\n"
"  background-color: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 rgba(24,20,106,153), stop:0.5 rgba(14,15,53,153), stop:1 rgba(29,23,89,153));\n"
"  border: 1px solid rgba(90,77,220,90);\n"
"  border-radius: 20px;\n"
"}")
        self.layout_16 = QHBoxLayout(self.departuresCard)
        self.layout_16.setSpacing(12)
        self.layout_16.setObjectName(u"layout_16")
        self.layout_16.setContentsMargins(14, 10, 14, 10)
        self.label_12 = QLabel(self.departuresCard)
        self.label_12.setObjectName(u"label_12")
        self.label_12.setMinimumSize(QSize(42, 42))
        self.label_12.setMaximumSize(QSize(42, 42))
        self.label_12.setStyleSheet(u"background-color: rgba(254,193,58,35); border-radius: 10px; padding: 9px;")
        self.label_12.setPixmap(QPixmap(u":/Images/Images/booking2_icon.png"))
        self.label_12.setScaledContents(True)

        self.layout_16.addWidget(self.label_12)

        self.widget_15 = QWidget(self.departuresCard)
        self.widget_15.setObjectName(u"widget_15")
        self.widget_15.setStyleSheet(u"background: transparent;")
        self.layout_14 = QVBoxLayout(self.widget_15)
        self.layout_14.setSpacing(0)
        self.layout_14.setObjectName(u"layout_14")
        self.layout_14.setContentsMargins(0, 0, 0, 0)
        self.label_13 = QLabel(self.widget_15)
        self.label_13.setObjectName(u"label_13")
        self.label_13.setStyleSheet(u"font: 400 9pt \"Inter\"; color: #9c98d5; background: transparent; border: none;")

        self.layout_14.addWidget(self.label_13)

        self.departuresValue = QLabel(self.widget_15)
        self.departuresValue.setObjectName(u"departuresValue")
        self.departuresValue.setStyleSheet(u"font: 700 17pt \"Inter\"; color: #ffffff; background: transparent; border: none;")

        self.layout_14.addWidget(self.departuresValue)


        self.layout_16.addWidget(self.widget_15)


        self.layout_27.addWidget(self.departuresCard)

        self.inHouseCard = QFrame(self.statsRow)
        self.inHouseCard.setObjectName(u"inHouseCard")
        self.inHouseCard.setStyleSheet(u"QFrame#inHouseCard {\n"
"  background-color: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 rgba(24,20,106,153), stop:0.5 rgba(14,15,53,153), stop:1 rgba(29,23,89,153));\n"
"  border: 1px solid rgba(90,77,220,90);\n"
"  border-radius: 20px;\n"
"}")
        self.layout_21 = QHBoxLayout(self.inHouseCard)
        self.layout_21.setSpacing(12)
        self.layout_21.setObjectName(u"layout_21")
        self.layout_21.setContentsMargins(14, 10, 14, 10)
        self.label_17 = QLabel(self.inHouseCard)
        self.label_17.setObjectName(u"label_17")
        self.label_17.setMinimumSize(QSize(42, 42))
        self.label_17.setMaximumSize(QSize(42, 42))
        self.label_17.setStyleSheet(u"background-color: rgba(53,215,173,35); border-radius: 10px; padding: 9px;")
        self.label_17.setPixmap(QPixmap(u":/Images/Images/group_icon.png"))
        self.label_17.setScaledContents(True)

        self.layout_21.addWidget(self.label_17)

        self.widget_20 = QWidget(self.inHouseCard)
        self.widget_20.setObjectName(u"widget_20")
        self.widget_20.setStyleSheet(u"background: transparent;")
        self.layout_19 = QVBoxLayout(self.widget_20)
        self.layout_19.setSpacing(0)
        self.layout_19.setObjectName(u"layout_19")
        self.layout_19.setContentsMargins(0, 0, 0, 0)
        self.label_18 = QLabel(self.widget_20)
        self.label_18.setObjectName(u"label_18")
        self.label_18.setStyleSheet(u"font: 400 9pt \"Inter\"; color: #9c98d5; background: transparent; border: none;")

        self.layout_19.addWidget(self.label_18)

        self.inHouseValue = QLabel(self.widget_20)
        self.inHouseValue.setObjectName(u"inHouseValue")
        self.inHouseValue.setStyleSheet(u"font: 700 17pt \"Inter\"; color: #ffffff; background: transparent; border: none;")

        self.layout_19.addWidget(self.inHouseValue)


        self.layout_21.addWidget(self.widget_20)


        self.layout_27.addWidget(self.inHouseCard)

        self.pendingCard = QFrame(self.statsRow)
        self.pendingCard.setObjectName(u"pendingCard")
        self.pendingCard.setStyleSheet(u"QFrame#pendingCard {\n"
"  background-color: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 rgba(24,20,106,153), stop:0.5 rgba(14,15,53,153), stop:1 rgba(29,23,89,153));\n"
"  border: 1px solid rgba(90,77,220,90);\n"
"  border-radius: 20px;\n"
"}")
        self.layout_26 = QHBoxLayout(self.pendingCard)
        self.layout_26.setSpacing(12)
        self.layout_26.setObjectName(u"layout_26")
        self.layout_26.setContentsMargins(14, 10, 14, 10)
        self.label_22 = QLabel(self.pendingCard)
        self.label_22.setObjectName(u"label_22")
        self.label_22.setMinimumSize(QSize(42, 42))
        self.label_22.setMaximumSize(QSize(42, 42))
        self.label_22.setStyleSheet(u"background-color: rgba(134,71,253,35); border-radius: 10px; padding: 9px;")
        self.label_22.setPixmap(QPixmap(u":/Images/Images/calendar_icon.png"))
        self.label_22.setScaledContents(True)

        self.layout_26.addWidget(self.label_22)

        self.widget_25 = QWidget(self.pendingCard)
        self.widget_25.setObjectName(u"widget_25")
        self.widget_25.setStyleSheet(u"background: transparent;")
        self.layout_24 = QVBoxLayout(self.widget_25)
        self.layout_24.setSpacing(0)
        self.layout_24.setObjectName(u"layout_24")
        self.layout_24.setContentsMargins(0, 0, 0, 0)
        self.label_23 = QLabel(self.widget_25)
        self.label_23.setObjectName(u"label_23")
        self.label_23.setStyleSheet(u"font: 400 9pt \"Inter\"; color: #9c98d5; background: transparent; border: none;")

        self.layout_24.addWidget(self.label_23)

        self.pendingValue = QLabel(self.widget_25)
        self.pendingValue.setObjectName(u"pendingValue")
        self.pendingValue.setStyleSheet(u"font: 700 17pt \"Inter\"; color: #ffffff; background: transparent; border: none;")

        self.layout_24.addWidget(self.pendingValue)


        self.layout_26.addWidget(self.widget_25)


        self.layout_27.addWidget(self.pendingCard)


        self.layout_103.addWidget(self.statsRow)

        self.body = QWidget(self.pageContent)
        self.body.setObjectName(u"body")
        self.body.setStyleSheet(u"background: transparent;")
        self.layout_102 = QHBoxLayout(self.body)
        self.layout_102.setSpacing(14)
        self.layout_102.setObjectName(u"layout_102")
        self.layout_102.setContentsMargins(0, 0, 0, 0)
        self.leftColumn = QWidget(self.body)
        self.leftColumn.setObjectName(u"leftColumn")
        self.leftColumn.setMinimumSize(QSize(300, 0))
        self.leftColumn.setMaximumSize(QSize(320, 16777215))
        self.leftColumn.setStyleSheet(u"background: transparent;")
        self.layout_31 = QVBoxLayout(self.leftColumn)
        self.layout_31.setSpacing(14)
        self.layout_31.setObjectName(u"layout_31")
        self.layout_31.setContentsMargins(0, 0, 0, 0)
        self.calendarCard = QFrame(self.leftColumn)
        self.calendarCard.setObjectName(u"calendarCard")
        self.calendarCard.setStyleSheet(u"QFrame#calendarCard {\n"
"  background-color: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 rgba(24,20,106,153), stop:0.5 rgba(14,15,53,153), stop:1 rgba(29,23,89,153));\n"
"  border: 1px solid rgba(90,77,220,90);\n"
"  border-radius: 20px;\n"
"}")
        self.layout_29 = QVBoxLayout(self.calendarCard)
        self.layout_29.setSpacing(10)
        self.layout_29.setObjectName(u"layout_29")
        self.layout_29.setContentsMargins(16, 14, 16, 12)
        self.label_28 = QLabel(self.calendarCard)
        self.label_28.setObjectName(u"label_28")
        self.label_28.setStyleSheet(u"font: 600 12pt \"Inter\"; color: #ffffff; background: transparent; border: none;")

        self.layout_29.addWidget(self.label_28)

        self.calendar = ReservationCalendar(self.calendarCard)
        self.calendar.setObjectName(u"calendar")
        self.calendar.setMinimumSize(QSize(0, 215))
        self.calendar.setMaximumSize(QSize(16777215, 240))
        self.calendar.setStyleSheet(u"QCalendarWidget QWidget { background-color: #12113f; color: white; alternate-background-color: #12113f; }\n"
"QCalendarWidget QToolButton { background: transparent; border: none; border-radius: 8px; padding: 5px; font: 600 10pt \"Inter\"; }\n"
"QCalendarWidget QToolButton:hover { background-color: #2E1797; }\n"
"QCalendarWidget QToolButton::menu-indicator { image: none; }\n"
"QCalendarWidget QAbstractItemView { font: 9pt \"Inter\"; selection-background-color: transparent; selection-color: white; outline: 0; }\n"
"QCalendarWidget QAbstractItemView:disabled { color: #4f4c7c; }")
        self.calendar.setVerticalHeaderFormat(QCalendarWidget.VerticalHeaderFormat.NoVerticalHeader)

        self.layout_29.addWidget(self.calendar)

        self.calendarLegend = QLabel(self.calendarCard)
        self.calendarLegend.setObjectName(u"calendarLegend")
        self.calendarLegend.setStyleSheet(u"font: 400 8pt \"Inter\"; color: #9c98d5; background: transparent; border: none;")

        self.layout_29.addWidget(self.calendarLegend)


        self.layout_31.addWidget(self.calendarCard)

        self.spacer_30 = QSpacerItem(0, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.layout_31.addItem(self.spacer_30)


        self.layout_102.addWidget(self.leftColumn)

        self.listCard = QFrame(self.body)
        self.listCard.setObjectName(u"listCard")
        self.listCard.setStyleSheet(u"QFrame#listCard {\n"
"  background-color: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 rgba(24,20,106,153), stop:0.5 rgba(14,15,53,153), stop:1 rgba(29,23,89,153));\n"
"  border: 1px solid rgba(90,77,220,90);\n"
"  border-radius: 20px;\n"
"}")
        self.layout_58 = QVBoxLayout(self.listCard)
        self.layout_58.setSpacing(12)
        self.layout_58.setObjectName(u"layout_58")
        self.layout_58.setContentsMargins(16, 16, 16, 14)
        self.widget_57 = QWidget(self.listCard)
        self.widget_57.setObjectName(u"widget_57")
        self.widget_57.setStyleSheet(u"background: transparent;")
        self.layout_56 = QHBoxLayout(self.widget_57)
        self.layout_56.setSpacing(10)
        self.layout_56.setObjectName(u"layout_56")
        self.layout_56.setContentsMargins(0, 0, 0, 0)
        self.listTitle = QLabel(self.widget_57)
        self.listTitle.setObjectName(u"listTitle")
        self.listTitle.setStyleSheet(u"font: 600 12pt \"Inter\"; color: #ffffff; background: transparent; border: none;")

        self.layout_56.addWidget(self.listTitle)

        self.spacer_55 = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layout_56.addItem(self.spacer_55)

        self.searchInput = QLineEdit(self.widget_57)
        self.searchInput.setObjectName(u"searchInput")
        self.searchInput.setMinimumSize(QSize(240, 36))
        self.searchInput.setMaximumSize(QSize(300, 16777215))
        self.searchInput.setStyleSheet(u"QLineEdit { background-color: rgba(14,15,53,153); border: 1px solid rgba(90,77,220,90); border-radius: 12px; color: white; font: 9pt \"Inter\"; padding: 0 12px; }\n"
"QLineEdit:focus { border-color: #663BFF; }")
        self.searchInput.setClearButtonEnabled(True)

        self.layout_56.addWidget(self.searchInput)


        self.layout_58.addWidget(self.widget_57)

        self.filtersRow = QWidget(self.listCard)
        self.filtersRow.setObjectName(u"filtersRow")
        self.filtersRow.setStyleSheet(u"background: transparent;")
        self.layout_33 = QHBoxLayout(self.filtersRow)
        self.layout_33.setSpacing(6)
        self.layout_33.setObjectName(u"layout_33")
        self.layout_33.setContentsMargins(0, 0, 0, 0)
        self.filterAllBtn = QPushButton(self.filtersRow)
        self.filterAllBtn.setObjectName(u"filterAllBtn")
        self.filterAllBtn.setMinimumSize(QSize(0, 30))
        self.filterAllBtn.setMaximumSize(QSize(16777215, 30))
        self.filterAllBtn.setStyleSheet(u"QPushButton { background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #241A72, stop:0.5 #2E1797, stop:1 #2A1C86);\n"
"  border: 1px solid #3D2BA8; border-radius: 13px; color: #dccef9; font: 500 9pt \"Inter\"; padding: 0 10px; }\n"
"QPushButton:hover { border-color: #5A45D6; }\n"
"QPushButton:checked { background-color: #4920ED; border-color: #663BFF; color: white; }\n"
"QPushButton:disabled { color: #6d69a3; }")
        self.filterAllBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.filterAllBtn.setCheckable(True)
        self.filterAllBtn.setAutoExclusive(True)
        self.filterAllBtn.setChecked(True)

        self.layout_33.addWidget(self.filterAllBtn)

        self.filterConfirmedBtn = QPushButton(self.filtersRow)
        self.filterConfirmedBtn.setObjectName(u"filterConfirmedBtn")
        self.filterConfirmedBtn.setMinimumSize(QSize(0, 30))
        self.filterConfirmedBtn.setMaximumSize(QSize(16777215, 30))
        self.filterConfirmedBtn.setStyleSheet(u"QPushButton { background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #241A72, stop:0.5 #2E1797, stop:1 #2A1C86);\n"
"  border: 1px solid #3D2BA8; border-radius: 13px; color: #dccef9; font: 500 9pt \"Inter\"; padding: 0 10px; }\n"
"QPushButton:hover { border-color: #5A45D6; }\n"
"QPushButton:checked { background-color: #4920ED; border-color: #663BFF; color: white; }\n"
"QPushButton:disabled { color: #6d69a3; }")
        self.filterConfirmedBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.filterConfirmedBtn.setCheckable(True)
        self.filterConfirmedBtn.setAutoExclusive(True)

        self.layout_33.addWidget(self.filterConfirmedBtn)

        self.filterCheckedInBtn = QPushButton(self.filtersRow)
        self.filterCheckedInBtn.setObjectName(u"filterCheckedInBtn")
        self.filterCheckedInBtn.setMinimumSize(QSize(0, 30))
        self.filterCheckedInBtn.setMaximumSize(QSize(16777215, 30))
        self.filterCheckedInBtn.setStyleSheet(u"QPushButton { background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #241A72, stop:0.5 #2E1797, stop:1 #2A1C86);\n"
"  border: 1px solid #3D2BA8; border-radius: 13px; color: #dccef9; font: 500 9pt \"Inter\"; padding: 0 10px; }\n"
"QPushButton:hover { border-color: #5A45D6; }\n"
"QPushButton:checked { background-color: #4920ED; border-color: #663BFF; color: white; }\n"
"QPushButton:disabled { color: #6d69a3; }")
        self.filterCheckedInBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.filterCheckedInBtn.setCheckable(True)
        self.filterCheckedInBtn.setAutoExclusive(True)

        self.layout_33.addWidget(self.filterCheckedInBtn)

        self.filterPendingBtn = QPushButton(self.filtersRow)
        self.filterPendingBtn.setObjectName(u"filterPendingBtn")
        self.filterPendingBtn.setMinimumSize(QSize(0, 30))
        self.filterPendingBtn.setMaximumSize(QSize(16777215, 30))
        self.filterPendingBtn.setStyleSheet(u"QPushButton { background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #241A72, stop:0.5 #2E1797, stop:1 #2A1C86);\n"
"  border: 1px solid #3D2BA8; border-radius: 13px; color: #dccef9; font: 500 9pt \"Inter\"; padding: 0 10px; }\n"
"QPushButton:hover { border-color: #5A45D6; }\n"
"QPushButton:checked { background-color: #4920ED; border-color: #663BFF; color: white; }\n"
"QPushButton:disabled { color: #6d69a3; }")
        self.filterPendingBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.filterPendingBtn.setCheckable(True)
        self.filterPendingBtn.setAutoExclusive(True)

        self.layout_33.addWidget(self.filterPendingBtn)

        self.filterCompletedBtn = QPushButton(self.filtersRow)
        self.filterCompletedBtn.setObjectName(u"filterCompletedBtn")
        self.filterCompletedBtn.setMinimumSize(QSize(0, 30))
        self.filterCompletedBtn.setMaximumSize(QSize(16777215, 30))
        self.filterCompletedBtn.setStyleSheet(u"QPushButton { background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #241A72, stop:0.5 #2E1797, stop:1 #2A1C86);\n"
"  border: 1px solid #3D2BA8; border-radius: 13px; color: #dccef9; font: 500 9pt \"Inter\"; padding: 0 10px; }\n"
"QPushButton:hover { border-color: #5A45D6; }\n"
"QPushButton:checked { background-color: #4920ED; border-color: #663BFF; color: white; }\n"
"QPushButton:disabled { color: #6d69a3; }")
        self.filterCompletedBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.filterCompletedBtn.setCheckable(True)
        self.filterCompletedBtn.setAutoExclusive(True)

        self.layout_33.addWidget(self.filterCompletedBtn)

        self.filterCancelledBtn = QPushButton(self.filtersRow)
        self.filterCancelledBtn.setObjectName(u"filterCancelledBtn")
        self.filterCancelledBtn.setMinimumSize(QSize(0, 30))
        self.filterCancelledBtn.setMaximumSize(QSize(16777215, 30))
        self.filterCancelledBtn.setStyleSheet(u"QPushButton { background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #241A72, stop:0.5 #2E1797, stop:1 #2A1C86);\n"
"  border: 1px solid #3D2BA8; border-radius: 13px; color: #dccef9; font: 500 9pt \"Inter\"; padding: 0 10px; }\n"
"QPushButton:hover { border-color: #5A45D6; }\n"
"QPushButton:checked { background-color: #4920ED; border-color: #663BFF; color: white; }\n"
"QPushButton:disabled { color: #6d69a3; }")
        self.filterCancelledBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.filterCancelledBtn.setCheckable(True)
        self.filterCancelledBtn.setAutoExclusive(True)

        self.layout_33.addWidget(self.filterCancelledBtn)

        self.filterNoShowBtn = QPushButton(self.filtersRow)
        self.filterNoShowBtn.setObjectName(u"filterNoShowBtn")
        self.filterNoShowBtn.setMinimumSize(QSize(0, 30))
        self.filterNoShowBtn.setMaximumSize(QSize(16777215, 30))
        self.filterNoShowBtn.setStyleSheet(u"QPushButton { background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #241A72, stop:0.5 #2E1797, stop:1 #2A1C86);\n"
"  border: 1px solid #3D2BA8; border-radius: 13px; color: #dccef9; font: 500 9pt \"Inter\"; padding: 0 10px; }\n"
"QPushButton:hover { border-color: #5A45D6; }\n"
"QPushButton:checked { background-color: #4920ED; border-color: #663BFF; color: white; }\n"
"QPushButton:disabled { color: #6d69a3; }")
        self.filterNoShowBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.filterNoShowBtn.setCheckable(True)
        self.filterNoShowBtn.setAutoExclusive(True)

        self.layout_33.addWidget(self.filterNoShowBtn)

        self.filterFaceMissingBtn = QPushButton(self.filtersRow)
        self.filterFaceMissingBtn.setObjectName(u"filterFaceMissingBtn")
        self.filterFaceMissingBtn.setMinimumSize(QSize(0, 30))
        self.filterFaceMissingBtn.setMaximumSize(QSize(16777215, 30))
        self.filterFaceMissingBtn.setStyleSheet(u"QPushButton { background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #241A72, stop:0.5 #2E1797, stop:1 #2A1C86);\n"
"  border: 1px dashed rgba(254,193,58,180); border-radius: 13px; color: #FEC13A; font: 500 9pt \"Inter\"; padding: 0 10px; }\n"
"QPushButton:hover { border-color: #5A45D6; }\n"
"QPushButton:checked { background-color: #4920ED; border-color: #663BFF; color: white; }\n"
"QPushButton:disabled { color: #6d69a3; }")
        self.filterFaceMissingBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.filterFaceMissingBtn.setCheckable(True)
        self.filterFaceMissingBtn.setAutoExclusive(True)

        self.layout_33.addWidget(self.filterFaceMissingBtn)

        self.spacer_32 = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layout_33.addItem(self.spacer_32)


        self.layout_58.addWidget(self.filtersRow)

        self.listStack = QStackedWidget(self.listCard)
        self.listStack.setObjectName(u"listStack")
        self.listStack.setStyleSheet(u"background: transparent;")
        self.tablePage = QWidget()
        self.tablePage.setObjectName(u"tablePage")
        self.tablePage.setStyleSheet(u"background: transparent;")
        self.layout_34 = QVBoxLayout(self.tablePage)
        self.layout_34.setSpacing(0)
        self.layout_34.setObjectName(u"layout_34")
        self.layout_34.setContentsMargins(0, 0, 0, 0)
        self.reservationsTable = QTableWidget(self.tablePage)
        if (self.reservationsTable.columnCount() < 5):
            self.reservationsTable.setColumnCount(5)
        __qtablewidgetitem = QTableWidgetItem()
        self.reservationsTable.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.reservationsTable.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.reservationsTable.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.reservationsTable.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.reservationsTable.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        self.reservationsTable.setObjectName(u"reservationsTable")
        self.reservationsTable.setMinimumSize(QSize(0, 200))
        self.reservationsTable.setStyleSheet(u"QTableWidget { background: transparent; border: none; color: white; font: 9pt \"Inter\"; outline: 0; }\n"
"QTableWidget::item { border-bottom: 1px solid rgba(58,52,103,140); padding-left: 8px; }\n"
"QTableWidget::item:hover { background-color: rgba(38,30,140,120); }\n"
"QTableWidget::item:selected { background-color: rgba(58,40,190,110); color: white; }\n"
"QHeaderView::section { background-color: rgba(33,20,111,178); color: #9c98d5; border: none; padding: 9px 8px 9px 20px; font: 600 8pt \"Inter\"; }")
        self.reservationsTable.setFrameShape(QFrame.Shape.NoFrame)
        self.reservationsTable.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.reservationsTable.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        self.reservationsTable.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.reservationsTable.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.reservationsTable.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.reservationsTable.setShowGrid(False)
        self.reservationsTable.horizontalHeader().setStretchLastSection(True)
        self.reservationsTable.verticalHeader().setVisible(False)

        self.layout_34.addWidget(self.reservationsTable)

        self.listStack.addWidget(self.tablePage)
        self.emptyPage = QWidget()
        self.emptyPage.setObjectName(u"emptyPage")
        self.emptyPage.setStyleSheet(u"background: transparent;")
        self.layout_45 = QVBoxLayout(self.emptyPage)
        self.layout_45.setSpacing(10)
        self.layout_45.setObjectName(u"layout_45")
        self.layout_45.setContentsMargins(0, 0, 0, 0)
        self.spacer_35 = QSpacerItem(0, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.layout_45.addItem(self.spacer_35)

        self.widget_39 = QWidget(self.emptyPage)
        self.widget_39.setObjectName(u"widget_39")
        self.widget_39.setStyleSheet(u"background: transparent;")
        self.layout_38 = QHBoxLayout(self.widget_39)
        self.layout_38.setSpacing(10)
        self.layout_38.setObjectName(u"layout_38")
        self.layout_38.setContentsMargins(0, 0, 0, 0)
        self.spacer_36 = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layout_38.addItem(self.spacer_36)

        self.emptyIcon = QLabel(self.widget_39)
        self.emptyIcon.setObjectName(u"emptyIcon")
        self.emptyIcon.setMinimumSize(QSize(56, 56))
        self.emptyIcon.setMaximumSize(QSize(56, 56))
        self.emptyIcon.setStyleSheet(u"background: transparent;")
        self.emptyIcon.setPixmap(QPixmap(u":/Images/Images/calendar_icon.png"))
        self.emptyIcon.setScaledContents(True)

        self.layout_38.addWidget(self.emptyIcon)

        self.spacer_37 = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layout_38.addItem(self.spacer_37)


        self.layout_45.addWidget(self.widget_39)

        self.emptyTitle = QLabel(self.emptyPage)
        self.emptyTitle.setObjectName(u"emptyTitle")
        self.emptyTitle.setStyleSheet(u"font: 600 15pt \"Inter\"; color: white; background: transparent;")
        self.emptyTitle.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.layout_45.addWidget(self.emptyTitle)

        self.emptyText = QLabel(self.emptyPage)
        self.emptyText.setObjectName(u"emptyText")
        self.emptyText.setStyleSheet(u"font: 10pt \"Inter\"; color: #9c98d5; background: transparent;")
        self.emptyText.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.layout_45.addWidget(self.emptyText)

        self.widget_43 = QWidget(self.emptyPage)
        self.widget_43.setObjectName(u"widget_43")
        self.widget_43.setStyleSheet(u"background: transparent;")
        self.layout_42 = QHBoxLayout(self.widget_43)
        self.layout_42.setSpacing(10)
        self.layout_42.setObjectName(u"layout_42")
        self.layout_42.setContentsMargins(0, 0, 0, 0)
        self.spacer_40 = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layout_42.addItem(self.spacer_40)

        self.emptyCreateBtn = QPushButton(self.widget_43)
        self.emptyCreateBtn.setObjectName(u"emptyCreateBtn")
        self.emptyCreateBtn.setMinimumSize(QSize(240, 38))
        self.emptyCreateBtn.setMaximumSize(QSize(16777215, 38))
        self.emptyCreateBtn.setStyleSheet(u"QPushButton { background-color: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #7628FF, stop:0.45 #4920ED, stop:1 #2110B9);\n"
"  border: 1px solid #663BFF; border-radius: 13px; color: white; font: 600 10pt \"Inter\"; padding: 0 14px; }\n"
"QPushButton:hover { border-color: #9775EA; }\n"
"QPushButton:pressed { background-color: #3010AF; }")
        self.emptyCreateBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.layout_42.addWidget(self.emptyCreateBtn)

        self.spacer_41 = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layout_42.addItem(self.spacer_41)


        self.layout_45.addWidget(self.widget_43)

        self.spacer_44 = QSpacerItem(0, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.layout_45.addItem(self.spacer_44)

        self.listStack.addWidget(self.emptyPage)
        self.errorPage = QWidget()
        self.errorPage.setObjectName(u"errorPage")
        self.errorPage.setStyleSheet(u"background: transparent;")
        self.layout_52 = QVBoxLayout(self.errorPage)
        self.layout_52.setSpacing(10)
        self.layout_52.setObjectName(u"layout_52")
        self.layout_52.setContentsMargins(0, 0, 0, 0)
        self.spacer_46 = QSpacerItem(0, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.layout_52.addItem(self.spacer_46)

        self.errorTitle = QLabel(self.errorPage)
        self.errorTitle.setObjectName(u"errorTitle")
        self.errorTitle.setStyleSheet(u"font: 600 15pt \"Inter\"; color: #f7565e; background: transparent;")
        self.errorTitle.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.layout_52.addWidget(self.errorTitle)

        self.errorText = QLabel(self.errorPage)
        self.errorText.setObjectName(u"errorText")
        self.errorText.setStyleSheet(u"font: 10pt \"Inter\"; color: #9c98d5; background: transparent;")
        self.errorText.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.layout_52.addWidget(self.errorText)

        self.widget_50 = QWidget(self.errorPage)
        self.widget_50.setObjectName(u"widget_50")
        self.widget_50.setStyleSheet(u"background: transparent;")
        self.layout_49 = QHBoxLayout(self.widget_50)
        self.layout_49.setSpacing(10)
        self.layout_49.setObjectName(u"layout_49")
        self.layout_49.setContentsMargins(0, 0, 0, 0)
        self.spacer_47 = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layout_49.addItem(self.spacer_47)

        self.retryBtn = QPushButton(self.widget_50)
        self.retryBtn.setObjectName(u"retryBtn")
        self.retryBtn.setMinimumSize(QSize(120, 36))
        self.retryBtn.setMaximumSize(QSize(16777215, 36))
        self.retryBtn.setStyleSheet(u"QPushButton { background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #241A72, stop:0.5 #2E1797, stop:1 #2A1C86);\n"
"  border: 1px solid #3D2BA8; border-radius: 13px; color: #dccef9; font: 500 9pt \"Inter\"; padding: 0 10px; }\n"
"QPushButton:hover { border-color: #5A45D6; }\n"
"QPushButton:checked { background-color: #4920ED; border-color: #663BFF; color: white; }\n"
"QPushButton:disabled { color: #6d69a3; }")
        self.retryBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.layout_49.addWidget(self.retryBtn)

        self.spacer_48 = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layout_49.addItem(self.spacer_48)


        self.layout_52.addWidget(self.widget_50)

        self.spacer_51 = QSpacerItem(0, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.layout_52.addItem(self.spacer_51)

        self.listStack.addWidget(self.errorPage)

        self.layout_58.addWidget(self.listStack)

        self.paginationRow = QWidget(self.listCard)
        self.paginationRow.setObjectName(u"paginationRow")
        self.paginationRow.setStyleSheet(u"background: transparent;")
        self.layout_54 = QHBoxLayout(self.paginationRow)
        self.layout_54.setSpacing(8)
        self.layout_54.setObjectName(u"layout_54")
        self.layout_54.setContentsMargins(0, 0, 0, 0)
        self.paginationInfo = QLabel(self.paginationRow)
        self.paginationInfo.setObjectName(u"paginationInfo")
        self.paginationInfo.setStyleSheet(u"font: 400 8pt \"Inter\"; color: #9c98d5; background: transparent; border: none;")

        self.layout_54.addWidget(self.paginationInfo)

        self.spacer_53 = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layout_54.addItem(self.spacer_53)

        self.prevPageBtn = QPushButton(self.paginationRow)
        self.prevPageBtn.setObjectName(u"prevPageBtn")
        self.prevPageBtn.setMinimumSize(QSize(0, 30))
        self.prevPageBtn.setMaximumSize(QSize(16777215, 30))
        self.prevPageBtn.setStyleSheet(u"QPushButton { background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #241A72, stop:0.5 #2E1797, stop:1 #2A1C86);\n"
"  border: 1px solid #3D2BA8; border-radius: 13px; color: #dccef9; font: 500 9pt \"Inter\"; padding: 0 10px; }\n"
"QPushButton:hover { border-color: #5A45D6; }\n"
"QPushButton:checked { background-color: #4920ED; border-color: #663BFF; color: white; }\n"
"QPushButton:disabled { color: #6d69a3; }")
        self.prevPageBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.layout_54.addWidget(self.prevPageBtn)

        self.pageLabel = QLabel(self.paginationRow)
        self.pageLabel.setObjectName(u"pageLabel")
        self.pageLabel.setStyleSheet(u"font: 500 9pt \"Inter\"; color: #dccef9; background: transparent; border: none;")

        self.layout_54.addWidget(self.pageLabel)

        self.nextPageBtn = QPushButton(self.paginationRow)
        self.nextPageBtn.setObjectName(u"nextPageBtn")
        self.nextPageBtn.setMinimumSize(QSize(0, 30))
        self.nextPageBtn.setMaximumSize(QSize(16777215, 30))
        self.nextPageBtn.setStyleSheet(u"QPushButton { background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #241A72, stop:0.5 #2E1797, stop:1 #2A1C86);\n"
"  border: 1px solid #3D2BA8; border-radius: 13px; color: #dccef9; font: 500 9pt \"Inter\"; padding: 0 10px; }\n"
"QPushButton:hover { border-color: #5A45D6; }\n"
"QPushButton:checked { background-color: #4920ED; border-color: #663BFF; color: white; }\n"
"QPushButton:disabled { color: #6d69a3; }")
        self.nextPageBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.layout_54.addWidget(self.nextPageBtn)


        self.layout_58.addWidget(self.paginationRow)


        self.layout_102.addWidget(self.listCard)

        self.detailsCard = QFrame(self.body)
        self.detailsCard.setObjectName(u"detailsCard")
        self.detailsCard.setMinimumSize(QSize(330, 0))
        self.detailsCard.setMaximumSize(QSize(340, 16777215))
        self.detailsCard.setStyleSheet(u"QFrame#detailsCard { background-color: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 rgba(24,20,106,153), stop:0.5 rgba(14,15,53,153), stop:1 rgba(29,23,89,153)); border: 1px solid rgba(90,77,220,90); border-radius: 20px; }")
        self.detailsCard.setVisible(False)
        self.layout_101 = QVBoxLayout(self.detailsCard)
        self.layout_101.setSpacing(6)
        self.layout_101.setObjectName(u"layout_101")
        self.layout_101.setContentsMargins(16, 12, 16, 12)
        self.widget_63 = QWidget(self.detailsCard)
        self.widget_63.setObjectName(u"widget_63")
        self.widget_63.setStyleSheet(u"background: transparent;")
        self.layout_62 = QHBoxLayout(self.widget_63)
        self.layout_62.setSpacing(10)
        self.layout_62.setObjectName(u"layout_62")
        self.layout_62.setContentsMargins(0, 0, 0, 0)
        self.label_60 = QLabel(self.widget_63)
        self.label_60.setObjectName(u"label_60")
        self.label_60.setStyleSheet(u"font: 600 12pt \"Inter\"; color: #ffffff; background: transparent; border: none;")

        self.layout_62.addWidget(self.label_60)

        self.spacer_61 = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layout_62.addItem(self.spacer_61)

        self.closeDetailsBtn = QPushButton(self.widget_63)
        self.closeDetailsBtn.setObjectName(u"closeDetailsBtn")
        self.closeDetailsBtn.setMinimumSize(QSize(30, 28))
        self.closeDetailsBtn.setMaximumSize(QSize(30, 28))
        self.closeDetailsBtn.setStyleSheet(u"QPushButton { background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #241A72, stop:0.5 #2E1797, stop:1 #2A1C86);\n"
"  border: 1px solid #3D2BA8; border-radius: 13px; color: #dccef9; font: 500 9pt \"Inter\"; padding: 0; }\n"
"QPushButton:hover { border-color: #5A45D6; }\n"
"QPushButton:checked { background-color: #4920ED; border-color: #663BFF; color: white; }\n"
"QPushButton:disabled { color: #6d69a3; }")
        self.closeDetailsBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.layout_62.addWidget(self.closeDetailsBtn)


        self.layout_101.addWidget(self.widget_63)

        self.widget_68 = QWidget(self.detailsCard)
        self.widget_68.setObjectName(u"widget_68")
        self.widget_68.setStyleSheet(u"background: transparent;")
        self.layout_67 = QHBoxLayout(self.widget_68)
        self.layout_67.setSpacing(12)
        self.layout_67.setObjectName(u"layout_67")
        self.layout_67.setContentsMargins(0, 0, 0, 0)
        self.detailAvatar = QLabel(self.widget_68)
        self.detailAvatar.setObjectName(u"detailAvatar")
        self.detailAvatar.setMinimumSize(QSize(40, 40))
        self.detailAvatar.setMaximumSize(QSize(40, 40))
        self.detailAvatar.setStyleSheet(u"font: 600 11pt \"Inter\"; color: #dccef9; background-color: #34188a; border-radius: 20px;")
        self.detailAvatar.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.layout_67.addWidget(self.detailAvatar)

        self.widget_65 = QWidget(self.widget_68)
        self.widget_65.setObjectName(u"widget_65")
        self.widget_65.setStyleSheet(u"background: transparent;")
        self.layout_64 = QVBoxLayout(self.widget_65)
        self.layout_64.setSpacing(2)
        self.layout_64.setObjectName(u"layout_64")
        self.layout_64.setContentsMargins(0, 0, 0, 0)
        self.detailName = QLabel(self.widget_65)
        self.detailName.setObjectName(u"detailName")
        self.detailName.setStyleSheet(u"font: 600 11pt \"Inter\"; color: #ffffff; background: transparent; border: none;")

        self.layout_64.addWidget(self.detailName)

        self.detailGuestInfo = QLabel(self.widget_65)
        self.detailGuestInfo.setObjectName(u"detailGuestInfo")
        self.detailGuestInfo.setStyleSheet(u"font: 600 8pt \"Inter\"; color: #FEC13A; background: transparent; border: none;")

        self.layout_64.addWidget(self.detailGuestInfo)


        self.layout_67.addWidget(self.widget_65)

        self.spacer_66 = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layout_67.addItem(self.spacer_66)


        self.layout_101.addWidget(self.widget_68)

        self.widget_71 = QWidget(self.detailsCard)
        self.widget_71.setObjectName(u"widget_71")
        self.widget_71.setStyleSheet(u"background: transparent;")
        self.layout_70 = QHBoxLayout(self.widget_71)
        self.layout_70.setSpacing(6)
        self.layout_70.setObjectName(u"layout_70")
        self.layout_70.setContentsMargins(0, 0, 0, 0)
        self.detailStatus = QLabel(self.widget_71)
        self.detailStatus.setObjectName(u"detailStatus")
        self.detailStatus.setMinimumSize(QSize(0, 23))
        self.detailStatus.setMaximumSize(QSize(130, 23))
        self.detailStatus.setStyleSheet(u"font: 600 8pt \"Inter\"; color: #9c98d5; background-color: rgba(156,152,213,25); border: 1px solid rgba(156,152,213,90); border-radius: 11px; padding: 0 8px;")

        self.layout_70.addWidget(self.detailStatus)

        self.detailFace = QLabel(self.widget_71)
        self.detailFace.setObjectName(u"detailFace")
        self.detailFace.setMinimumSize(QSize(0, 23))
        self.detailFace.setMaximumSize(QSize(130, 23))
        self.detailFace.setStyleSheet(u"font: 600 8pt \"Inter\"; color: #9c98d5; background-color: rgba(156,152,213,25); border: 1px solid rgba(156,152,213,90); border-radius: 11px; padding: 0 8px;")

        self.layout_70.addWidget(self.detailFace)

        self.spacer_69 = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layout_70.addItem(self.spacer_69)


        self.layout_101.addWidget(self.widget_71)

        self.widget_75 = QWidget(self.detailsCard)
        self.widget_75.setObjectName(u"widget_75")
        self.widget_75.setMinimumSize(QSize(0, 22))
        self.widget_75.setStyleSheet(u"background: transparent;")
        self.layout_74 = QHBoxLayout(self.widget_75)
        self.layout_74.setSpacing(6)
        self.layout_74.setObjectName(u"layout_74")
        self.layout_74.setContentsMargins(0, 0, 0, 0)
        self.label_72 = QLabel(self.widget_75)
        self.label_72.setObjectName(u"label_72")
        self.label_72.setStyleSheet(u"font: 400 9pt \"Inter\"; color: #9c98d5; background: transparent; border: none;")

        self.layout_74.addWidget(self.label_72)

        self.spacer_73 = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layout_74.addItem(self.spacer_73)

        self.detailId = QLabel(self.widget_75)
        self.detailId.setObjectName(u"detailId")
        self.detailId.setStyleSheet(u"font: 600 9pt \"Inter\"; color: #ffffff; background: transparent; border: none;")

        self.layout_74.addWidget(self.detailId)


        self.layout_101.addWidget(self.widget_75)

        self.widget_79 = QWidget(self.detailsCard)
        self.widget_79.setObjectName(u"widget_79")
        self.widget_79.setMinimumSize(QSize(0, 22))
        self.widget_79.setStyleSheet(u"background: transparent;")
        self.layout_78 = QHBoxLayout(self.widget_79)
        self.layout_78.setSpacing(6)
        self.layout_78.setObjectName(u"layout_78")
        self.layout_78.setContentsMargins(0, 0, 0, 0)
        self.label_76 = QLabel(self.widget_79)
        self.label_76.setObjectName(u"label_76")
        self.label_76.setStyleSheet(u"font: 400 9pt \"Inter\"; color: #9c98d5; background: transparent; border: none;")

        self.layout_78.addWidget(self.label_76)

        self.spacer_77 = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layout_78.addItem(self.spacer_77)

        self.detailPhone = QLabel(self.widget_79)
        self.detailPhone.setObjectName(u"detailPhone")
        self.detailPhone.setStyleSheet(u"font: 600 9pt \"Inter\"; color: #ffffff; background: transparent; border: none;")

        self.layout_78.addWidget(self.detailPhone)


        self.layout_101.addWidget(self.widget_79)

        self.widget_83 = QWidget(self.detailsCard)
        self.widget_83.setObjectName(u"widget_83")
        self.widget_83.setMinimumSize(QSize(0, 22))
        self.widget_83.setStyleSheet(u"background: transparent;")
        self.layout_82 = QHBoxLayout(self.widget_83)
        self.layout_82.setSpacing(6)
        self.layout_82.setObjectName(u"layout_82")
        self.layout_82.setContentsMargins(0, 0, 0, 0)
        self.label_80 = QLabel(self.widget_83)
        self.label_80.setObjectName(u"label_80")
        self.label_80.setStyleSheet(u"font: 400 9pt \"Inter\"; color: #9c98d5; background: transparent; border: none;")

        self.layout_82.addWidget(self.label_80)

        self.spacer_81 = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layout_82.addItem(self.spacer_81)

        self.detailSource = QLabel(self.widget_83)
        self.detailSource.setObjectName(u"detailSource")
        self.detailSource.setStyleSheet(u"font: 600 9pt \"Inter\"; color: #ffffff; background: transparent; border: none;")

        self.layout_82.addWidget(self.detailSource)


        self.layout_101.addWidget(self.widget_83)

        self.widget_87 = QWidget(self.detailsCard)
        self.widget_87.setObjectName(u"widget_87")
        self.widget_87.setMinimumSize(QSize(0, 22))
        self.widget_87.setStyleSheet(u"background: transparent;")
        self.layout_86 = QHBoxLayout(self.widget_87)
        self.layout_86.setSpacing(6)
        self.layout_86.setObjectName(u"layout_86")
        self.layout_86.setContentsMargins(0, 0, 0, 0)
        self.label_84 = QLabel(self.widget_87)
        self.label_84.setObjectName(u"label_84")
        self.label_84.setStyleSheet(u"font: 400 9pt \"Inter\"; color: #9c98d5; background: transparent; border: none;")

        self.layout_86.addWidget(self.label_84)

        self.spacer_85 = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layout_86.addItem(self.spacer_85)

        self.detailRoom = QLabel(self.widget_87)
        self.detailRoom.setObjectName(u"detailRoom")
        self.detailRoom.setStyleSheet(u"font: 600 9pt \"Inter\"; color: #ffffff; background: transparent; border: none;")

        self.layout_86.addWidget(self.detailRoom)


        self.layout_101.addWidget(self.widget_87)

        self.widget_91 = QWidget(self.detailsCard)
        self.widget_91.setObjectName(u"widget_91")
        self.widget_91.setMinimumSize(QSize(0, 22))
        self.widget_91.setStyleSheet(u"background: transparent;")
        self.layout_90 = QHBoxLayout(self.widget_91)
        self.layout_90.setSpacing(6)
        self.layout_90.setObjectName(u"layout_90")
        self.layout_90.setContentsMargins(0, 0, 0, 0)
        self.label_88 = QLabel(self.widget_91)
        self.label_88.setObjectName(u"label_88")
        self.label_88.setStyleSheet(u"font: 400 9pt \"Inter\"; color: #9c98d5; background: transparent; border: none;")

        self.layout_90.addWidget(self.label_88)

        self.spacer_89 = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layout_90.addItem(self.spacer_89)

        self.detailStay = QLabel(self.widget_91)
        self.detailStay.setObjectName(u"detailStay")
        self.detailStay.setStyleSheet(u"font: 600 9pt \"Inter\"; color: #ffffff; background: transparent; border: none;")

        self.layout_90.addWidget(self.detailStay)


        self.layout_101.addWidget(self.widget_91)

        self.widget_95 = QWidget(self.detailsCard)
        self.widget_95.setObjectName(u"widget_95")
        self.widget_95.setMinimumSize(QSize(0, 22))
        self.widget_95.setStyleSheet(u"background: transparent;")
        self.layout_94 = QHBoxLayout(self.widget_95)
        self.layout_94.setSpacing(6)
        self.layout_94.setObjectName(u"layout_94")
        self.layout_94.setContentsMargins(0, 0, 0, 0)
        self.label_92 = QLabel(self.widget_95)
        self.label_92.setObjectName(u"label_92")
        self.label_92.setStyleSheet(u"font: 400 9pt \"Inter\"; color: #9c98d5; background: transparent; border: none;")

        self.layout_94.addWidget(self.label_92)

        self.spacer_93 = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layout_94.addItem(self.spacer_93)

        self.detailGuests = QLabel(self.widget_95)
        self.detailGuests.setObjectName(u"detailGuests")
        self.detailGuests.setStyleSheet(u"font: 600 9pt \"Inter\"; color: #ffffff; background: transparent; border: none;")

        self.layout_94.addWidget(self.detailGuests)


        self.layout_101.addWidget(self.widget_95)

        self.widget_99 = QWidget(self.detailsCard)
        self.widget_99.setObjectName(u"widget_99")
        self.widget_99.setMinimumSize(QSize(0, 22))
        self.widget_99.setStyleSheet(u"background: transparent;")
        self.layout_98 = QHBoxLayout(self.widget_99)
        self.layout_98.setSpacing(6)
        self.layout_98.setObjectName(u"layout_98")
        self.layout_98.setContentsMargins(0, 0, 0, 0)
        self.label_96 = QLabel(self.widget_99)
        self.label_96.setObjectName(u"label_96")
        self.label_96.setStyleSheet(u"font: 400 9pt \"Inter\"; color: #9c98d5; background: transparent; border: none;")

        self.layout_98.addWidget(self.label_96)

        self.spacer_97 = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layout_98.addItem(self.spacer_97)

        self.detailTotal = QLabel(self.widget_99)
        self.detailTotal.setObjectName(u"detailTotal")
        self.detailTotal.setStyleSheet(u"font: 600 9pt \"Inter\"; color: #ffffff; background: transparent; border: none;")

        self.layout_98.addWidget(self.detailTotal)

        self.detailPayment = QLabel(self.widget_99)
        self.detailPayment.setObjectName(u"detailPayment")
        self.detailPayment.setStyleSheet(u"font: 600 9pt \"Inter\"; color: #FEC13A; background: transparent; border: none;")

        self.layout_98.addWidget(self.detailPayment)


        self.layout_101.addWidget(self.widget_99)

        self.detailNote = QLabel(self.detailsCard)
        self.detailNote.setObjectName(u"detailNote")
        self.detailNote.setMinimumSize(QSize(0, 58))
        self.detailNote.setStyleSheet(u"font: 8pt \"Inter\"; color: #B0B0BE; background-color: rgba(14,15,53,153); border: 1px solid rgba(90,77,220,70); border-radius: 10px; padding: 6px;")
        self.detailNote.setWordWrap(True)
        self.detailNote.setVisible(False)

        self.layout_101.addWidget(self.detailNote)

        self.spacer_100 = QSpacerItem(0, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.layout_101.addItem(self.spacer_100)

        self.cameraCheckInBtn = QPushButton(self.detailsCard)
        self.cameraCheckInBtn.setObjectName(u"cameraCheckInBtn")
        self.cameraCheckInBtn.setVisible(False)
        self.cameraCheckInBtn.setMinimumSize(QSize(0, 36))
        self.cameraCheckInBtn.setMaximumSize(QSize(16777215, 36))
        self.cameraCheckInBtn.setStyleSheet(u"QPushButton { background-color: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #7628FF, stop:0.45 #4920ED, stop:1 #2110B9);\n"
"  border: 1px solid #663BFF; border-radius: 13px; color: white; font: 600 10pt \"Inter\"; padding: 0 14px; }\n"
"QPushButton:hover { border-color: #9775EA; }\n"
"QPushButton:pressed { background-color: #3010AF; }")
        self.cameraCheckInBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        icon1 = QIcon()
        icon1.addFile(u":/Images/Images/face_scanner_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.cameraCheckInBtn.setIcon(icon1)

        self.layout_101.addWidget(self.cameraCheckInBtn)

        self.manualCheckInBtn = QPushButton(self.detailsCard)
        self.manualCheckInBtn.setObjectName(u"manualCheckInBtn")
        self.manualCheckInBtn.setVisible(False)
        self.manualCheckInBtn.setMinimumSize(QSize(0, 32))
        self.manualCheckInBtn.setMaximumSize(QSize(16777215, 32))
        self.manualCheckInBtn.setStyleSheet(u"QPushButton { background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #241A72, stop:0.5 #2E1797, stop:1 #2A1C86);\n"
"  border: 1px solid #3D2BA8; border-radius: 13px; color: #dccef9; font: 500 9pt \"Inter\"; padding: 0 10px; }\n"
"QPushButton:hover { border-color: #5A45D6; }\n"
"QPushButton:checked { background-color: #4920ED; border-color: #663BFF; color: white; }\n"
"QPushButton:disabled { color: #6d69a3; }")
        self.manualCheckInBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.layout_101.addWidget(self.manualCheckInBtn)

        self.confirmBtn = QPushButton(self.detailsCard)
        self.confirmBtn.setObjectName(u"confirmBtn")
        self.confirmBtn.setVisible(False)
        self.confirmBtn.setMinimumSize(QSize(0, 36))
        self.confirmBtn.setMaximumSize(QSize(16777215, 36))
        self.confirmBtn.setStyleSheet(u"QPushButton { background-color: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #7628FF, stop:0.45 #4920ED, stop:1 #2110B9);\n"
"  border: 1px solid #663BFF; border-radius: 13px; color: white; font: 600 10pt \"Inter\"; padding: 0 14px; }\n"
"QPushButton:hover { border-color: #9775EA; }\n"
"QPushButton:pressed { background-color: #3010AF; }")
        self.confirmBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.layout_101.addWidget(self.confirmBtn)

        self.checkOutBtn = QPushButton(self.detailsCard)
        self.checkOutBtn.setObjectName(u"checkOutBtn")
        self.checkOutBtn.setVisible(False)
        self.checkOutBtn.setMinimumSize(QSize(0, 36))
        self.checkOutBtn.setMaximumSize(QSize(16777215, 36))
        self.checkOutBtn.setStyleSheet(u"QPushButton { background-color: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #7628FF, stop:0.45 #4920ED, stop:1 #2110B9);\n"
"  border: 1px solid #663BFF; border-radius: 13px; color: white; font: 600 10pt \"Inter\"; padding: 0 14px; }\n"
"QPushButton:hover { border-color: #9775EA; }\n"
"QPushButton:pressed { background-color: #3010AF; }")
        self.checkOutBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.layout_101.addWidget(self.checkOutBtn)

        self.extendStayBtn = QPushButton(self.detailsCard)
        self.extendStayBtn.setObjectName(u"extendStayBtn")
        self.extendStayBtn.setVisible(False)
        self.extendStayBtn.setMinimumSize(QSize(0, 32))
        self.extendStayBtn.setMaximumSize(QSize(16777215, 32))
        self.extendStayBtn.setStyleSheet(u"QPushButton { background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #241A72, stop:0.5 #2E1797, stop:1 #2A1C86);\n"
"  border: 1px solid #3D2BA8; border-radius: 13px; color: #dccef9; font: 500 9pt \"Inter\"; padding: 0 10px; }\n"
"QPushButton:hover { border-color: #5A45D6; }\n"
"QPushButton:checked { background-color: #4920ED; border-color: #663BFF; color: white; }\n"
"QPushButton:disabled { color: #6d69a3; }")
        self.extendStayBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.layout_101.addWidget(self.extendStayBtn)

        self.noShowBtn = QPushButton(self.detailsCard)
        self.noShowBtn.setObjectName(u"noShowBtn")
        self.noShowBtn.setVisible(False)
        self.noShowBtn.setMinimumSize(QSize(0, 32))
        self.noShowBtn.setMaximumSize(QSize(16777215, 32))
        self.noShowBtn.setStyleSheet(u"QPushButton { background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #241A72, stop:0.5 #2E1797, stop:1 #2A1C86);\n"
"  border: 1px solid #3D2BA8; border-radius: 13px; color: #dccef9; font: 500 9pt \"Inter\"; padding: 0 10px; }\n"
"QPushButton:hover { border-color: #5A45D6; }\n"
"QPushButton:checked { background-color: #4920ED; border-color: #663BFF; color: white; }\n"
"QPushButton:disabled { color: #6d69a3; }")
        self.noShowBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.layout_101.addWidget(self.noShowBtn)

        self.editCancelRow = QWidget(self.detailsCard)
        self.editCancelRow.setObjectName(u"editCancelRow")
        self.editCancelRow.setStyleSheet(u"background: transparent;")
        self.layout_59 = QHBoxLayout(self.editCancelRow)
        self.layout_59.setSpacing(8)
        self.layout_59.setObjectName(u"layout_59")
        self.layout_59.setContentsMargins(0, 0, 0, 0)
        self.editBtn = QPushButton(self.editCancelRow)
        self.editBtn.setObjectName(u"editBtn")
        self.editBtn.setMinimumSize(QSize(0, 32))
        self.editBtn.setMaximumSize(QSize(16777215, 32))
        self.editBtn.setStyleSheet(u"QPushButton { background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #241A72, stop:0.5 #2E1797, stop:1 #2A1C86);\n"
"  border: 1px solid #3D2BA8; border-radius: 13px; color: #dccef9; font: 500 9pt \"Inter\"; padding: 0 10px; }\n"
"QPushButton:hover { border-color: #5A45D6; }\n"
"QPushButton:checked { background-color: #4920ED; border-color: #663BFF; color: white; }\n"
"QPushButton:disabled { color: #6d69a3; }")
        self.editBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.layout_59.addWidget(self.editBtn)

        self.cancelBookingBtn = QPushButton(self.editCancelRow)
        self.cancelBookingBtn.setObjectName(u"cancelBookingBtn")
        self.cancelBookingBtn.setMinimumSize(QSize(0, 32))
        self.cancelBookingBtn.setMaximumSize(QSize(16777215, 32))
        self.cancelBookingBtn.setStyleSheet(u"QPushButton { background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #241A72, stop:0.5 #2E1797, stop:1 #2A1C86);\n"
"  border: 1px solid rgba(247,86,94,140); border-radius: 13px; color: #f7565e; font: 500 9pt \"Inter\"; padding: 0 10px; }\n"
"QPushButton:hover { border-color: #f7565e; }\n"
"QPushButton:checked { background-color: #4920ED; border-color: #663BFF; color: white; }\n"
"QPushButton:disabled { color: #6d69a3; }")
        self.cancelBookingBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.layout_59.addWidget(self.cancelBookingBtn)


        self.layout_101.addWidget(self.editCancelRow)


        self.layout_102.addWidget(self.detailsCard)


        self.layout_103.addWidget(self.body)


        self.layout_104.addWidget(self.pageContent)


        self.retranslateUi(Form)

        self.listStack.setCurrentIndex(1)


        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Reservations", None))
        self.label_1.setText(QCoreApplication.translate("Form", u"Reservations Management", None))
        self.label_2.setText(QCoreApplication.translate("Form", u"Manage hotel reservations and bookings", None))
        self.dateBtn.setText(QCoreApplication.translate("Form", u"  Today", None))
        self.newReservationBtn.setText(QCoreApplication.translate("Form", u"+   New Reservation", None))
        self.label_8.setText(QCoreApplication.translate("Form", u"Arrivals today", None))
        self.arrivalsValue.setText(QCoreApplication.translate("Form", u"0", None))
        self.label_13.setText(QCoreApplication.translate("Form", u"Departures today", None))
        self.departuresValue.setText(QCoreApplication.translate("Form", u"0", None))
        self.label_18.setText(QCoreApplication.translate("Form", u"In-house guests", None))
        self.inHouseValue.setText(QCoreApplication.translate("Form", u"0", None))
        self.label_23.setText(QCoreApplication.translate("Form", u"Pending approval", None))
        self.pendingValue.setText(QCoreApplication.translate("Form", u"0", None))
        self.label_28.setText(QCoreApplication.translate("Form", u"Select Date", None))
        self.calendarLegend.setText(QCoreApplication.translate("Form", u"<span style=\"color:#6bb4fe\">\u25cf</span>  Arrival&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<span style=\"color:#fec13a\">\u25cf</span>  Departure&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;\u00b7&nbsp;&nbsp;Click a day to filter", None))
        self.listTitle.setText(QCoreApplication.translate("Form", u"Reservations List", None))
        self.searchInput.setPlaceholderText(QCoreApplication.translate("Form", u"Search name, phone, room or ID...", None))
        self.filterAllBtn.setText(QCoreApplication.translate("Form", u"All", None))
        self.filterConfirmedBtn.setText(QCoreApplication.translate("Form", u"Confirmed", None))
        self.filterCheckedInBtn.setText(QCoreApplication.translate("Form", u"Checked in", None))
        self.filterPendingBtn.setText(QCoreApplication.translate("Form", u"Pending", None))
        self.filterCompletedBtn.setText(QCoreApplication.translate("Form", u"Completed", None))
        self.filterCancelledBtn.setText(QCoreApplication.translate("Form", u"Cancelled", None))
        self.filterNoShowBtn.setText(QCoreApplication.translate("Form", u"No-show", None))
        self.filterFaceMissingBtn.setText(QCoreApplication.translate("Form", u"Face missing", None))
        ___qtablewidgetitem = self.reservationsTable.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("Form", u"Guest", None))
        ___qtablewidgetitem1 = self.reservationsTable.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("Form", u"Room", None))
        ___qtablewidgetitem2 = self.reservationsTable.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("Form", u"Stay", None))
        ___qtablewidgetitem3 = self.reservationsTable.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("Form", u"Status", None))
        ___qtablewidgetitem4 = self.reservationsTable.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("Form", u"Face", None))
        self.emptyTitle.setText(QCoreApplication.translate("Form", u"No reservations yet", None))
        self.emptyText.setText(QCoreApplication.translate("Form", u"Reservations you create will appear here.", None))
        self.emptyCreateBtn.setText(QCoreApplication.translate("Form", u"+   Create the first reservation", None))
        self.errorTitle.setText(QCoreApplication.translate("Form", u"Could not load reservations", None))
        self.errorText.setText(QCoreApplication.translate("Form", u"Check the connection to the database and try again.", None))
        self.retryBtn.setText(QCoreApplication.translate("Form", u"Retry", None))
        self.paginationInfo.setText("")
        self.prevPageBtn.setText(QCoreApplication.translate("Form", u"Previous", None))
        self.pageLabel.setText(QCoreApplication.translate("Form", u"Page 1 / 1", None))
        self.nextPageBtn.setText(QCoreApplication.translate("Form", u"Next", None))
        self.label_60.setText(QCoreApplication.translate("Form", u"Reservation details", None))
        self.closeDetailsBtn.setText(QCoreApplication.translate("Form", u"\u2715", None))
        self.detailAvatar.setText("")
        self.detailName.setText(QCoreApplication.translate("Form", u"\u2014", None))
        self.detailGuestInfo.setText("")
        self.detailStatus.setText(QCoreApplication.translate("Form", u"\u2014", None))
        self.detailFace.setText(QCoreApplication.translate("Form", u"\u2014", None))
        self.label_72.setText(QCoreApplication.translate("Form", u"Reservation ID", None))
        self.detailId.setText(QCoreApplication.translate("Form", u"\u2014", None))
        self.label_76.setText(QCoreApplication.translate("Form", u"Phone", None))
        self.detailPhone.setText(QCoreApplication.translate("Form", u"\u2014", None))
        self.label_80.setText(QCoreApplication.translate("Form", u"Source", None))
        self.detailSource.setText(QCoreApplication.translate("Form", u"\u2014", None))
        self.label_84.setText(QCoreApplication.translate("Form", u"Room", None))
        self.detailRoom.setText(QCoreApplication.translate("Form", u"\u2014", None))
        self.label_88.setText(QCoreApplication.translate("Form", u"Stay", None))
        self.detailStay.setText(QCoreApplication.translate("Form", u"\u2014", None))
        self.label_92.setText(QCoreApplication.translate("Form", u"Guests", None))
        self.detailGuests.setText(QCoreApplication.translate("Form", u"\u2014", None))
        self.label_96.setText(QCoreApplication.translate("Form", u"Total", None))
        self.detailTotal.setText(QCoreApplication.translate("Form", u"\u2014", None))
        self.detailPayment.setText("")
        self.detailNote.setText("")
        self.cameraCheckInBtn.setText(QCoreApplication.translate("Form", u"  Check-in with camera", None))
        self.manualCheckInBtn.setText(QCoreApplication.translate("Form", u"Manual check-in (ID checked)", None))
        self.confirmBtn.setText(QCoreApplication.translate("Form", u"\u2713  Confirm reservation", None))
        self.checkOutBtn.setText(QCoreApplication.translate("Form", u"Check-out", None))
        self.extendStayBtn.setText(QCoreApplication.translate("Form", u"Extend stay", None))
        self.noShowBtn.setText(QCoreApplication.translate("Form", u"Mark as no-show", None))
        self.editBtn.setText(QCoreApplication.translate("Form", u"Edit", None))
        self.cancelBookingBtn.setText(QCoreApplication.translate("Form", u"Cancel booking", None))
    # retranslateUi

