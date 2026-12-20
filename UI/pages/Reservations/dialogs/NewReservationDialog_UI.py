# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'NewReservationDialog.ui'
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
from PySide6.QtWidgets import (QAbstractSpinBox, QApplication, QCheckBox, QComboBox,
    QDateEdit, QDialog, QFrame, QHBoxLayout,
    QLabel, QLineEdit, QPlainTextEdit, QPushButton,
    QSizePolicy, QSpacerItem, QSpinBox, QVBoxLayout,
    QWidget)
from . import NewReservationDialog_Resources_rc

class Ui_NewReservationDialog(object):
    def setupUi(self, NewReservationDialog):
        if not NewReservationDialog.objectName():
            NewReservationDialog.setObjectName(u"NewReservationDialog")
        NewReservationDialog.setStyleSheet(u"QDialog#NewReservationDialog { background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #151347, stop:1 #0d0c33); }\n"
"QLineEdit, QDateEdit, QComboBox, QSpinBox, QPlainTextEdit {\n"
"  background-color: #0c0c33; border: 1px solid rgba(90,77,220,110); border-radius: 10px;\n"
"  color: white; padding: 4px 10px; font: 10pt \"Inter\"; selection-background-color: #4920ED; }\n"
"QLineEdit:focus, QDateEdit:focus, QComboBox:focus, QSpinBox:focus, QPlainTextEdit:focus { border: 1px solid #663BFF; }\n"
"QLineEdit:disabled, QDateEdit:disabled, QComboBox:disabled { color: #6d69a3; background-color: #0a0a2b; }\n"
"QComboBox::drop-down, QDateEdit::drop-down { border: none; width: 28px; }\n"
"QComboBox::down-arrow, QDateEdit::down-arrow { image: url(:/Images/Images/chevron_down_icon.png); width: 14px; height: 14px; }\n"
"QComboBox QAbstractItemView { background-color: #12113f; color: white; border: 1px solid #3D2BA8; selection-background-color: #4920ED; outline: 0; padding: 4px; }\n"
"QCheckBox { color: #dccef9; fon"
                        "t: 9pt \"Inter\"; spacing: 8px; background: transparent; }\n"
"QCheckBox::indicator { width: 16px; height: 16px; border: 1px solid #3D2BA8; border-radius: 5px; background-color: #0c0c33; }\n"
"QCheckBox::indicator:checked { background-color: #7628FF; border-color: #663BFF; image: url(:/Images/Images/check_white_icon.png); }\n"
"QCalendarWidget QWidget { background-color: #12113f; color: white; alternate-background-color: #12113f; }\n"
"QCalendarWidget QToolButton { background: transparent; border: none; border-radius: 8px; padding: 5px; font: 600 10pt \"Inter\"; }\n"
"QCalendarWidget QToolButton:hover { background-color: #2E1797; }\n"
"QCalendarWidget QToolButton::menu-indicator { image: none; }\n"
"QCalendarWidget QAbstractItemView { selection-background-color: #7628FF; selection-color: white; outline: 0; }\n"
"QCalendarWidget QAbstractItemView:disabled { color: #4f4c7c; }\n"
"QPlainTextEdit { padding: 6px 10px; }")
        NewReservationDialog.resize(832, 560)
        NewReservationDialog.setModal(True)
        self.layout_71 = QVBoxLayout(NewReservationDialog)
        self.layout_71.setSpacing(12)
        self.layout_71.setObjectName(u"layout_71")
        self.layout_71.setContentsMargins(24, 18, 24, 18)
        self.titleRow = QWidget(NewReservationDialog)
        self.titleRow.setObjectName(u"titleRow")
        self.titleRow.setStyleSheet(u"background: transparent;")
        self.layout_6 = QHBoxLayout(self.titleRow)
        self.layout_6.setSpacing(8)
        self.layout_6.setObjectName(u"layout_6")
        self.layout_6.setContentsMargins(0, 0, 0, 0)
        self.widget_4 = QWidget(self.titleRow)
        self.widget_4.setObjectName(u"widget_4")
        self.widget_4.setStyleSheet(u"background: transparent;")
        self.layout_3 = QVBoxLayout(self.widget_4)
        self.layout_3.setSpacing(2)
        self.layout_3.setObjectName(u"layout_3")
        self.layout_3.setContentsMargins(0, 0, 0, 0)
        self.label_1 = QLabel(self.widget_4)
        self.label_1.setObjectName(u"label_1")
        self.label_1.setStyleSheet(u"font: 700 18pt \"Inter\"; color: #ffffff; background: transparent; border: none;")

        self.layout_3.addWidget(self.label_1)

        self.label_2 = QLabel(self.widget_4)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setStyleSheet(u"font: 400 9pt \"Inter\"; color: #9c98d5; background: transparent; border: none;")

        self.layout_3.addWidget(self.label_2)


        self.layout_6.addWidget(self.widget_4)

        self.spacer_5 = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layout_6.addItem(self.spacer_5)

        self.closeBtn = QPushButton(self.titleRow)
        self.closeBtn.setObjectName(u"closeBtn")
        self.closeBtn.setMinimumSize(QSize(34, 32))
        self.closeBtn.setMaximumSize(QSize(34, 32))
        self.closeBtn.setStyleSheet(u"QPushButton { background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #241A72, stop:0.5 #2E1797, stop:1 #2A1C86);\n"
"  border: 1px solid #3D2BA8; border-radius: 13px; color: #dccef9; font: 500 9pt \"Inter\"; padding: 0; }\n"
"QPushButton:hover { border-color: #5A45D6; }\n"
"QPushButton:checked { background-color: #4920ED; border-color: #663BFF; color: white; }\n"
"QPushButton:disabled { color: #6d69a3; }")
        self.closeBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.layout_6.addWidget(self.closeBtn)


        self.layout_71.addWidget(self.titleRow)

        self.sourceRow = QWidget(NewReservationDialog)
        self.sourceRow.setObjectName(u"sourceRow")
        self.sourceRow.setStyleSheet(u"background: transparent;")
        self.layout_8 = QHBoxLayout(self.sourceRow)
        self.layout_8.setSpacing(8)
        self.layout_8.setObjectName(u"layout_8")
        self.layout_8.setContentsMargins(0, 0, 0, 0)
        self.phoneBtn = QPushButton(self.sourceRow)
        self.phoneBtn.setObjectName(u"phoneBtn")
        self.phoneBtn.setMinimumSize(QSize(0, 36))
        self.phoneBtn.setMaximumSize(QSize(16777215, 36))
        self.phoneBtn.setStyleSheet(u"QPushButton { background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #241A72, stop:0.5 #2E1797, stop:1 #2A1C86);\n"
"  border: 1px solid #3D2BA8; border-radius: 13px; color: #dccef9; font: 500 9pt \"Inter\"; padding: 0 10px; }\n"
"QPushButton:hover { border-color: #5A45D6; }\n"
"QPushButton:checked { background-color: #4920ED; border-color: #663BFF; color: white; }\n"
"QPushButton:disabled { color: #6d69a3; }")
        self.phoneBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.phoneBtn.setCheckable(True)
        self.phoneBtn.setAutoExclusive(True)
        self.phoneBtn.setChecked(True)

        self.layout_8.addWidget(self.phoneBtn)

        self.walkInBtn = QPushButton(self.sourceRow)
        self.walkInBtn.setObjectName(u"walkInBtn")
        self.walkInBtn.setMinimumSize(QSize(0, 36))
        self.walkInBtn.setMaximumSize(QSize(16777215, 36))
        self.walkInBtn.setStyleSheet(u"QPushButton { background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #241A72, stop:0.5 #2E1797, stop:1 #2A1C86);\n"
"  border: 1px solid #3D2BA8; border-radius: 13px; color: #dccef9; font: 500 9pt \"Inter\"; padding: 0 10px; }\n"
"QPushButton:hover { border-color: #5A45D6; }\n"
"QPushButton:checked { background-color: #4920ED; border-color: #663BFF; color: white; }\n"
"QPushButton:disabled { color: #6d69a3; }")
        self.walkInBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.walkInBtn.setCheckable(True)
        self.walkInBtn.setAutoExclusive(True)

        self.layout_8.addWidget(self.walkInBtn)

        self.spacer_7 = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layout_8.addItem(self.spacer_7)


        self.layout_71.addWidget(self.sourceRow)

        self.bodyRow = QWidget(NewReservationDialog)
        self.bodyRow.setObjectName(u"bodyRow")
        self.bodyRow.setStyleSheet(u"background: transparent;")
        self.layout_70 = QHBoxLayout(self.bodyRow)
        self.layout_70.setSpacing(14)
        self.layout_70.setObjectName(u"layout_70")
        self.layout_70.setContentsMargins(0, 0, 0, 0)
        self.leftCol = QWidget(self.bodyRow)
        self.leftCol.setObjectName(u"leftCol")
        self.leftCol.setMinimumSize(QSize(450, 0))
        self.leftCol.setMaximumSize(QSize(450, 16777215))
        self.leftCol.setStyleSheet(u"background: transparent;")
        self.layout_67 = QVBoxLayout(self.leftCol)
        self.layout_67.setSpacing(10)
        self.layout_67.setObjectName(u"layout_67")
        self.layout_67.setContentsMargins(0, 0, 0, 0)
        self.guestCard = QFrame(self.leftCol)
        self.guestCard.setObjectName(u"guestCard")
        self.guestCard.setStyleSheet(u"QFrame#guestCard { background-color: rgba(24,20,106,85); border: 1px solid rgba(90,77,220,70); border-radius: 14px; }")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Maximum)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.guestCard.sizePolicy().hasHeightForWidth())
        self.guestCard.setSizePolicy(sizePolicy)
        self.layout_23 = QVBoxLayout(self.guestCard)
        self.layout_23.setSpacing(8)
        self.layout_23.setObjectName(u"layout_23")
        self.layout_23.setContentsMargins(14, 12, 14, 14)
        self.label_22 = QLabel(self.guestCard)
        self.label_22.setObjectName(u"label_22")
        self.label_22.setStyleSheet(u"font: 600 8pt \"Inter\"; color: #9c98d5; background: transparent; border: none;")

        self.layout_23.addWidget(self.label_22)

        self.guestRow = QWidget(self.guestCard)
        self.guestRow.setObjectName(u"guestRow")
        self.guestRow.setStyleSheet(u"background: transparent;")
        self.layout_21 = QHBoxLayout(self.guestRow)
        self.layout_21.setSpacing(10)
        self.layout_21.setObjectName(u"layout_21")
        self.layout_21.setContentsMargins(0, 0, 0, 0)
        self.guestCombo = QComboBox(self.guestRow)
        self.guestCombo.setObjectName(u"guestCombo")
        self.guestCombo.setMinimumSize(QSize(0, 36))

        self.layout_21.addWidget(self.guestCombo)

        self.newGuestBtn = QPushButton(self.guestRow)
        self.newGuestBtn.setObjectName(u"newGuestBtn")
        self.newGuestBtn.setMinimumSize(QSize(132, 36))
        self.newGuestBtn.setMaximumSize(QSize(132, 36))
        self.newGuestBtn.setStyleSheet(u"QPushButton { background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #241A72, stop:0.5 #2E1797, stop:1 #2A1C86);\n"
"  border: 1px dashed rgba(102,59,255,170); border-radius: 13px; color: #aa9cfc; font: 500 9pt \"Inter\"; padding: 0 10px; }\n"
"QPushButton:hover { border-color: #5A45D6; }\n"
"QPushButton:checked { background-color: #4920ED; border-color: #663BFF; color: white; }\n"
"QPushButton:disabled { color: #6d69a3; }")
        self.newGuestBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.layout_21.addWidget(self.newGuestBtn)


        self.layout_23.addWidget(self.guestRow)

        self.newGuestFrame = QFrame(self.guestCard)
        self.newGuestFrame.setObjectName(u"newGuestFrame")
        self.newGuestFrame.setVisible(False)
        self.newGuestFrame.setStyleSheet(u"QFrame#newGuestFrame { background: rgba(14,15,53,153); border: 1px dashed rgba(102,59,255,120); border-radius: 12px; }")
        self.layout_20 = QVBoxLayout(self.newGuestFrame)
        self.layout_20.setSpacing(8)
        self.layout_20.setObjectName(u"layout_20")
        self.layout_20.setContentsMargins(12, 10, 12, 12)
        self.widget_11 = QWidget(self.newGuestFrame)
        self.widget_11.setObjectName(u"widget_11")
        self.widget_11.setStyleSheet(u"background: transparent;")
        self.layout_10 = QVBoxLayout(self.widget_11)
        self.layout_10.setSpacing(4)
        self.layout_10.setObjectName(u"layout_10")
        self.layout_10.setContentsMargins(0, 0, 0, 0)
        self.label_9 = QLabel(self.widget_11)
        self.label_9.setObjectName(u"label_9")
        self.label_9.setStyleSheet(u"font: 500 9pt \"Inter\"; color: #b8b4e6; background: transparent; border: none;")

        self.layout_10.addWidget(self.label_9)

        self.newGuestName = QLineEdit(self.widget_11)
        self.newGuestName.setObjectName(u"newGuestName")
        self.newGuestName.setMinimumSize(QSize(0, 36))

        self.layout_10.addWidget(self.newGuestName)


        self.layout_20.addWidget(self.widget_11)

        self.widget_19 = QWidget(self.newGuestFrame)
        self.widget_19.setObjectName(u"widget_19")
        self.widget_19.setStyleSheet(u"background: transparent;")
        self.layout_18 = QHBoxLayout(self.widget_19)
        self.layout_18.setSpacing(10)
        self.layout_18.setObjectName(u"layout_18")
        self.layout_18.setContentsMargins(0, 0, 0, 0)
        self.widget_14 = QWidget(self.widget_19)
        self.widget_14.setObjectName(u"widget_14")
        self.widget_14.setStyleSheet(u"background: transparent;")
        self.layout_13 = QVBoxLayout(self.widget_14)
        self.layout_13.setSpacing(4)
        self.layout_13.setObjectName(u"layout_13")
        self.layout_13.setContentsMargins(0, 0, 0, 0)
        self.label_12 = QLabel(self.widget_14)
        self.label_12.setObjectName(u"label_12")
        self.label_12.setStyleSheet(u"font: 500 9pt \"Inter\"; color: #b8b4e6; background: transparent; border: none;")

        self.layout_13.addWidget(self.label_12)

        self.newGuestPhone = QLineEdit(self.widget_14)
        self.newGuestPhone.setObjectName(u"newGuestPhone")
        self.newGuestPhone.setMinimumSize(QSize(0, 36))

        self.layout_13.addWidget(self.newGuestPhone)


        self.layout_18.addWidget(self.widget_14)

        self.widget_17 = QWidget(self.widget_19)
        self.widget_17.setObjectName(u"widget_17")
        self.widget_17.setStyleSheet(u"background: transparent;")
        self.layout_16 = QVBoxLayout(self.widget_17)
        self.layout_16.setSpacing(4)
        self.layout_16.setObjectName(u"layout_16")
        self.layout_16.setContentsMargins(0, 0, 0, 0)
        self.label_15 = QLabel(self.widget_17)
        self.label_15.setObjectName(u"label_15")
        self.label_15.setStyleSheet(u"font: 500 9pt \"Inter\"; color: #b8b4e6; background: transparent; border: none;")

        self.layout_16.addWidget(self.label_15)

        self.newGuestPassport = QLineEdit(self.widget_17)
        self.newGuestPassport.setObjectName(u"newGuestPassport")
        self.newGuestPassport.setMinimumSize(QSize(0, 36))

        self.layout_16.addWidget(self.newGuestPassport)


        self.layout_18.addWidget(self.widget_17)


        self.layout_20.addWidget(self.widget_19)


        self.layout_23.addWidget(self.newGuestFrame)


        self.layout_67.addWidget(self.guestCard)

        self.stayCard = QFrame(self.leftCol)
        self.stayCard.setObjectName(u"stayCard")
        self.stayCard.setStyleSheet(u"QFrame#stayCard { background-color: rgba(24,20,106,85); border: 1px solid rgba(90,77,220,70); border-radius: 14px; }")
        sizePolicy.setHeightForWidth(self.stayCard.sizePolicy().hasHeightForWidth())
        self.stayCard.setSizePolicy(sizePolicy)
        self.layout_49 = QVBoxLayout(self.stayCard)
        self.layout_49.setSpacing(10)
        self.layout_49.setObjectName(u"layout_49")
        self.layout_49.setContentsMargins(14, 12, 14, 14)
        self.label_48 = QLabel(self.stayCard)
        self.label_48.setObjectName(u"label_48")
        self.label_48.setStyleSheet(u"font: 600 8pt \"Inter\"; color: #9c98d5; background: transparent; border: none;")

        self.layout_49.addWidget(self.label_48)

        self.widget_31 = QWidget(self.stayCard)
        self.widget_31.setObjectName(u"widget_31")
        self.widget_31.setStyleSheet(u"background: transparent;")
        self.layout_30 = QHBoxLayout(self.widget_31)
        self.layout_30.setSpacing(10)
        self.layout_30.setObjectName(u"layout_30")
        self.layout_30.setContentsMargins(0, 0, 0, 0)
        self.widget_26 = QWidget(self.widget_31)
        self.widget_26.setObjectName(u"widget_26")
        self.widget_26.setStyleSheet(u"background: transparent;")
        self.layout_25 = QVBoxLayout(self.widget_26)
        self.layout_25.setSpacing(4)
        self.layout_25.setObjectName(u"layout_25")
        self.layout_25.setContentsMargins(0, 0, 0, 0)
        self.label_24 = QLabel(self.widget_26)
        self.label_24.setObjectName(u"label_24")
        self.label_24.setStyleSheet(u"font: 500 9pt \"Inter\"; color: #b8b4e6; background: transparent; border: none;")

        self.layout_25.addWidget(self.label_24)

        self.checkInDate = QDateEdit(self.widget_26)
        self.checkInDate.setObjectName(u"checkInDate")
        self.checkInDate.setMinimumSize(QSize(0, 36))
        self.checkInDate.setCalendarPopup(True)

        self.layout_25.addWidget(self.checkInDate)


        self.layout_30.addWidget(self.widget_26)

        self.widget_29 = QWidget(self.widget_31)
        self.widget_29.setObjectName(u"widget_29")
        self.widget_29.setStyleSheet(u"background: transparent;")
        self.layout_28 = QVBoxLayout(self.widget_29)
        self.layout_28.setSpacing(4)
        self.layout_28.setObjectName(u"layout_28")
        self.layout_28.setContentsMargins(0, 0, 0, 0)
        self.label_27 = QLabel(self.widget_29)
        self.label_27.setObjectName(u"label_27")
        self.label_27.setStyleSheet(u"font: 500 9pt \"Inter\"; color: #b8b4e6; background: transparent; border: none;")

        self.layout_28.addWidget(self.label_27)

        self.checkOutDate = QDateEdit(self.widget_29)
        self.checkOutDate.setObjectName(u"checkOutDate")
        self.checkOutDate.setMinimumSize(QSize(0, 36))
        self.checkOutDate.setCalendarPopup(True)

        self.layout_28.addWidget(self.checkOutDate)


        self.layout_30.addWidget(self.widget_29)


        self.layout_49.addWidget(self.widget_31)

        self.widget_39 = QWidget(self.stayCard)
        self.widget_39.setObjectName(u"widget_39")
        self.widget_39.setStyleSheet(u"background: transparent;")
        self.layout_38 = QHBoxLayout(self.widget_39)
        self.layout_38.setSpacing(10)
        self.layout_38.setObjectName(u"layout_38")
        self.layout_38.setContentsMargins(0, 0, 0, 0)
        self.widget_34 = QWidget(self.widget_39)
        self.widget_34.setObjectName(u"widget_34")
        self.widget_34.setStyleSheet(u"background: transparent;")
        self.layout_33 = QVBoxLayout(self.widget_34)
        self.layout_33.setSpacing(4)
        self.layout_33.setObjectName(u"layout_33")
        self.layout_33.setContentsMargins(0, 0, 0, 0)
        self.label_32 = QLabel(self.widget_34)
        self.label_32.setObjectName(u"label_32")
        self.label_32.setStyleSheet(u"font: 500 9pt \"Inter\"; color: #b8b4e6; background: transparent; border: none;")

        self.layout_33.addWidget(self.label_32)

        self.roomTypeCombo = QComboBox(self.widget_34)
        self.roomTypeCombo.setObjectName(u"roomTypeCombo")
        self.roomTypeCombo.setMinimumSize(QSize(0, 36))

        self.layout_33.addWidget(self.roomTypeCombo)


        self.layout_38.addWidget(self.widget_34)

        self.widget_37 = QWidget(self.widget_39)
        self.widget_37.setObjectName(u"widget_37")
        self.widget_37.setStyleSheet(u"background: transparent;")
        self.layout_36 = QVBoxLayout(self.widget_37)
        self.layout_36.setSpacing(4)
        self.layout_36.setObjectName(u"layout_36")
        self.layout_36.setContentsMargins(0, 0, 0, 0)
        self.label_35 = QLabel(self.widget_37)
        self.label_35.setObjectName(u"label_35")
        self.label_35.setStyleSheet(u"font: 500 9pt \"Inter\"; color: #b8b4e6; background: transparent; border: none;")

        self.layout_36.addWidget(self.label_35)

        self.roomCombo = QComboBox(self.widget_37)
        self.roomCombo.setObjectName(u"roomCombo")
        self.roomCombo.setMinimumSize(QSize(0, 36))

        self.layout_36.addWidget(self.roomCombo)


        self.layout_38.addWidget(self.widget_37)


        self.layout_49.addWidget(self.widget_39)

        self.widget_47 = QWidget(self.stayCard)
        self.widget_47.setObjectName(u"widget_47")
        self.widget_47.setStyleSheet(u"background: transparent;")
        self.layout_46 = QHBoxLayout(self.widget_47)
        self.layout_46.setSpacing(10)
        self.layout_46.setObjectName(u"layout_46")
        self.layout_46.setContentsMargins(0, 0, 0, 0)
        self.widget_42 = QWidget(self.widget_47)
        self.widget_42.setObjectName(u"widget_42")
        self.widget_42.setStyleSheet(u"background: transparent;")
        self.layout_41 = QVBoxLayout(self.widget_42)
        self.layout_41.setSpacing(4)
        self.layout_41.setObjectName(u"layout_41")
        self.layout_41.setContentsMargins(0, 0, 0, 0)
        self.label_40 = QLabel(self.widget_42)
        self.label_40.setObjectName(u"label_40")
        self.label_40.setStyleSheet(u"font: 500 9pt \"Inter\"; color: #b8b4e6; background: transparent; border: none;")

        self.layout_41.addWidget(self.label_40)

        self.adultsSpin = QSpinBox(self.widget_42)
        self.adultsSpin.setObjectName(u"adultsSpin")
        self.adultsSpin.setMinimumSize(QSize(0, 36))
        self.adultsSpin.setButtonSymbols(QAbstractSpinBox.ButtonSymbols.NoButtons)
        self.adultsSpin.setMinimum(1)
        self.adultsSpin.setMaximum(10)
        self.adultsSpin.setValue(1)

        self.layout_41.addWidget(self.adultsSpin)


        self.layout_46.addWidget(self.widget_42)

        self.widget_45 = QWidget(self.widget_47)
        self.widget_45.setObjectName(u"widget_45")
        self.widget_45.setStyleSheet(u"background: transparent;")
        self.layout_44 = QVBoxLayout(self.widget_45)
        self.layout_44.setSpacing(4)
        self.layout_44.setObjectName(u"layout_44")
        self.layout_44.setContentsMargins(0, 0, 0, 0)
        self.label_43 = QLabel(self.widget_45)
        self.label_43.setObjectName(u"label_43")
        self.label_43.setStyleSheet(u"font: 500 9pt \"Inter\"; color: #b8b4e6; background: transparent; border: none;")

        self.layout_44.addWidget(self.label_43)

        self.childrenSpin = QSpinBox(self.widget_45)
        self.childrenSpin.setObjectName(u"childrenSpin")
        self.childrenSpin.setMinimumSize(QSize(0, 36))
        self.childrenSpin.setButtonSymbols(QAbstractSpinBox.ButtonSymbols.NoButtons)
        self.childrenSpin.setMinimum(0)
        self.childrenSpin.setMaximum(10)
        self.childrenSpin.setValue(0)

        self.layout_44.addWidget(self.childrenSpin)


        self.layout_46.addWidget(self.widget_45)


        self.layout_49.addWidget(self.widget_47)


        self.layout_67.addWidget(self.stayCard)

        self.spacer_66 = QSpacerItem(0, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.layout_67.addItem(self.spacer_66)


        self.layout_70.addWidget(self.leftCol)

        self.rightCol = QWidget(self.bodyRow)
        self.rightCol.setObjectName(u"rightCol")
        self.rightCol.setMinimumSize(QSize(320, 0))
        self.rightCol.setMaximumSize(QSize(320, 16777215))
        self.rightCol.setStyleSheet(u"background: transparent;")
        self.layout_69 = QVBoxLayout(self.rightCol)
        self.layout_69.setSpacing(10)
        self.layout_69.setObjectName(u"layout_69")
        self.layout_69.setContentsMargins(0, 0, 0, 0)
        self.notesCard = QFrame(self.rightCol)
        self.notesCard.setObjectName(u"notesCard")
        self.notesCard.setStyleSheet(u"QFrame#notesCard { background-color: rgba(24,20,106,85); border: 1px solid rgba(90,77,220,70); border-radius: 14px; }")
        sizePolicy.setHeightForWidth(self.notesCard.sizePolicy().hasHeightForWidth())
        self.notesCard.setSizePolicy(sizePolicy)
        self.layout_51 = QVBoxLayout(self.notesCard)
        self.layout_51.setSpacing(8)
        self.layout_51.setObjectName(u"layout_51")
        self.layout_51.setContentsMargins(14, 12, 14, 14)
        self.label_50 = QLabel(self.notesCard)
        self.label_50.setObjectName(u"label_50")
        self.label_50.setStyleSheet(u"font: 600 8pt \"Inter\"; color: #9c98d5; background: transparent; border: none;")

        self.layout_51.addWidget(self.label_50)

        self.notesInput = QPlainTextEdit(self.notesCard)
        self.notesInput.setObjectName(u"notesInput")
        self.notesInput.setMinimumSize(QSize(0, 52))
        self.notesInput.setMaximumSize(QSize(16777215, 52))

        self.layout_51.addWidget(self.notesInput)


        self.layout_69.addWidget(self.notesCard)

        self.faceFrame = QFrame(self.rightCol)
        self.faceFrame.setObjectName(u"faceFrame")
        self.faceFrame.setStyleSheet(u"QFrame#faceFrame { background-color: rgba(24,20,106,85); border: 1px solid rgba(90,77,220,70); border-radius: 14px; }")
        sizePolicy.setHeightForWidth(self.faceFrame.sizePolicy().hasHeightForWidth())
        self.faceFrame.setSizePolicy(sizePolicy)
        self.layout_59 = QVBoxLayout(self.faceFrame)
        self.layout_59.setSpacing(6)
        self.layout_59.setObjectName(u"layout_59")
        self.layout_59.setContentsMargins(14, 12, 14, 12)
        self.widget_55 = QWidget(self.faceFrame)
        self.widget_55.setObjectName(u"widget_55")
        self.widget_55.setStyleSheet(u"background: transparent;")
        self.layout_54 = QHBoxLayout(self.widget_55)
        self.layout_54.setSpacing(8)
        self.layout_54.setObjectName(u"layout_54")
        self.layout_54.setContentsMargins(0, 0, 0, 0)
        self.label_52 = QLabel(self.widget_55)
        self.label_52.setObjectName(u"label_52")
        self.label_52.setStyleSheet(u"font: 600 8pt \"Inter\"; color: #9c98d5; background: transparent; border: none;")

        self.layout_54.addWidget(self.label_52)

        self.spacer_53 = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layout_54.addItem(self.spacer_53)

        self.faceBadge = QLabel(self.widget_55)
        self.faceBadge.setObjectName(u"faceBadge")
        self.faceBadge.setMinimumSize(QSize(0, 23))
        self.faceBadge.setMaximumSize(QSize(130, 23))
        self.faceBadge.setStyleSheet(u"font: 600 8pt \"Inter\"; color: rgb(254,193,58); background-color: rgba(254,193,58,25); border: 1px solid rgba(254,193,58,90); border-radius: 11px; padding: 0 8px;")

        self.layout_54.addWidget(self.faceBadge)


        self.layout_59.addWidget(self.widget_55)

        self.faceHint = QLabel(self.faceFrame)
        self.faceHint.setObjectName(u"faceHint")
        self.faceHint.setMinimumSize(QSize(0, 44))
        self.faceHint.setStyleSheet(u"font: 400 8pt \"Inter\"; color: #9c98d5; background: transparent; border: none;")
        self.faceHint.setWordWrap(True)
        self.faceHint.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)

        self.layout_59.addWidget(self.faceHint)

        self.widget_58 = QWidget(self.faceFrame)
        self.widget_58.setObjectName(u"widget_58")
        self.widget_58.setStyleSheet(u"background: transparent;")
        self.layout_57 = QHBoxLayout(self.widget_58)
        self.layout_57.setSpacing(8)
        self.layout_57.setObjectName(u"layout_57")
        self.layout_57.setContentsMargins(0, 0, 0, 0)
        self.captureBtn = QPushButton(self.widget_58)
        self.captureBtn.setObjectName(u"captureBtn")
        self.captureBtn.setMinimumSize(QSize(0, 32))
        self.captureBtn.setMaximumSize(QSize(16777215, 32))
        self.captureBtn.setStyleSheet(u"QPushButton { background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #241A72, stop:0.5 #2E1797, stop:1 #2A1C86);\n"
"  border: 1px solid #3D2BA8; border-radius: 13px; color: #dccef9; font: 500 9pt \"Inter\"; padding: 0 8px; }\n"
"QPushButton:hover { border-color: #5A45D6; }\n"
"QPushButton:checked { background-color: #4920ED; border-color: #663BFF; color: white; }\n"
"QPushButton:disabled { color: #6d69a3; }")
        self.captureBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        icon = QIcon()
        icon.addFile(u":/Images/Images/camera_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.captureBtn.setIcon(icon)

        self.layout_57.addWidget(self.captureBtn)

        self.importBtn = QPushButton(self.widget_58)
        self.importBtn.setObjectName(u"importBtn")
        self.importBtn.setMinimumSize(QSize(0, 32))
        self.importBtn.setMaximumSize(QSize(16777215, 32))
        self.importBtn.setStyleSheet(u"QPushButton { background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #241A72, stop:0.5 #2E1797, stop:1 #2A1C86);\n"
"  border: 1px solid #3D2BA8; border-radius: 13px; color: #dccef9; font: 500 9pt \"Inter\"; padding: 0 8px; }\n"
"QPushButton:hover { border-color: #5A45D6; }\n"
"QPushButton:checked { background-color: #4920ED; border-color: #663BFF; color: white; }\n"
"QPushButton:disabled { color: #6d69a3; }")
        self.importBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.layout_57.addWidget(self.importBtn)

        self.spacer_56 = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layout_57.addItem(self.spacer_56)


        self.layout_59.addWidget(self.widget_58)

        self.photoLabel = QLabel(self.faceFrame)
        self.photoLabel.setObjectName(u"photoLabel")
        self.photoLabel.setStyleSheet(u"font: 400 8pt \"Inter\"; color: #aa9cfc; background: transparent; border: none;")

        self.layout_59.addWidget(self.photoLabel)

        self.consentCheck = QCheckBox(self.faceFrame)
        self.consentCheck.setObjectName(u"consentCheck")

        self.layout_59.addWidget(self.consentCheck)


        self.layout_69.addWidget(self.faceFrame)

        self.idCheck = QCheckBox(self.rightCol)
        self.idCheck.setObjectName(u"idCheck")
        self.idCheck.setVisible(False)

        self.layout_69.addWidget(self.idCheck)

        self.spacer_68 = QSpacerItem(0, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.layout_69.addItem(self.spacer_68)

        self.summaryFrame = QFrame(self.rightCol)
        self.summaryFrame.setObjectName(u"summaryFrame")
        self.summaryFrame.setStyleSheet(u"QFrame#summaryFrame { background: rgba(8,8,34,200); border: 1px solid rgba(254,193,58,90); border-radius: 14px; }")
        sizePolicy.setHeightForWidth(self.summaryFrame.sizePolicy().hasHeightForWidth())
        self.summaryFrame.setSizePolicy(sizePolicy)
        self.layout_63 = QVBoxLayout(self.summaryFrame)
        self.layout_63.setSpacing(2)
        self.layout_63.setObjectName(u"layout_63")
        self.layout_63.setContentsMargins(14, 10, 14, 10)
        self.widget_62 = QWidget(self.summaryFrame)
        self.widget_62.setObjectName(u"widget_62")
        self.widget_62.setStyleSheet(u"background: transparent;")
        self.layout_61 = QHBoxLayout(self.widget_62)
        self.layout_61.setSpacing(8)
        self.layout_61.setObjectName(u"layout_61")
        self.layout_61.setContentsMargins(0, 0, 0, 0)
        self.summaryLabel = QLabel(self.widget_62)
        self.summaryLabel.setObjectName(u"summaryLabel")
        self.summaryLabel.setStyleSheet(u"font: 600 10pt \"Inter\"; color: #dccef9; background: transparent; border: none;")

        self.layout_61.addWidget(self.summaryLabel)

        self.spacer_60 = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layout_61.addItem(self.spacer_60)

        self.totalLabel = QLabel(self.widget_62)
        self.totalLabel.setObjectName(u"totalLabel")
        self.totalLabel.setStyleSheet(u"font: 700 18pt \"Inter\"; color: #FEC13A; background: transparent; border: none;")

        self.layout_61.addWidget(self.totalLabel)


        self.layout_63.addWidget(self.widget_62)

        self.availabilityLabel = QLabel(self.summaryFrame)
        self.availabilityLabel.setObjectName(u"availabilityLabel")
        self.availabilityLabel.setStyleSheet(u"font: 400 9pt \"Inter\"; color: #9c98d5; background: transparent; border: none;")
        self.availabilityLabel.setWordWrap(True)

        self.layout_63.addWidget(self.availabilityLabel)


        self.layout_69.addWidget(self.summaryFrame)


        self.layout_70.addWidget(self.rightCol)


        self.layout_71.addWidget(self.bodyRow)

        self.errorLabel = QLabel(NewReservationDialog)
        self.errorLabel.setObjectName(u"errorLabel")
        self.errorLabel.setVisible(False)
        self.errorLabel.setStyleSheet(u"font: 500 9pt \"Inter\"; color: #f7565e; background-color: rgba(247,86,94,25); border: 1px solid rgba(247,86,94,90); border-radius: 10px; padding: 8px;")
        self.errorLabel.setWordWrap(True)

        self.layout_71.addWidget(self.errorLabel)

        self.footRow = QWidget(NewReservationDialog)
        self.footRow.setObjectName(u"footRow")
        self.footRow.setStyleSheet(u"background: transparent;")
        self.layout_65 = QHBoxLayout(self.footRow)
        self.layout_65.setSpacing(10)
        self.layout_65.setObjectName(u"layout_65")
        self.layout_65.setContentsMargins(0, 0, 0, 0)
        self.spacer_64 = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layout_65.addItem(self.spacer_64)

        self.cancelBtn = QPushButton(self.footRow)
        self.cancelBtn.setObjectName(u"cancelBtn")
        self.cancelBtn.setMinimumSize(QSize(120, 40))
        self.cancelBtn.setMaximumSize(QSize(16777215, 40))
        self.cancelBtn.setStyleSheet(u"QPushButton { background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #241A72, stop:0.5 #2E1797, stop:1 #2A1C86);\n"
"  border: 1px solid #3D2BA8; border-radius: 13px; color: #dccef9; font: 500 9pt \"Inter\"; padding: 0 10px; }\n"
"QPushButton:hover { border-color: #5A45D6; }\n"
"QPushButton:checked { background-color: #4920ED; border-color: #663BFF; color: white; }\n"
"QPushButton:disabled { color: #6d69a3; }")
        self.cancelBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.layout_65.addWidget(self.cancelBtn)

        self.createBtn = QPushButton(self.footRow)
        self.createBtn.setObjectName(u"createBtn")
        self.createBtn.setMinimumSize(QSize(190, 40))
        self.createBtn.setMaximumSize(QSize(16777215, 40))
        self.createBtn.setStyleSheet(u"QPushButton { background-color: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #7628FF, stop:0.45 #4920ED, stop:1 #2110B9);\n"
"  border: 1px solid #663BFF; border-radius: 13px; color: white; font: 600 10pt \"Inter\"; padding: 0 14px; }\n"
"QPushButton:hover { border-color: #9775EA; }\n"
"QPushButton:pressed { background-color: #3010AF; }")
        self.createBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.layout_65.addWidget(self.createBtn)


        self.layout_71.addWidget(self.footRow)


        self.retranslateUi(NewReservationDialog)

        QMetaObject.connectSlotsByName(NewReservationDialog)
    # setupUi

    def retranslateUi(self, NewReservationDialog):
        NewReservationDialog.setWindowTitle(QCoreApplication.translate("NewReservationDialog", u"New Reservation", None))
        self.label_1.setText(QCoreApplication.translate("NewReservationDialog", u"New Reservation", None))
        self.label_2.setText(QCoreApplication.translate("NewReservationDialog", u"Book a room by phone or for a guest at the desk.", None))
        self.closeBtn.setText(QCoreApplication.translate("NewReservationDialog", u"\u2715", None))
        self.phoneBtn.setText(QCoreApplication.translate("NewReservationDialog", u"Phone reservation", None))
        self.walkInBtn.setText(QCoreApplication.translate("NewReservationDialog", u"Walk-in (at the desk)", None))
        self.label_22.setText(QCoreApplication.translate("NewReservationDialog", u"GUEST", None))
        self.newGuestBtn.setText(QCoreApplication.translate("NewReservationDialog", u"+  New guest", None))
        self.label_9.setText(QCoreApplication.translate("NewReservationDialog", u"Full name", None))
        self.newGuestName.setPlaceholderText(QCoreApplication.translate("NewReservationDialog", u"First and last name", None))
        self.label_12.setText(QCoreApplication.translate("NewReservationDialog", u"Phone", None))
        self.newGuestPhone.setPlaceholderText(QCoreApplication.translate("NewReservationDialog", u"+216 ...", None))
        self.label_15.setText(QCoreApplication.translate("NewReservationDialog", u"Passport / ID", None))
        self.newGuestPassport.setPlaceholderText(QCoreApplication.translate("NewReservationDialog", u"Optional", None))
        self.label_48.setText(QCoreApplication.translate("NewReservationDialog", u"STAY", None))
        self.label_24.setText(QCoreApplication.translate("NewReservationDialog", u"Check-in", None))
        self.checkInDate.setDisplayFormat(QCoreApplication.translate("NewReservationDialog", u"dd MMM yyyy", None))
        self.label_27.setText(QCoreApplication.translate("NewReservationDialog", u"Check-out", None))
        self.checkOutDate.setDisplayFormat(QCoreApplication.translate("NewReservationDialog", u"dd MMM yyyy", None))
        self.label_32.setText(QCoreApplication.translate("NewReservationDialog", u"Room type", None))
        self.label_35.setText(QCoreApplication.translate("NewReservationDialog", u"Available room", None))
        self.label_40.setText(QCoreApplication.translate("NewReservationDialog", u"Adults", None))
        self.label_43.setText(QCoreApplication.translate("NewReservationDialog", u"Children", None))
        self.label_50.setText(QCoreApplication.translate("NewReservationDialog", u"NOTES", None))
        self.notesInput.setPlaceholderText(QCoreApplication.translate("NewReservationDialog", u"Special requests, late arrival...", None))
        self.label_52.setText(QCoreApplication.translate("NewReservationDialog", u"FACE RECOGNITION", None))
        self.faceBadge.setText(QCoreApplication.translate("NewReservationDialog", u"\u25cf  Missing", None))
        self.faceHint.setText(QCoreApplication.translate("NewReservationDialog", u"For a phone booking, the face can be captured on arrival instead.", None))
        self.captureBtn.setText(QCoreApplication.translate("NewReservationDialog", u"  Capture with camera", None))
        self.importBtn.setText(QCoreApplication.translate("NewReservationDialog", u"Import a photo", None))
        self.photoLabel.setText("")
        self.consentCheck.setText(QCoreApplication.translate("NewReservationDialog", u"The guest agrees to store their face.", None))
        self.idCheck.setText(QCoreApplication.translate("NewReservationDialog", u"I checked the guest's ID card.", None))
        self.summaryLabel.setText(QCoreApplication.translate("NewReservationDialog", u"Choose dates and a room", None))
        self.totalLabel.setText(QCoreApplication.translate("NewReservationDialog", u"0 TND", None))
        self.availabilityLabel.setText("")
        self.errorLabel.setText("")
        self.cancelBtn.setText(QCoreApplication.translate("NewReservationDialog", u"Cancel", None))
        self.createBtn.setText(QCoreApplication.translate("NewReservationDialog", u"Create reservation", None))
    # retranslateUi

