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
    QPushButton, QScrollArea, QSizePolicy, QStackedWidget,
    QVBoxLayout, QWidget)

from UI.components.Custom_Buttons import HoverCollapsedButton
from UI.components.Custom_Widget_Background import CustomCaptureVideoFrameBackground
from . import CheckInPage_Resources_rc

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(1243, 687)
        self.horizontalLayout_9 = QHBoxLayout(Form)
        self.horizontalLayout_9.setObjectName(u"horizontalLayout_9")
        self.horizontalLayout_9.setContentsMargins(-1, -1, -1, 5)
        self.widget = QWidget(Form)
        self.widget.setObjectName(u"widget")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.widget.sizePolicy().hasHeightForWidth())
        self.widget.setSizePolicy(sizePolicy)
        self.widget.setMinimumSize(QSize(1225, 0))
        self.horizontalLayout_40 = QHBoxLayout(self.widget)
        self.horizontalLayout_40.setSpacing(0)
        self.horizontalLayout_40.setObjectName(u"horizontalLayout_40")
        self.horizontalLayout_40.setContentsMargins(0, 0, 0, 0)
        self.block1 = QWidget(self.widget)
        self.block1.setObjectName(u"block1")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.block1.sizePolicy().hasHeightForWidth())
        self.block1.setSizePolicy(sizePolicy1)
        self.verticalLayout_38 = QVBoxLayout(self.block1)
        self.verticalLayout_38.setSpacing(0)
        self.verticalLayout_38.setObjectName(u"verticalLayout_38")
        self.verticalLayout_38.setContentsMargins(-1, 0, 0, 0)
        self.searchClientCameraBox = QFrame(self.block1)
        self.searchClientCameraBox.setObjectName(u"searchClientCameraBox")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.searchClientCameraBox.sizePolicy().hasHeightForWidth())
        self.searchClientCameraBox.setSizePolicy(sizePolicy2)
        self.searchClientCameraBox.setMinimumSize(QSize(782, 450))
        self.searchClientCameraBox.setMaximumSize(QSize(999999, 16777215))
        self.searchClientCameraBox.setStyleSheet(u"QFrame#searchClientCameraBox {\n"
"    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,\n"
"        stop:0 #17174A,\n"
"        stop:0.5 #11113A,\n"
"        stop:1 #0C0C2C);\n"
"    border: 1px solid #332E75;\n"
"    border-radius: 14px;\n"
"}\n"
"\n"
"QFrame#searchClientCameraBox * {\n"
"	background-color:transparent;\n"
"}")
        self.searchClientCameraBox.setFrameShape(QFrame.Shape.StyledPanel)
        self.searchClientCameraBox.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_16 = QVBoxLayout(self.searchClientCameraBox)
        self.verticalLayout_16.setSpacing(0)
        self.verticalLayout_16.setObjectName(u"verticalLayout_16")
        self.verticalLayout_16.setContentsMargins(0, 0, 0, 0)
        self.header_recentActivity_3 = QWidget(self.searchClientCameraBox)
        self.header_recentActivity_3.setObjectName(u"header_recentActivity_3")
        self.header_recentActivity_3.setStyleSheet(u"")
        self.horizontalLayout_13 = QHBoxLayout(self.header_recentActivity_3)
        self.horizontalLayout_13.setObjectName(u"horizontalLayout_13")
        self.horizontalLayout_13.setContentsMargins(-1, -1, -1, 0)
        self.widget_16 = QWidget(self.header_recentActivity_3)
        self.widget_16.setObjectName(u"widget_16")
        self.widget_16.setMinimumSize(QSize(0, 0))
        self.horizontalLayout_14 = QHBoxLayout(self.widget_16)
        self.horizontalLayout_14.setSpacing(10)
        self.horizontalLayout_14.setObjectName(u"horizontalLayout_14")
        self.horizontalLayout_14.setContentsMargins(10, 10, 10, 5)
        self.label_17 = QLabel(self.widget_16)
        self.label_17.setObjectName(u"label_17")
        self.label_17.setMinimumSize(QSize(30, 30))
        self.label_17.setMaximumSize(QSize(30, 30))
        self.label_17.setPixmap(QPixmap(u":/Images/Images/face_recognition2_icon.png"))
        self.label_17.setScaledContents(True)

        self.horizontalLayout_14.addWidget(self.label_17)

        self.widget_17 = QWidget(self.widget_16)
        self.widget_17.setObjectName(u"widget_17")
        self.verticalLayout_18 = QVBoxLayout(self.widget_17)
        self.verticalLayout_18.setSpacing(2)
        self.verticalLayout_18.setObjectName(u"verticalLayout_18")
        self.verticalLayout_18.setContentsMargins(0, 0, 0, 0)
        self.searchClientTitle = QLabel(self.widget_17)
        self.searchClientTitle.setObjectName(u"searchClientTitle")
        self.searchClientTitle.setStyleSheet(u"#searchClientTitle{\n"
"	font: 600 14pt \"Inter 18pt 18pt SemiBold\";\n"
"}")

        self.verticalLayout_18.addWidget(self.searchClientTitle)

        self.searchClientDescription = QLabel(self.widget_17)
        self.searchClientDescription.setObjectName(u"searchClientDescription")
        self.searchClientDescription.setStyleSheet(u"#searchClientDescription{\n"
"	font: 9pt \"Inter 24pt\";\n"
"	color : #B0B0BE;\n"
"}")

        self.verticalLayout_18.addWidget(self.searchClientDescription)


        self.horizontalLayout_14.addWidget(self.widget_17, 0, Qt.AlignmentFlag.AlignLeft)


        self.horizontalLayout_13.addWidget(self.widget_16)

        self.widget_20 = QWidget(self.header_recentActivity_3)
        self.widget_20.setObjectName(u"widget_20")
        self.horizontalLayout_17 = QHBoxLayout(self.widget_20)
        self.horizontalLayout_17.setSpacing(9)
        self.horizontalLayout_17.setObjectName(u"horizontalLayout_17")
        self.stackedCameraStatus = QStackedWidget(self.widget_20)
        self.stackedCameraStatus.setObjectName(u"stackedCameraStatus")
        self.cameraOnPage = QWidget()
        self.cameraOnPage.setObjectName(u"cameraOnPage")
        self.horizontalLayout_11 = QHBoxLayout(self.cameraOnPage)
        self.horizontalLayout_11.setObjectName(u"horizontalLayout_11")
        self.horizontalLayout_11.setContentsMargins(0, 0, 0, 0)
        self.pushButton_5 = QPushButton(self.cameraOnPage)
        self.pushButton_5.setObjectName(u"pushButton_5")
        self.pushButton_5.setMaximumSize(QSize(60, 16777215))
        self.pushButton_5.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.pushButton_5.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.pushButton_5.setStyleSheet(u"	background-color: rgba(0, 230, 130, 30);\n"
"    border: 1px solid #0F6B50;\n"
"    border-radius: 10px;\n"
"    color: #2EF29A;\n"
"    font-weight: bold;\n"
"	font-size : 10px;\n"
"	padding : 5px 8px")
        icon = QIcon()
        icon.addFile(u":/Images/Images/record_dot_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton_5.setIcon(icon)

        self.horizontalLayout_11.addWidget(self.pushButton_5)

        self.stackedCameraStatus.addWidget(self.cameraOnPage)
        self.cameraOffPage = QWidget()
        self.cameraOffPage.setObjectName(u"cameraOffPage")
        self.horizontalLayout_12 = QHBoxLayout(self.cameraOffPage)
        self.horizontalLayout_12.setObjectName(u"horizontalLayout_12")
        self.horizontalLayout_12.setContentsMargins(0, 0, 0, 0)
        self.pushButton_16 = QPushButton(self.cameraOffPage)
        self.pushButton_16.setObjectName(u"pushButton_16")
        self.pushButton_16.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.pushButton_16.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.pushButton_16.setStyleSheet(u"	background-color: #6b1624;\n"
"    border: 1px solid #6b1624;\n"
"    border-radius: 10px;\n"
"    color: #fff;\n"
"    font-weight: 500;\n"
"	font-size : 11px;\n"
"	padding : 5px 8px")
        icon1 = QIcon()
        icon1.addFile(u":/Images/Images/dotRed_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton_16.setIcon(icon1)

        self.horizontalLayout_12.addWidget(self.pushButton_16)

        self.stackedCameraStatus.addWidget(self.cameraOffPage)

        self.horizontalLayout_17.addWidget(self.stackedCameraStatus)

        self.uploadFileButton = HoverCollapsedButton(self.widget_20)
        self.uploadFileButton.setObjectName(u"uploadFileButton")
        self.uploadFileButton.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.uploadFileButton.setStyleSheet(u"QPushButton {\n"
"    background-color: qradialgradient(cx:0.6, cy:0, radius:1.2, fx:0.6, fy:0,\n"
"        stop:0 #3010AF, stop:0.35 #3410B9, stop:0.7 #380DCD, stop:1 #3D0BE2);\n"
"    border: 1px solid #6A3CE6;\n"
"    border-radius: 15px;\n"
"   height: 32px;\n"
"    color: white;\n"
"    font-size: 14px;\n"
"	padding :  0 5px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    border-color: #9775EA;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #3010AF;\n"
"}\n"
"")
        icon2 = QIcon()
        icon2.addFile(u":/Images/Images/upload2_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.uploadFileButton.setIcon(icon2)

        self.horizontalLayout_17.addWidget(self.uploadFileButton)

        self.pushButton_6 = QPushButton(self.widget_20)
        self.pushButton_6.setObjectName(u"pushButton_6")
        self.pushButton_6.setStyleSheet(u"background-color :#22216e;\n"
"padding : 8px;\n"
"border-radius : 15px")
        icon3 = QIcon()
        icon3.addFile(u":/Images/Images/settings_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton_6.setIcon(icon3)

        self.horizontalLayout_17.addWidget(self.pushButton_6)


        self.horizontalLayout_13.addWidget(self.widget_20, 0, Qt.AlignmentFlag.AlignRight)


        self.verticalLayout_16.addWidget(self.header_recentActivity_3, 0, Qt.AlignmentFlag.AlignTop)

        self.content_3 = QWidget(self.searchClientCameraBox)
        self.content_3.setObjectName(u"content_3")
        sizePolicy2.setHeightForWidth(self.content_3.sizePolicy().hasHeightForWidth())
        self.content_3.setSizePolicy(sizePolicy2)
        self.content_3.setMinimumSize(QSize(813, 357))
        self.content_3.setStyleSheet(u"")
        self.horizontalLayout_18 = QHBoxLayout(self.content_3)
        self.horizontalLayout_18.setSpacing(10)
        self.horizontalLayout_18.setObjectName(u"horizontalLayout_18")
        self.horizontalLayout_18.setContentsMargins(-1, 0, 9, -1)
        self.stackedImageDetection = QStackedWidget(self.content_3)
        self.stackedImageDetection.setObjectName(u"stackedImageDetection")
        sizePolicy1.setHeightForWidth(self.stackedImageDetection.sizePolicy().hasHeightForWidth())
        self.stackedImageDetection.setSizePolicy(sizePolicy1)
        self.ImageInsertedPage = QWidget()
        self.ImageInsertedPage.setObjectName(u"ImageInsertedPage")
        self.verticalLayout_8 = QVBoxLayout(self.ImageInsertedPage)
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.camera_frame = CustomCaptureVideoFrameBackground(self.ImageInsertedPage)
        self.camera_frame.setObjectName(u"camera_frame")
        sizePolicy.setHeightForWidth(self.camera_frame.sizePolicy().hasHeightForWidth())
        self.camera_frame.setSizePolicy(sizePolicy)
        self.camera_frame.setMinimumSize(QSize(450, 350))
        self.camera_frame.setStyleSheet(u"#camera_frame{\n"
"	margin-right : 20px;\n"
"\n"
"}")
        self.horizontalLayout_20 = QHBoxLayout(self.camera_frame)
        self.horizontalLayout_20.setObjectName(u"horizontalLayout_20")
        self.stackedStatusBadge = QStackedWidget(self.camera_frame)
        self.stackedStatusBadge.setObjectName(u"stackedStatusBadge")
        self.stackedStatusBadge.setMinimumSize(QSize(160, 50))
        self.stackedStatusBadge.setMaximumSize(QSize(200, 100))
        self.detectedPage = QWidget()
        self.detectedPage.setObjectName(u"detectedPage")
        self.horizontalLayout = QHBoxLayout(self.detectedPage)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.faceStatusBadge_detected = QPushButton(self.detectedPage)
        self.faceStatusBadge_detected.setObjectName(u"faceStatusBadge_detected")
        self.faceStatusBadge_detected.setStyleSheet(u"background-color : rgba(3, 40, 44, 150);\n"
"padding : 6px 10px;\n"
"border-radius : 16px;\n"
"font: 600 9pt \"Inter 18pt\";")
        icon4 = QIcon()
        icon4.addFile(u":/Images/Images/check2_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.faceStatusBadge_detected.setIcon(icon4)
        self.faceStatusBadge_detected.setIconSize(QSize(20, 20))

        self.horizontalLayout.addWidget(self.faceStatusBadge_detected)

        self.stackedStatusBadge.addWidget(self.detectedPage)
        self.noDetectedPage = QWidget()
        self.noDetectedPage.setObjectName(u"noDetectedPage")
        self.verticalLayout_7 = QVBoxLayout(self.noDetectedPage)
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.faceStatusBadge_NoDetected = QPushButton(self.noDetectedPage)
        self.faceStatusBadge_NoDetected.setObjectName(u"faceStatusBadge_NoDetected")
        self.faceStatusBadge_NoDetected.setMinimumSize(QSize(150, 0))
        self.faceStatusBadge_NoDetected.setMaximumSize(QSize(140, 16777215))
        self.faceStatusBadge_NoDetected.setStyleSheet(u"background-color : rgba(244, 67, 54, 150);\n"
"padding : 6px 10px;\n"
"border-radius : 16px;\n"
"font: 600 9pt \"Inter 18pt\";")
        icon5 = QIcon()
        icon5.addFile(u":/Images/Images/xCircle_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.faceStatusBadge_NoDetected.setIcon(icon5)
        self.faceStatusBadge_NoDetected.setIconSize(QSize(20, 20))

        self.verticalLayout_7.addWidget(self.faceStatusBadge_NoDetected)

        self.stackedStatusBadge.addWidget(self.noDetectedPage)

        self.horizontalLayout_20.addWidget(self.stackedStatusBadge, 0, Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)

        self.closeCamBtn = HoverCollapsedButton(self.camera_frame)
        self.closeCamBtn.setObjectName(u"closeCamBtn")
        self.closeCamBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.closeCamBtn.setStyleSheet(u"QPushButton {\n"
"    background-color: qradialgradient(cx:0.6, cy:0, radius:1.2, fx:0.6, fy:0,\n"
"        stop:0 #3010AF, stop:0.35 #3410B9, stop:0.7 #380DCD, stop:1 #3D0BE2);\n"
"    border: 1px solid #6A3CE6;\n"
"    border-radius: 15px;\n"
"   height: 32px;\n"
"    color: white;\n"
"    font-size: 14px;\n"
"	padding :  0 5px;\n"
"margin-right:10px;\n"
"margin-top:10px\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    border-color: #9775EA;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #3010AF;\n"
"}\n"
"")
        icon6 = QIcon()
        icon6.addFile(u":/Images/Images/noCamera_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.closeCamBtn.setIcon(icon6)
        self.closeCamBtn.setIconSize(QSize(18, 18))

        self.horizontalLayout_20.addWidget(self.closeCamBtn, 0, Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTop)


        self.verticalLayout_8.addWidget(self.camera_frame)

        self.stackedImageDetection.addWidget(self.ImageInsertedPage)
        self.NoImageInsertedPage = QWidget()
        self.NoImageInsertedPage.setObjectName(u"NoImageInsertedPage")
        self.horizontalLayout_8 = QHBoxLayout(self.NoImageInsertedPage)
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.horizontalLayout_8.setContentsMargins(15, -1, -1, -1)
        self.noImageDetectedFrame = QWidget(self.NoImageInsertedPage)
        self.noImageDetectedFrame.setObjectName(u"noImageDetectedFrame")
        self.noImageDetectedFrame.setStyleSheet(u"#noImageDetectedFrame{\n"
"	background-color: #151724;\n"
"    border-radius: 15px;\n"
"    border: 1px solid #332E75;\n"
"}")
        self.verticalLayout_14 = QVBoxLayout(self.noImageDetectedFrame)
        self.verticalLayout_14.setObjectName(u"verticalLayout_14")
        self.verticalLayout_14.setContentsMargins(-1, 25, -1, -1)
        self.widget_4 = QWidget(self.noImageDetectedFrame)
        self.widget_4.setObjectName(u"widget_4")
        self.verticalLayout_9 = QVBoxLayout(self.widget_4)
        self.verticalLayout_9.setSpacing(10)
        self.verticalLayout_9.setObjectName(u"verticalLayout_9")
        self.label_3 = QLabel(self.widget_4)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setMinimumSize(QSize(70, 80))
        self.label_3.setMaximumSize(QSize(70, 80))
        self.label_3.setPixmap(QPixmap(u":/Images/Images/camera_off_icon.png"))
        self.label_3.setScaledContents(True)

        self.verticalLayout_9.addWidget(self.label_3, 0, Qt.AlignmentFlag.AlignHCenter)

        self.widget_5 = QWidget(self.widget_4)
        self.widget_5.setObjectName(u"widget_5")
        self.verticalLayout_10 = QVBoxLayout(self.widget_5)
        self.verticalLayout_10.setSpacing(4)
        self.verticalLayout_10.setObjectName(u"verticalLayout_10")
        self.verticalLayout_10.setContentsMargins(-1, 0, -1, -1)
        self.label_4 = QLabel(self.widget_5)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setStyleSheet(u"font: 800 19pt \"Inter 24pt 24pt ExtraBold\";")

        self.verticalLayout_10.addWidget(self.label_4, 0, Qt.AlignmentFlag.AlignHCenter)

        self.label_5 = QLabel(self.widget_5)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setMinimumSize(QSize(280, 0))
        self.label_5.setMaximumSize(QSize(280, 16777215))
        self.label_5.setStyleSheet(u"qproperty-alignment: AlignCenter;\n"
"color :#a2aaca;\n"
"font-size : 13px;\n"
"font-weight : 600")
        self.label_5.setWordWrap(True)

        self.verticalLayout_10.addWidget(self.label_5)


        self.verticalLayout_9.addWidget(self.widget_5)

        self.turnOnCameraBtn = QPushButton(self.widget_4)
        self.turnOnCameraBtn.setObjectName(u"turnOnCameraBtn")
        self.turnOnCameraBtn.setMinimumSize(QSize(170, 40))
        self.turnOnCameraBtn.setMaximumSize(QSize(275, 16777215))
        self.turnOnCameraBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.turnOnCameraBtn.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.turnOnCameraBtn.setStyleSheet(u"	background-color: qlineargradient(x1:0, y1:0, x2:1, y2:1,\n"
"                                      stop:0    #8C5CFA,\n"
"                                      stop:0.15 #8553FB,\n"
"                                      stop:0.30 #7144F8,\n"
"                                      stop:0.45 #4F2DD8,\n"
"                                      stop:0.58 #3E22B8,\n"
"                                      stop:0.70 #4C2BD3,\n"
"                                      stop:0.85 #6B3CF6,\n"
"                                      stop:1    #8049FE);\n"
"    border: 1px solid #7A52F0;\n"
"    border-radius: 15px; \n"
"    color: #E2DEF4;\n"
"	font: 500 10pt \"Inter 18pt\";\n"
"	padding : 5px 10px;\n"
"\n"
"")
        icon7 = QIcon()
        icon7.addFile(u":/Images/Images/photoCamera2_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.turnOnCameraBtn.setIcon(icon7)
        self.turnOnCameraBtn.setIconSize(QSize(20, 20))

        self.verticalLayout_9.addWidget(self.turnOnCameraBtn, 0, Qt.AlignmentFlag.AlignHCenter)


        self.verticalLayout_14.addWidget(self.widget_4, 0, Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignVCenter)


        self.horizontalLayout_8.addWidget(self.noImageDetectedFrame)

        self.stackedImageDetection.addWidget(self.NoImageInsertedPage)

        self.horizontalLayout_18.addWidget(self.stackedImageDetection)

        self.detectedFacesCard_2 = QFrame(self.content_3)
        self.detectedFacesCard_2.setObjectName(u"detectedFacesCard_2")
        sizePolicy2.setHeightForWidth(self.detectedFacesCard_2.sizePolicy().hasHeightForWidth())
        self.detectedFacesCard_2.setSizePolicy(sizePolicy2)
        self.detectedFacesCard_2.setMinimumSize(QSize(312, 0))
        self.detectedFacesCard_2.setMaximumSize(QSize(312, 16777215))
        self.detectedFacesCard_2.setStyleSheet(u"QFrame#detectedFacesCard_2 {\n"
"    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,\n"
"        stop:0 #17174A,\n"
"        stop:0.5 #11113A,\n"
"        stop:1 #0C0C2C);\n"
"    border: 1px solid #332E75;\n"
"    border-radius: 14px;\n"
"\n"
"}\n"
"\n"
"QFrame#detectedFacesCard * {\n"
"	background-color:transparent;\n"
"}")
        self.detectedFacesCard_2.setFrameShape(QFrame.Shape.StyledPanel)
        self.detectedFacesCard_2.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_29 = QVBoxLayout(self.detectedFacesCard_2)
        self.verticalLayout_29.setObjectName(u"verticalLayout_29")
        self.verticalLayout_29.setContentsMargins(0, -1, 0, 0)
        self.header_recentActivity_6 = QWidget(self.detectedFacesCard_2)
        self.header_recentActivity_6.setObjectName(u"header_recentActivity_6")
        self.header_recentActivity_6.setStyleSheet(u"")
        self.horizontalLayout_39 = QHBoxLayout(self.header_recentActivity_6)
        self.horizontalLayout_39.setObjectName(u"horizontalLayout_39")
        self.horizontalLayout_39.setContentsMargins(-1, 5, -1, 9)
        self.widget_37 = QWidget(self.header_recentActivity_6)
        self.widget_37.setObjectName(u"widget_37")
        self.horizontalLayout_45 = QHBoxLayout(self.widget_37)
        self.horizontalLayout_45.setSpacing(15)
        self.horizontalLayout_45.setObjectName(u"horizontalLayout_45")
        self.horizontalLayout_45.setContentsMargins(-1, 0, -1, 0)
        self.label_71 = QLabel(self.widget_37)
        self.label_71.setObjectName(u"label_71")
        self.label_71.setMaximumSize(QSize(30, 30))
        self.label_71.setPixmap(QPixmap(u":/Images/Images/users3_icon.png"))
        self.label_71.setScaledContents(True)

        self.horizontalLayout_45.addWidget(self.label_71)

        self.label_72 = QLabel(self.widget_37)
        self.label_72.setObjectName(u"label_72")
        self.label_72.setStyleSheet(u"font-size : 16px")

        self.horizontalLayout_45.addWidget(self.label_72)


        self.horizontalLayout_39.addWidget(self.widget_37, 0, Qt.AlignmentFlag.AlignLeft)

        self.facesNumber_2 = QPushButton(self.header_recentActivity_6)
        self.facesNumber_2.setObjectName(u"facesNumber_2")
        self.facesNumber_2.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.facesNumber_2.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.facesNumber_2.setStyleSheet(u"	background-color: #34188a;\n"
"    border: 1px solid rgba(233, 222, 107, 50);\n"
"    border-radius: 10px;\n"
"    color: #fff;\n"
"	font: 500 10pt \"Inter 18pt\";\n"
"	padding : 3px 5px\n"
"")
        icon8 = QIcon()
        icon8.addFile(u":/Images/Images/group_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.facesNumber_2.setIcon(icon8)
        self.facesNumber_2.setIconSize(QSize(20, 20))

        self.horizontalLayout_39.addWidget(self.facesNumber_2, 0, Qt.AlignmentFlag.AlignRight)


        self.verticalLayout_29.addWidget(self.header_recentActivity_6, 0, Qt.AlignmentFlag.AlignTop)

        self.stackedDetectedFacesList_2 = QStackedWidget(self.detectedFacesCard_2)
        self.stackedDetectedFacesList_2.setObjectName(u"stackedDetectedFacesList_2")
        self.detectedListPage_2 = QWidget()
        self.detectedListPage_2.setObjectName(u"detectedListPage_2")
        self.horizontalLayout_15 = QHBoxLayout(self.detectedListPage_2)
        self.horizontalLayout_15.setObjectName(u"horizontalLayout_15")
        self.horizontalLayout_15.setContentsMargins(0, -1, 0, -1)
        self.widget_8 = QWidget(self.detectedListPage_2)
        self.widget_8.setObjectName(u"widget_8")
        self.horizontalLayout_16 = QHBoxLayout(self.widget_8)
        self.horizontalLayout_16.setSpacing(0)
        self.horizontalLayout_16.setObjectName(u"horizontalLayout_16")
        self.horizontalLayout_16.setContentsMargins(0, 0, 0, 0)
        self.scrollArea_2 = QScrollArea(self.widget_8)
        self.scrollArea_2.setObjectName(u"scrollArea_2")
        self.scrollArea_2.setMaximumSize(QSize(16777215, 99999))
        self.scrollArea_2.setStyleSheet(u"border:none")
        self.scrollArea_2.setWidgetResizable(True)
        self.detectedFaces_scrollArea_4 = QWidget()
        self.detectedFaces_scrollArea_4.setObjectName(u"detectedFaces_scrollArea_4")
        self.verticalLayout_35 = QVBoxLayout(self.detectedFaces_scrollArea_4)
        self.verticalLayout_35.setObjectName(u"verticalLayout_35")
        self.detectedFaces_layout_4 = QVBoxLayout()
        self.detectedFaces_layout_4.setSpacing(3)
        self.detectedFaces_layout_4.setObjectName(u"detectedFaces_layout_4")

        self.verticalLayout_35.addLayout(self.detectedFaces_layout_4)

        self.pushButton_2 = QPushButton(self.detectedFaces_scrollArea_4)
        self.pushButton_2.setObjectName(u"pushButton_2")
        self.pushButton_2.setMinimumSize(QSize(0, 40))
        self.pushButton_2.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.pushButton_2.setStyleSheet(u"font-size:13px;\n"
"font-weight:600;\n"
"background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,\n"
"                                      stop:0   #1D234A,\n"
"                                      stop:0.5 #191E41,\n"
"                                      stop:1   #131736);\n"
"border: 1px solid #242A56;\n"
"border-radius: 14px;")
        icon9 = QIcon()
        icon9.addFile(u":/Images/Images/add_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton_2.setIcon(icon9)
        self.pushButton_2.setIconSize(QSize(20, 20))

        self.verticalLayout_35.addWidget(self.pushButton_2, 0, Qt.AlignmentFlag.AlignBottom)

        self.scrollArea_2.setWidget(self.detectedFaces_scrollArea_4)

        self.horizontalLayout_16.addWidget(self.scrollArea_2)


        self.horizontalLayout_15.addWidget(self.widget_8)

        self.stackedDetectedFacesList_2.addWidget(self.detectedListPage_2)
        self.detectedEmptyListPage_2 = QWidget()
        self.detectedEmptyListPage_2.setObjectName(u"detectedEmptyListPage_2")
        self.horizontalLayout_19 = QHBoxLayout(self.detectedEmptyListPage_2)
        self.horizontalLayout_19.setObjectName(u"horizontalLayout_19")
        self.content_10 = QWidget(self.detectedEmptyListPage_2)
        self.content_10.setObjectName(u"content_10")
        self.verticalLayout_37 = QVBoxLayout(self.content_10)
        self.verticalLayout_37.setSpacing(2)
        self.verticalLayout_37.setObjectName(u"verticalLayout_37")
        self.label_15 = QLabel(self.content_10)
        self.label_15.setObjectName(u"label_15")
        self.label_15.setMaximumSize(QSize(86, 60))
        self.label_15.setPixmap(QPixmap(u":/Images/Images/usersGroup_icon.png"))
        self.label_15.setScaledContents(True)

        self.verticalLayout_37.addWidget(self.label_15, 0, Qt.AlignmentFlag.AlignHCenter)

        self.label_16 = QLabel(self.content_10)
        self.label_16.setObjectName(u"label_16")
        self.label_16.setStyleSheet(u"font: 14pt \"Inter 18pt\";\n"
"margin-top:5px")

        self.verticalLayout_37.addWidget(self.label_16, 0, Qt.AlignmentFlag.AlignHCenter)

        self.label_18 = QLabel(self.content_10)
        self.label_18.setObjectName(u"label_18")
        self.label_18.setMinimumSize(QSize(233, 0))
        self.label_18.setMaximumSize(QSize(260, 16777215))
        self.label_18.setStyleSheet(u"qproperty-alignment: AlignCenter;\n"
"font-weight : 500;\n"
"color : #a2abef;\n"
"font-size : 15px")
        self.label_18.setWordWrap(True)

        self.verticalLayout_37.addWidget(self.label_18, 0, Qt.AlignmentFlag.AlignHCenter)


        self.horizontalLayout_19.addWidget(self.content_10, 0, Qt.AlignmentFlag.AlignVCenter)

        self.stackedDetectedFacesList_2.addWidget(self.detectedEmptyListPage_2)

        self.verticalLayout_29.addWidget(self.stackedDetectedFacesList_2)


        self.horizontalLayout_18.addWidget(self.detectedFacesCard_2)


        self.verticalLayout_16.addWidget(self.content_3)


        self.verticalLayout_38.addWidget(self.searchClientCameraBox)

        self.widget_34 = QWidget(self.block1)
        self.widget_34.setObjectName(u"widget_34")
        sizePolicy3 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Expanding)
        sizePolicy3.setHorizontalStretch(0)
        sizePolicy3.setVerticalStretch(0)
        sizePolicy3.setHeightForWidth(self.widget_34.sizePolicy().hasHeightForWidth())
        self.widget_34.setSizePolicy(sizePolicy3)
        self.horizontalLayout_2 = QHBoxLayout(self.widget_34)
        self.horizontalLayout_2.setSpacing(10)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(0, -1, 0, 3)
        self.guestInfo_2 = QFrame(self.widget_34)
        self.guestInfo_2.setObjectName(u"guestInfo_2")
        sizePolicy.setHeightForWidth(self.guestInfo_2.sizePolicy().hasHeightForWidth())
        self.guestInfo_2.setSizePolicy(sizePolicy)
        self.guestInfo_2.setMinimumSize(QSize(0, 0))
        self.guestInfo_2.setMaximumSize(QSize(900000, 999999))
        self.guestInfo_2.setStyleSheet(u"QFrame#guestInfo_2 {\n"
"    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,\n"
"        stop:0 #17174A,\n"
"        stop:0.5 #11113A,\n"
"        stop:1 #0C0C2C);\n"
"    border: 1px solid #332E75;\n"
"    border-radius: 14px;\n"
"}\n"
"\n"
"QFrame#guestInfo_2 * {\n"
"	background-color:transparent;\n"
"}")
        self.guestInfo_2.setFrameShape(QFrame.Shape.StyledPanel)
        self.guestInfo_2.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_23 = QVBoxLayout(self.guestInfo_2)
        self.verticalLayout_23.setSpacing(0)
        self.verticalLayout_23.setObjectName(u"verticalLayout_23")
        self.verticalLayout_23.setContentsMargins(0, 0, 0, 0)
        self.guestInfoHeader_2 = QWidget(self.guestInfo_2)
        self.guestInfoHeader_2.setObjectName(u"guestInfoHeader_2")
        self.guestInfoHeader_2.setStyleSheet(u"#guestInfoHeader{\n"
"	border-bottom : 1px solid rgba(58, 52, 103,80);\n"
"}")
        self.horizontalLayout_36 = QHBoxLayout(self.guestInfoHeader_2)
        self.horizontalLayout_36.setSpacing(0)
        self.horizontalLayout_36.setObjectName(u"horizontalLayout_36")
        self.horizontalLayout_36.setContentsMargins(9, 0, 12, 0)
        self.widget_26 = QWidget(self.guestInfoHeader_2)
        self.widget_26.setObjectName(u"widget_26")
        self.horizontalLayout_37 = QHBoxLayout(self.widget_26)
        self.horizontalLayout_37.setSpacing(13)
        self.horizontalLayout_37.setObjectName(u"horizontalLayout_37")
        self.label_26 = QLabel(self.widget_26)
        self.label_26.setObjectName(u"label_26")
        self.label_26.setMaximumSize(QSize(30, 30))
        self.label_26.setPixmap(QPixmap(u":/Images/Images/group_icon.png"))
        self.label_26.setScaledContents(True)

        self.horizontalLayout_37.addWidget(self.label_26)

        self.widget_14 = QWidget(self.widget_26)
        self.widget_14.setObjectName(u"widget_14")
        self.verticalLayout_2 = QVBoxLayout(self.widget_14)
        self.verticalLayout_2.setSpacing(2)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.label_30 = QLabel(self.widget_14)
        self.label_30.setObjectName(u"label_30")
        self.label_30.setStyleSheet(u"font-size : 14px;\n"
"font-weight : 600;")

        self.verticalLayout_2.addWidget(self.label_30)

        self.label_22 = QLabel(self.widget_14)
        self.label_22.setObjectName(u"label_22")
        self.label_22.setStyleSheet(u"color : #a2abef;\n"
"font-size:10px;")

        self.verticalLayout_2.addWidget(self.label_22)


        self.horizontalLayout_37.addWidget(self.widget_14)


        self.horizontalLayout_36.addWidget(self.widget_26, 0, Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.pushButton_13 = QPushButton(self.guestInfoHeader_2)
        self.pushButton_13.setObjectName(u"pushButton_13")
        self.pushButton_13.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.pushButton_13.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.pushButton_13.setStyleSheet(u"QPushButton {\n"
"    background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0,\n"
"        stop:0 #241A72,\n"
"        stop:0.5 #2E1797,\n"
"        stop:1 #2A1C86);\n"
"    border: 1px solid #3D2BA8;\n"
"    border-radius: 13px;\n"
"    color: #dccef9;\n"
"    font-size: 14px;\n"
"    padding: 5px 12px;\n"
"	font-weight: 500;\n"
"	font-size : 12px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0,\n"
"        stop:0 #2E2290,\n"
"        stop:0.5 #3B20BA,\n"
"        stop:1 #3525A6);\n"
"    border: 1px solid #5A45D6;\n"
"}")
        icon10 = QIcon()
        icon10.addFile(u":/Images/Images/rightArrow_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton_13.setIcon(icon10)
        self.pushButton_13.setIconSize(QSize(12, 12))

        self.horizontalLayout_36.addWidget(self.pushButton_13, 0, Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)


        self.verticalLayout_23.addWidget(self.guestInfoHeader_2, 0, Qt.AlignmentFlag.AlignTop)

        self.stackedGuestInfo_2 = QStackedWidget(self.guestInfo_2)
        self.stackedGuestInfo_2.setObjectName(u"stackedGuestInfo_2")
        sizePolicy3.setHeightForWidth(self.stackedGuestInfo_2.sizePolicy().hasHeightForWidth())
        self.stackedGuestInfo_2.setSizePolicy(sizePolicy3)
        self.guestInfoShowPage_2 = QWidget()
        self.guestInfoShowPage_2.setObjectName(u"guestInfoShowPage_2")
        sizePolicy2.setHeightForWidth(self.guestInfoShowPage_2.sizePolicy().hasHeightForWidth())
        self.guestInfoShowPage_2.setSizePolicy(sizePolicy2)
        self.verticalLayout_11 = QVBoxLayout(self.guestInfoShowPage_2)
        self.verticalLayout_11.setObjectName(u"verticalLayout_11")
        self.verticalLayout_11.setContentsMargins(-1, 0, -1, 3)
        self.content_8 = QWidget(self.guestInfoShowPage_2)
        self.content_8.setObjectName(u"content_8")
        sizePolicy3.setHeightForWidth(self.content_8.sizePolicy().hasHeightForWidth())
        self.content_8.setSizePolicy(sizePolicy3)
        self.content_8.setMaximumSize(QSize(16777215, 99999))
        self.content_8.setStyleSheet(u"")
        self.horizontalLayout_3 = QHBoxLayout(self.content_8)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.horizontalLayout_3.setContentsMargins(-1, 0, -1, 0)
        self.avatarSelectedGuest = QLabel(self.content_8)
        self.avatarSelectedGuest.setObjectName(u"avatarSelectedGuest")
        self.avatarSelectedGuest.setMinimumSize(QSize(100, 100))
        self.avatarSelectedGuest.setMaximumSize(QSize(100, 100))
        self.avatarSelectedGuest.setStyleSheet(u"QLabel#avatrGuest {\n"
"    background: transparent;\n"
"    border: 3px solid #2EF2B0;\n"
"    border-radius: 50px;\n"
"}")
        self.avatarSelectedGuest.setScaledContents(True)

        self.horizontalLayout_3.addWidget(self.avatarSelectedGuest, 0, Qt.AlignmentFlag.AlignVCenter)

        self.scrollArea = QScrollArea(self.content_8)
        self.scrollArea.setObjectName(u"scrollArea")
        sizePolicy4 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Ignored)
        sizePolicy4.setHorizontalStretch(0)
        sizePolicy4.setVerticalStretch(0)
        sizePolicy4.setHeightForWidth(self.scrollArea.sizePolicy().hasHeightForWidth())
        self.scrollArea.setSizePolicy(sizePolicy4)
        self.scrollArea.setStyleSheet(u"border : none")
        self.scrollArea.setWidgetResizable(True)
        self.scrollAreaWidgetContents_2 = QWidget()
        self.scrollAreaWidgetContents_2.setObjectName(u"scrollAreaWidgetContents_2")
        self.scrollAreaWidgetContents_2.setMinimumSize(QSize(200, 0))
        self.scrollAreaWidgetContents_2.setMaximumSize(QSize(16777215, 999))
        self.verticalLayout_21 = QVBoxLayout(self.scrollAreaWidgetContents_2)
        self.verticalLayout_21.setObjectName(u"verticalLayout_21")
        self.verticalLayout_21.setContentsMargins(-1, 10, -1, -1)
        self.widget_2 = QWidget(self.scrollAreaWidgetContents_2)
        self.widget_2.setObjectName(u"widget_2")
        self.verticalLayout_3 = QVBoxLayout(self.widget_2)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.verticalLayout_3.setContentsMargins(-1, 0, -1, 5)
        self.label = QLabel(self.widget_2)
        self.label.setObjectName(u"label")
        self.label.setStyleSheet(u"    color: #fff;\n"
"	font: 500 10pt \"Inter 18pt\";\n"
"padding-left:5px")

        self.verticalLayout_3.addWidget(self.label)

        self.guestInfo_fullName = QPushButton(self.widget_2)
        self.guestInfo_fullName.setObjectName(u"guestInfo_fullName")
        self.guestInfo_fullName.setMinimumSize(QSize(200, 40))
        self.guestInfo_fullName.setStyleSheet(u" background-color: rgba(9, 9, 42, 120);\n"
"    border: 1px solid #2C2868;\n"
"    border-radius: 12px;\n"
"    color: #F0F0F8;\n"
"    padding-left: 12px;\n"
"	font: 500 10pt \"Inter 18pt\";\n"
"	padding : 3px 5px;\n"
"text-align:left;\n"
"padding-left : 10px")
        icon11 = QIcon()
        icon11.addFile(u":/Images/Images/user_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.guestInfo_fullName.setIcon(icon11)

        self.verticalLayout_3.addWidget(self.guestInfo_fullName)


        self.verticalLayout_21.addWidget(self.widget_2, 0, Qt.AlignmentFlag.AlignTop)

        self.widget_13 = QWidget(self.scrollAreaWidgetContents_2)
        self.widget_13.setObjectName(u"widget_13")
        self.verticalLayout_49 = QVBoxLayout(self.widget_13)
        self.verticalLayout_49.setObjectName(u"verticalLayout_49")
        self.verticalLayout_49.setContentsMargins(-1, 0, -1, 5)
        self.label_19 = QLabel(self.widget_13)
        self.label_19.setObjectName(u"label_19")
        self.label_19.setStyleSheet(u"    color: #fff;\n"
"	font: 500 10pt \"Inter 18pt\";\n"
"padding-left:5px")

        self.verticalLayout_49.addWidget(self.label_19)

        self.guestInfo_email = QPushButton(self.widget_13)
        self.guestInfo_email.setObjectName(u"guestInfo_email")
        self.guestInfo_email.setMinimumSize(QSize(200, 40))
        self.guestInfo_email.setStyleSheet(u" background-color: rgba(9, 9, 42, 120);\n"
"    border: 1px solid #2C2868;\n"
"    border-radius: 12px;\n"
"    color: #F0F0F8;\n"
"    padding-left: 12px;\n"
"	font: 500 10pt \"Inter 18pt\";\n"
"	padding : 3px 5px;\n"
"text-align:left;\n"
"padding-left : 10px")
        icon12 = QIcon()
        icon12.addFile(u":/Images/Images/email_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.guestInfo_email.setIcon(icon12)

        self.verticalLayout_49.addWidget(self.guestInfo_email)


        self.verticalLayout_21.addWidget(self.widget_13)

        self.widget_10 = QWidget(self.scrollAreaWidgetContents_2)
        self.widget_10.setObjectName(u"widget_10")
        self.verticalLayout_30 = QVBoxLayout(self.widget_10)
        self.verticalLayout_30.setObjectName(u"verticalLayout_30")
        self.verticalLayout_30.setContentsMargins(-1, 0, -1, 5)
        self.label_6 = QLabel(self.widget_10)
        self.label_6.setObjectName(u"label_6")
        self.label_6.setStyleSheet(u"    color: #fff;\n"
"	font: 500 10pt \"Inter 18pt\";\n"
"padding-left:5px")

        self.verticalLayout_30.addWidget(self.label_6)

        self.guestInfo_phone = QPushButton(self.widget_10)
        self.guestInfo_phone.setObjectName(u"guestInfo_phone")
        self.guestInfo_phone.setMinimumSize(QSize(200, 40))
        self.guestInfo_phone.setStyleSheet(u" background-color: rgba(9, 9, 42, 120);\n"
"    border: 1px solid #2C2868;\n"
"    border-radius: 12px;\n"
"    color: #F0F0F8;\n"
"    padding-left: 12px;\n"
"	font: 500 10pt \"Inter 18pt\";\n"
"	padding : 3px 5px;\n"
"text-align:left;\n"
"padding-left : 10px")
        icon13 = QIcon()
        icon13.addFile(u":/Images/Images/call_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.guestInfo_phone.setIcon(icon13)
        self.guestInfo_phone.setIconSize(QSize(14, 14))

        self.verticalLayout_30.addWidget(self.guestInfo_phone)


        self.verticalLayout_21.addWidget(self.widget_10)

        self.widget_12 = QWidget(self.scrollAreaWidgetContents_2)
        self.widget_12.setObjectName(u"widget_12")
        self.verticalLayout_43 = QVBoxLayout(self.widget_12)
        self.verticalLayout_43.setObjectName(u"verticalLayout_43")
        self.verticalLayout_43.setContentsMargins(-1, 0, -1, 5)
        self.label_8 = QLabel(self.widget_12)
        self.label_8.setObjectName(u"label_8")
        self.label_8.setStyleSheet(u"    color: #fff;\n"
"	font: 500 10pt \"Inter 18pt\";\n"
"padding-left:5px")

        self.verticalLayout_43.addWidget(self.label_8)

        self.guestInfo_passport = QPushButton(self.widget_12)
        self.guestInfo_passport.setObjectName(u"guestInfo_passport")
        self.guestInfo_passport.setMinimumSize(QSize(200, 40))
        self.guestInfo_passport.setStyleSheet(u" background-color: rgba(9, 9, 42, 120);\n"
"    border: 1px solid #2C2868;\n"
"    border-radius: 12px;\n"
"    color: #F0F0F8;\n"
"    padding-left: 12px;\n"
"	font: 500 10pt \"Inter 18pt\";\n"
"	padding : 3px 5px;\n"
"text-align:left;\n"
"padding-left : 10px")
        icon14 = QIcon()
        icon14.addFile(u":/Images/Images/international_passport_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.guestInfo_passport.setIcon(icon14)
        self.guestInfo_passport.setIconSize(QSize(18, 18))

        self.verticalLayout_43.addWidget(self.guestInfo_passport)


        self.verticalLayout_21.addWidget(self.widget_12)

        self.widget_11 = QWidget(self.scrollAreaWidgetContents_2)
        self.widget_11.setObjectName(u"widget_11")
        self.verticalLayout_40 = QVBoxLayout(self.widget_11)
        self.verticalLayout_40.setObjectName(u"verticalLayout_40")
        self.verticalLayout_40.setContentsMargins(-1, 0, -1, 0)
        self.label_7 = QLabel(self.widget_11)
        self.label_7.setObjectName(u"label_7")
        self.label_7.setStyleSheet(u"    color: #fff;\n"
"	font: 500 10pt \"Inter 18pt\";\n"
"padding-left:5px")

        self.verticalLayout_40.addWidget(self.label_7)

        self.guestInfo_notes = QLabel(self.widget_11)
        self.guestInfo_notes.setObjectName(u"guestInfo_notes")
        self.guestInfo_notes.setMinimumSize(QSize(0, 100))
        self.guestInfo_notes.setStyleSheet(u" background-color: rgba(9, 9, 42, 120);\n"
"    border: 1px solid #2C2868;\n"
"    border-radius: 12px;\n"
"    color: #F0F0F8;\n"
"    padding-left: 12px;\n"
"	font: 500 10pt \"Inter 18pt\";\n"
"	padding : 3px 5px;\n"
"text-align:left;\n"
"padding-left : 10px")

        self.verticalLayout_40.addWidget(self.guestInfo_notes, 0, Qt.AlignmentFlag.AlignTop)


        self.verticalLayout_21.addWidget(self.widget_11)

        self.scrollArea.setWidget(self.scrollAreaWidgetContents_2)

        self.horizontalLayout_3.addWidget(self.scrollArea)


        self.verticalLayout_11.addWidget(self.content_8)

        self.stackedGuestInfo_2.addWidget(self.guestInfoShowPage_2)
        self.guestInfoDefaultPage_2 = QWidget()
        self.guestInfoDefaultPage_2.setObjectName(u"guestInfoDefaultPage_2")
        self.guestInfoDefaultPage_2.setStyleSheet(u"")
        self.verticalLayout_26 = QVBoxLayout(self.guestInfoDefaultPage_2)
        self.verticalLayout_26.setObjectName(u"verticalLayout_26")
        self.verticalLayout_26.setContentsMargins(-1, 0, -1, 0)
        self.widget_7 = QWidget(self.guestInfoDefaultPage_2)
        self.widget_7.setObjectName(u"widget_7")
        self.verticalLayout_20 = QVBoxLayout(self.widget_7)
        self.verticalLayout_20.setObjectName(u"verticalLayout_20")
        self.verticalLayout_20.setContentsMargins(-1, -1, -1, 0)
        self.content_4 = QWidget(self.widget_7)
        self.content_4.setObjectName(u"content_4")
        self.verticalLayout_17 = QVBoxLayout(self.content_4)
        self.verticalLayout_17.setObjectName(u"verticalLayout_17")
        self.verticalLayout_17.setContentsMargins(-1, 0, -1, -1)
        self.label_12 = QLabel(self.content_4)
        self.label_12.setObjectName(u"label_12")
        self.label_12.setMinimumSize(QSize(90, 70))
        self.label_12.setMaximumSize(QSize(90, 70))
        self.label_12.setPixmap(QPixmap(u":/Images/Images/avatar_icon_hd.png"))
        self.label_12.setScaledContents(True)

        self.verticalLayout_17.addWidget(self.label_12, 0, Qt.AlignmentFlag.AlignHCenter)

        self.label_13 = QLabel(self.content_4)
        self.label_13.setObjectName(u"label_13")
        self.label_13.setStyleSheet(u"font: 700 13pt \"Inter 24pt 24pt ExtraBold\";")

        self.verticalLayout_17.addWidget(self.label_13, 0, Qt.AlignmentFlag.AlignHCenter)

        self.label_14 = QLabel(self.content_4)
        self.label_14.setObjectName(u"label_14")
        self.label_14.setMinimumSize(QSize(220, 26))
        self.label_14.setMaximumSize(QSize(250, 16777215))
        self.label_14.setStyleSheet(u"qproperty-alignment: AlignCenter;\n"
"font-weight : 500;\n"
"color : rgb(195, 197, 247);\n"
"font-size : 11px")
        self.label_14.setWordWrap(True)

        self.verticalLayout_17.addWidget(self.label_14, 0, Qt.AlignmentFlag.AlignHCenter)


        self.verticalLayout_20.addWidget(self.content_4, 0, Qt.AlignmentFlag.AlignTop)


        self.verticalLayout_26.addWidget(self.widget_7)

        self.stackedGuestInfo_2.addWidget(self.guestInfoDefaultPage_2)

        self.verticalLayout_23.addWidget(self.stackedGuestInfo_2)


        self.horizontalLayout_2.addWidget(self.guestInfo_2)

        self.roomSummaryCard = QFrame(self.widget_34)
        self.roomSummaryCard.setObjectName(u"roomSummaryCard")
        sizePolicy.setHeightForWidth(self.roomSummaryCard.sizePolicy().hasHeightForWidth())
        self.roomSummaryCard.setSizePolicy(sizePolicy)
        self.roomSummaryCard.setMinimumSize(QSize(350, 0))
        self.roomSummaryCard.setMaximumSize(QSize(900000, 9999))
        self.roomSummaryCard.setStyleSheet(u"QFrame#roomSummaryCard {\n"
"    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,\n"
"        stop:0 #17174A,\n"
"        stop:0.5 #11113A,\n"
"        stop:1 #0C0C2C);\n"
"    border: 1px solid #332E75;\n"
"    border-radius: 14px;\n"
"}\n"
"\n"
"QFrame#roomSummaryCard * {\n"
"	background-color:transparent;\n"
"}")
        self.roomSummaryCard.setFrameShape(QFrame.Shape.StyledPanel)
        self.roomSummaryCard.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_39 = QVBoxLayout(self.roomSummaryCard)
        self.verticalLayout_39.setSpacing(0)
        self.verticalLayout_39.setObjectName(u"verticalLayout_39")
        self.verticalLayout_39.setContentsMargins(0, 0, 0, 0)
        self.guestInfoHeader_3 = QWidget(self.roomSummaryCard)
        self.guestInfoHeader_3.setObjectName(u"guestInfoHeader_3")
        self.guestInfoHeader_3.setStyleSheet(u"#guestInfoHeader{\n"
"	border-bottom : 1px solid rgba(58, 52, 103,80);\n"
"}")
        self.horizontalLayout_42 = QHBoxLayout(self.guestInfoHeader_3)
        self.horizontalLayout_42.setSpacing(0)
        self.horizontalLayout_42.setObjectName(u"horizontalLayout_42")
        self.horizontalLayout_42.setContentsMargins(9, 0, 12, 0)
        self.widget_27 = QWidget(self.guestInfoHeader_3)
        self.widget_27.setObjectName(u"widget_27")
        self.horizontalLayout_43 = QHBoxLayout(self.widget_27)
        self.horizontalLayout_43.setSpacing(13)
        self.horizontalLayout_43.setObjectName(u"horizontalLayout_43")
        self.label_31 = QLabel(self.widget_27)
        self.label_31.setObjectName(u"label_31")
        self.label_31.setMaximumSize(QSize(30, 30))
        self.label_31.setPixmap(QPixmap(u":/Images/Images/bed2_icon.png"))
        self.label_31.setScaledContents(True)

        self.horizontalLayout_43.addWidget(self.label_31)

        self.widget_15 = QWidget(self.widget_27)
        self.widget_15.setObjectName(u"widget_15")
        self.verticalLayout_41 = QVBoxLayout(self.widget_15)
        self.verticalLayout_41.setSpacing(2)
        self.verticalLayout_41.setObjectName(u"verticalLayout_41")
        self.verticalLayout_41.setContentsMargins(0, 0, 0, 0)
        self.label_32 = QLabel(self.widget_15)
        self.label_32.setObjectName(u"label_32")
        self.label_32.setStyleSheet(u"font-size : 14px;\n"
"font-weight : 600;")

        self.verticalLayout_41.addWidget(self.label_32)

        self.label_23 = QLabel(self.widget_15)
        self.label_23.setObjectName(u"label_23")
        self.label_23.setStyleSheet(u"color : #a2abef;\n"
"font-size:10px")

        self.verticalLayout_41.addWidget(self.label_23)


        self.horizontalLayout_43.addWidget(self.widget_15)


        self.horizontalLayout_42.addWidget(self.widget_27, 0, Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)


        self.verticalLayout_39.addWidget(self.guestInfoHeader_3, 0, Qt.AlignmentFlag.AlignTop)

        self.stackedGuestInfo_3 = QStackedWidget(self.roomSummaryCard)
        self.stackedGuestInfo_3.setObjectName(u"stackedGuestInfo_3")
        self.guestInfoShowPage_3 = QWidget()
        self.guestInfoShowPage_3.setObjectName(u"guestInfoShowPage_3")
        self.verticalLayout_42 = QVBoxLayout(self.guestInfoShowPage_3)
        self.verticalLayout_42.setObjectName(u"verticalLayout_42")
        self.verticalLayout_42.setContentsMargins(-1, 0, -1, 3)
        self.content_11 = QWidget(self.guestInfoShowPage_3)
        self.content_11.setObjectName(u"content_11")
        sizePolicy3.setHeightForWidth(self.content_11.sizePolicy().hasHeightForWidth())
        self.content_11.setSizePolicy(sizePolicy3)
        self.content_11.setStyleSheet(u"")
        self.horizontalLayout_10 = QHBoxLayout(self.content_11)
        self.horizontalLayout_10.setSpacing(15)
        self.horizontalLayout_10.setObjectName(u"horizontalLayout_10")
        self.horizontalLayout_10.setContentsMargins(-1, 0, -1, 0)
        self.roomImage = QLabel(self.content_11)
        self.roomImage.setObjectName(u"roomImage")
        self.roomImage.setMinimumSize(QSize(50, 50))
        self.roomImage.setMaximumSize(QSize(160, 130))
        self.roomImage.setStyleSheet(u"QLabel#avatrGuest {\n"
"    background: transparent;\n"
"    border: 3px solid #2EF2B0;\n"
"    border-radius: 50px;\n"
"}")
        self.roomImage.setScaledContents(True)

        self.horizontalLayout_10.addWidget(self.roomImage)

        self.widget_18 = QWidget(self.content_11)
        self.widget_18.setObjectName(u"widget_18")
        self.verticalLayout_50 = QVBoxLayout(self.widget_18)
        self.verticalLayout_50.setSpacing(15)
        self.verticalLayout_50.setObjectName(u"verticalLayout_50")
        self.pushButton_18 = QPushButton(self.widget_18)
        self.pushButton_18.setObjectName(u"pushButton_18")
        self.pushButton_18.setStyleSheet(u"color : #a2abef;\n"
"	font: 500 10pt \"Inter 18pt\";\n"
"text-align : left;\n"
"border:none")
        icon15 = QIcon()
        icon15.addFile(u":/Images/Images/checkPurple_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton_18.setIcon(icon15)

        self.verticalLayout_50.addWidget(self.pushButton_18)

        self.pushButton_19 = QPushButton(self.widget_18)
        self.pushButton_19.setObjectName(u"pushButton_19")
        self.pushButton_19.setStyleSheet(u"color : #a2abef;\n"
"	font: 500 10pt \"Inter 18pt\";\n"
"text-align : left;\n"
"border:none")
        self.pushButton_19.setIcon(icon15)

        self.verticalLayout_50.addWidget(self.pushButton_19)

        self.pushButton_20 = QPushButton(self.widget_18)
        self.pushButton_20.setObjectName(u"pushButton_20")
        self.pushButton_20.setStyleSheet(u"color : #a2abef;\n"
"	font: 500 10pt \"Inter 18pt\";\n"
"text-align : left;\n"
"border:none")
        self.pushButton_20.setIcon(icon15)

        self.verticalLayout_50.addWidget(self.pushButton_20)

        self.pushButton_8 = QPushButton(self.widget_18)
        self.pushButton_8.setObjectName(u"pushButton_8")
        self.pushButton_8.setStyleSheet(u"color : #a2abef;\n"
"	font: 500 10pt \"Inter 18pt\";\n"
"text-align : left;\n"
"border:none")
        self.pushButton_8.setIcon(icon15)

        self.verticalLayout_50.addWidget(self.pushButton_8)


        self.horizontalLayout_10.addWidget(self.widget_18, 0, Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)


        self.verticalLayout_42.addWidget(self.content_11)

        self.stackedGuestInfo_3.addWidget(self.guestInfoShowPage_3)
        self.guestInfoDefaultPage_3 = QWidget()
        self.guestInfoDefaultPage_3.setObjectName(u"guestInfoDefaultPage_3")
        self.guestInfoDefaultPage_3.setStyleSheet(u"")
        self.verticalLayout_58 = QVBoxLayout(self.guestInfoDefaultPage_3)
        self.verticalLayout_58.setObjectName(u"verticalLayout_58")
        self.verticalLayout_58.setContentsMargins(-1, 0, -1, 0)
        self.widget_30 = QWidget(self.guestInfoDefaultPage_3)
        self.widget_30.setObjectName(u"widget_30")
        self.verticalLayout_31 = QVBoxLayout(self.widget_30)
        self.verticalLayout_31.setObjectName(u"verticalLayout_31")
        self.content_7 = QWidget(self.widget_30)
        self.content_7.setObjectName(u"content_7")
        self.verticalLayout_24 = QVBoxLayout(self.content_7)
        self.verticalLayout_24.setObjectName(u"verticalLayout_24")
        self.verticalLayout_24.setContentsMargins(-1, 0, -1, -1)
        self.label_33 = QLabel(self.content_7)
        self.label_33.setObjectName(u"label_33")
        self.label_33.setMinimumSize(QSize(90, 70))
        self.label_33.setMaximumSize(QSize(123, 70))
        self.label_33.setPixmap(QPixmap(u":/Images/Images/bedGlowing_icon.png"))
        self.label_33.setScaledContents(True)

        self.verticalLayout_24.addWidget(self.label_33, 0, Qt.AlignmentFlag.AlignHCenter)

        self.label_36 = QLabel(self.content_7)
        self.label_36.setObjectName(u"label_36")
        self.label_36.setStyleSheet(u"font: 700 13pt \"Inter 24pt 24pt ExtraBold\";")

        self.verticalLayout_24.addWidget(self.label_36, 0, Qt.AlignmentFlag.AlignHCenter)

        self.label_43 = QLabel(self.content_7)
        self.label_43.setObjectName(u"label_43")
        self.label_43.setMinimumSize(QSize(220, 26))
        self.label_43.setMaximumSize(QSize(250, 16777215))
        self.label_43.setStyleSheet(u"qproperty-alignment: AlignCenter;\n"
"font-weight : 500;\n"
"color : rgb(195, 197, 247);\n"
"font-size : 11px")
        self.label_43.setWordWrap(True)

        self.verticalLayout_24.addWidget(self.label_43, 0, Qt.AlignmentFlag.AlignHCenter)


        self.verticalLayout_31.addWidget(self.content_7)


        self.verticalLayout_58.addWidget(self.widget_30)

        self.stackedGuestInfo_3.addWidget(self.guestInfoDefaultPage_3)

        self.verticalLayout_39.addWidget(self.stackedGuestInfo_3)


        self.horizontalLayout_2.addWidget(self.roomSummaryCard)


        self.verticalLayout_38.addWidget(self.widget_34)


        self.horizontalLayout_40.addWidget(self.block1)

        self.block2 = QWidget(self.widget)
        self.block2.setObjectName(u"block2")
        sizePolicy3.setHeightForWidth(self.block2.sizePolicy().hasHeightForWidth())
        self.block2.setSizePolicy(sizePolicy3)
        self.block2.setMinimumSize(QSize(200, 0))
        self.block2.setMaximumSize(QSize(358, 16777215))
        self.verticalLayout_12 = QVBoxLayout(self.block2)
        self.verticalLayout_12.setObjectName(u"verticalLayout_12")
        self.verticalLayout_12.setContentsMargins(-1, 0, -1, 3)
        self.guestInfo = QFrame(self.block2)
        self.guestInfo.setObjectName(u"guestInfo")
        sizePolicy3.setHeightForWidth(self.guestInfo.sizePolicy().hasHeightForWidth())
        self.guestInfo.setSizePolicy(sizePolicy3)
        self.guestInfo.setMinimumSize(QSize(350, 0))
        self.guestInfo.setMaximumSize(QSize(900000, 16777215))
        self.guestInfo.setStyleSheet(u"QFrame#guestInfo {\n"
"    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,\n"
"        stop:0 #17174A,\n"
"        stop:0.5 #11113A,\n"
"        stop:1 #0C0C2C);\n"
"    border: 1px solid #332E75;\n"
"    border-radius: 14px;\n"
"}\n"
"\n"
"QFrame#guestInfo * {\n"
"	background-color:transparent;\n"
"}")
        self.guestInfo.setFrameShape(QFrame.Shape.StyledPanel)
        self.guestInfo.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_22 = QVBoxLayout(self.guestInfo)
        self.verticalLayout_22.setSpacing(0)
        self.verticalLayout_22.setObjectName(u"verticalLayout_22")
        self.verticalLayout_22.setContentsMargins(0, 0, 0, 0)
        self.guestInfoHeader = QWidget(self.guestInfo)
        self.guestInfoHeader.setObjectName(u"guestInfoHeader")
        self.guestInfoHeader.setStyleSheet(u"#guestInfoHeader{\n"
"	border-bottom : 1px solid rgba(58, 52, 103,80);\n"
"}")
        self.horizontalLayout_27 = QHBoxLayout(self.guestInfoHeader)
        self.horizontalLayout_27.setSpacing(0)
        self.horizontalLayout_27.setObjectName(u"horizontalLayout_27")
        self.horizontalLayout_27.setContentsMargins(0, 0, 5, 5)
        self.widget_25 = QWidget(self.guestInfoHeader)
        self.widget_25.setObjectName(u"widget_25")
        self.horizontalLayout_28 = QHBoxLayout(self.widget_25)
        self.horizontalLayout_28.setSpacing(10)
        self.horizontalLayout_28.setObjectName(u"horizontalLayout_28")
        self.label_24 = QLabel(self.widget_25)
        self.label_24.setObjectName(u"label_24")
        self.label_24.setMaximumSize(QSize(30, 30))
        self.label_24.setPixmap(QPixmap(u":/Images/Images/bed2_icon.png"))
        self.label_24.setScaledContents(True)

        self.horizontalLayout_28.addWidget(self.label_24)

        self.label_25 = QLabel(self.widget_25)
        self.label_25.setObjectName(u"label_25")
        self.label_25.setStyleSheet(u"font-size : 16px")

        self.horizontalLayout_28.addWidget(self.label_25)


        self.horizontalLayout_27.addWidget(self.widget_25, 0, Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.pushButton_10 = QPushButton(self.guestInfoHeader)
        self.pushButton_10.setObjectName(u"pushButton_10")
        self.pushButton_10.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.pushButton_10.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.pushButton_10.setStyleSheet(u"QPushButton {\n"
"    background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0,\n"
"        stop:0 #241A72,\n"
"        stop:0.5 #2E1797,\n"
"        stop:1 #2A1C86);\n"
"    border: 1px solid #3D2BA8;\n"
"    border-radius: 13px;\n"
"    color: #dccef9;\n"
"    font-size: 14px;\n"
"    padding: 5px 12px;\n"
"	font-weight: 500;\n"
"	font-size : 12px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0,\n"
"        stop:0 #2E2290,\n"
"        stop:0.5 #3B20BA,\n"
"        stop:1 #3525A6);\n"
"    border: 1px solid #5A45D6;\n"
"}")
        self.pushButton_10.setIcon(icon10)
        self.pushButton_10.setIconSize(QSize(12, 12))

        self.horizontalLayout_27.addWidget(self.pushButton_10, 0, Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)


        self.verticalLayout_22.addWidget(self.guestInfoHeader, 0, Qt.AlignmentFlag.AlignTop)

        self.stackedReservationInfo = QStackedWidget(self.guestInfo)
        self.stackedReservationInfo.setObjectName(u"stackedReservationInfo")
        sizePolicy3.setHeightForWidth(self.stackedReservationInfo.sizePolicy().hasHeightForWidth())
        self.stackedReservationInfo.setSizePolicy(sizePolicy3)
        self.ReservationInfoShowPage = QWidget()
        self.ReservationInfoShowPage.setObjectName(u"ReservationInfoShowPage")
        self.verticalLayout_4 = QVBoxLayout(self.ReservationInfoShowPage)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.widget_9 = QWidget(self.ReservationInfoShowPage)
        self.widget_9.setObjectName(u"widget_9")
        self.verticalLayout_32 = QVBoxLayout(self.widget_9)
        self.verticalLayout_32.setObjectName(u"verticalLayout_32")
        self.verticalLayout_32.setContentsMargins(0, -1, 0, -1)
        self.stackedCameraStatus_2 = QStackedWidget(self.widget_9)
        self.stackedCameraStatus_2.setObjectName(u"stackedCameraStatus_2")
        self.cameraOnPage_2 = QWidget()
        self.cameraOnPage_2.setObjectName(u"cameraOnPage_2")
        self.horizontalLayout_21 = QHBoxLayout(self.cameraOnPage_2)
        self.horizontalLayout_21.setObjectName(u"horizontalLayout_21")
        self.horizontalLayout_21.setContentsMargins(0, 0, 0, 0)
        self.pushButton_7 = QPushButton(self.cameraOnPage_2)
        self.pushButton_7.setObjectName(u"pushButton_7")
        self.pushButton_7.setMaximumSize(QSize(100, 16777215))
        self.pushButton_7.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.pushButton_7.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.pushButton_7.setStyleSheet(u"	background-color: rgba(0, 230, 130, 30);\n"
"    border: 1px solid #0F6B50;\n"
"    border-radius: 10px;\n"
"    color: #2EF29A;\n"
"    font-weight: bold;\n"
"	font-size : 10px;\n"
"	padding : 5px 8px")
        self.pushButton_7.setIcon(icon)

        self.horizontalLayout_21.addWidget(self.pushButton_7)

        self.stackedCameraStatus_2.addWidget(self.cameraOnPage_2)
        self.cameraOffPage_2 = QWidget()
        self.cameraOffPage_2.setObjectName(u"cameraOffPage_2")
        self.horizontalLayout_22 = QHBoxLayout(self.cameraOffPage_2)
        self.horizontalLayout_22.setObjectName(u"horizontalLayout_22")
        self.horizontalLayout_22.setContentsMargins(0, 0, 0, 0)
        self.pushButton_21 = QPushButton(self.cameraOffPage_2)
        self.pushButton_21.setObjectName(u"pushButton_21")
        self.pushButton_21.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.pushButton_21.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.pushButton_21.setStyleSheet(u"	background-color: #6b1624;\n"
"    border: 1px solid #6b1624;\n"
"    border-radius: 10px;\n"
"    color: #fff;\n"
"    font-weight: 500;\n"
"	font-size : 11px;\n"
"	padding : 5px 8px")
        self.pushButton_21.setIcon(icon1)

        self.horizontalLayout_22.addWidget(self.pushButton_21)

        self.stackedCameraStatus_2.addWidget(self.cameraOffPage_2)

        self.verticalLayout_32.addWidget(self.stackedCameraStatus_2, 0, Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)

        self.reservationInfoContainer = QWidget(self.widget_9)
        self.reservationInfoContainer.setObjectName(u"reservationInfoContainer")
        self.reservationInfoContainer.setStyleSheet(u"#reservationInfoContainer{\n"
"	border-bottom : 1px solid rgba(58, 52, 103,80);\n"
"	border-top : 1px solid rgba(58, 52, 103,80);\n"
"}")
        self.verticalLayout_6 = QVBoxLayout(self.reservationInfoContainer)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.reservationInfo_ID = QPushButton(self.reservationInfoContainer)
        self.reservationInfo_ID.setObjectName(u"reservationInfo_ID")
        self.reservationInfo_ID.setMinimumSize(QSize(200, 40))
        self.reservationInfo_ID.setStyleSheet(u" background-color: rgba(9, 9, 42, 120);\n"
"    border: 1px solid #2C2868;\n"
"    border-radius: 12px;\n"
"    color: #F0F0F8;\n"
"    padding-left: 12px;\n"
"	font: 500 10pt \"Inter 18pt\";\n"
"	padding : 3px 5px;\n"
"text-align:left;\n"
"padding-left : 10px")
        icon16 = QIcon()
        icon16.addFile(u":/Images/Images/booking_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.reservationInfo_ID.setIcon(icon16)

        self.verticalLayout_6.addWidget(self.reservationInfo_ID)

        self.reservationInfo_CheckIn = QPushButton(self.reservationInfoContainer)
        self.reservationInfo_CheckIn.setObjectName(u"reservationInfo_CheckIn")
        self.reservationInfo_CheckIn.setMinimumSize(QSize(200, 40))
        self.reservationInfo_CheckIn.setStyleSheet(u" background-color: rgba(9, 9, 42, 120);\n"
"    border: 1px solid #2C2868;\n"
"    border-radius: 12px;\n"
"    color: #F0F0F8;\n"
"    padding-left: 12px;\n"
"	font: 500 10pt \"Inter 18pt\";\n"
"	padding : 3px 5px;\n"
"text-align:left;\n"
"padding-left : 10px")
        self.reservationInfo_CheckIn.setIcon(icon16)

        self.verticalLayout_6.addWidget(self.reservationInfo_CheckIn)

        self.reservationInfo_CheckOut = QPushButton(self.reservationInfoContainer)
        self.reservationInfo_CheckOut.setObjectName(u"reservationInfo_CheckOut")
        self.reservationInfo_CheckOut.setMinimumSize(QSize(200, 40))
        self.reservationInfo_CheckOut.setStyleSheet(u" background-color: rgba(9, 9, 42, 120);\n"
"    border: 1px solid #2C2868;\n"
"    border-radius: 12px;\n"
"    color: #F0F0F8;\n"
"    padding-left: 12px;\n"
"	font: 500 10pt \"Inter 18pt\";\n"
"	padding : 3px 5px;\n"
"text-align:left;\n"
"padding-left : 10px")
        self.reservationInfo_CheckOut.setIcon(icon11)

        self.verticalLayout_6.addWidget(self.reservationInfo_CheckOut)

        self.reservationInfo_Notes = QPushButton(self.reservationInfoContainer)
        self.reservationInfo_Notes.setObjectName(u"reservationInfo_Notes")
        self.reservationInfo_Notes.setMinimumSize(QSize(200, 71))
        self.reservationInfo_Notes.setStyleSheet(u" background-color: rgba(9, 9, 42, 120);\n"
"    border: 1px solid #2C2868;\n"
"    border-radius: 12px;\n"
"    color: #F0F0F8;\n"
"    padding-left: 12px;\n"
"	font: 500 10pt \"Inter 18pt\";\n"
"	padding : 3px 5px;\n"
"text-align:left;\n"
"padding-left : 10px")
        icon17 = QIcon()
        icon17.addFile(u":/Images/Images/billing_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.reservationInfo_Notes.setIcon(icon17)

        self.verticalLayout_6.addWidget(self.reservationInfo_Notes)


        self.verticalLayout_32.addWidget(self.reservationInfoContainer, 0, Qt.AlignmentFlag.AlignTop)

        self.widget_21 = QWidget(self.widget_9)
        self.widget_21.setObjectName(u"widget_21")
        self.horizontalLayout_5 = QHBoxLayout(self.widget_21)
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.widget_28 = QWidget(self.widget_21)
        self.widget_28.setObjectName(u"widget_28")
        self.horizontalLayout_41 = QHBoxLayout(self.widget_28)
        self.horizontalLayout_41.setSpacing(13)
        self.horizontalLayout_41.setObjectName(u"horizontalLayout_41")
        self.label_27 = QLabel(self.widget_28)
        self.label_27.setObjectName(u"label_27")
        self.label_27.setMaximumSize(QSize(30, 30))
        self.label_27.setPixmap(QPixmap(u":/Images/Images/group_icon.png"))
        self.label_27.setScaledContents(True)

        self.horizontalLayout_41.addWidget(self.label_27)

        self.widget_23 = QWidget(self.widget_28)
        self.widget_23.setObjectName(u"widget_23")
        self.verticalLayout_5 = QVBoxLayout(self.widget_23)
        self.verticalLayout_5.setSpacing(2)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.verticalLayout_5.setContentsMargins(0, 0, 0, 0)
        self.label_34 = QLabel(self.widget_23)
        self.label_34.setObjectName(u"label_34")
        self.label_34.setStyleSheet(u"font-size : 14px;\n"
"font-weight : 600;")

        self.verticalLayout_5.addWidget(self.label_34)

        self.reservationInfo_adults = QLabel(self.widget_23)
        self.reservationInfo_adults.setObjectName(u"reservationInfo_adults")
        self.reservationInfo_adults.setStyleSheet(u"color : #a2abef;\n"
"font-size:10px;")

        self.verticalLayout_5.addWidget(self.reservationInfo_adults)


        self.horizontalLayout_41.addWidget(self.widget_23)


        self.horizontalLayout_5.addWidget(self.widget_28)

        self.widget_29 = QWidget(self.widget_21)
        self.widget_29.setObjectName(u"widget_29")
        self.horizontalLayout_50 = QHBoxLayout(self.widget_29)
        self.horizontalLayout_50.setSpacing(13)
        self.horizontalLayout_50.setObjectName(u"horizontalLayout_50")
        self.label_40 = QLabel(self.widget_29)
        self.label_40.setObjectName(u"label_40")
        self.label_40.setMaximumSize(QSize(30, 30))
        self.label_40.setPixmap(QPixmap(u":/Images/Images/group_icon.png"))
        self.label_40.setScaledContents(True)

        self.horizontalLayout_50.addWidget(self.label_40)

        self.widget_24 = QWidget(self.widget_29)
        self.widget_24.setObjectName(u"widget_24")
        self.verticalLayout_27 = QVBoxLayout(self.widget_24)
        self.verticalLayout_27.setSpacing(2)
        self.verticalLayout_27.setObjectName(u"verticalLayout_27")
        self.verticalLayout_27.setContentsMargins(0, 0, 0, 0)
        self.label_41 = QLabel(self.widget_24)
        self.label_41.setObjectName(u"label_41")
        self.label_41.setStyleSheet(u"font-size : 14px;\n"
"font-weight : 600;")

        self.verticalLayout_27.addWidget(self.label_41)

        self.reservationInfo_children = QLabel(self.widget_24)
        self.reservationInfo_children.setObjectName(u"reservationInfo_children")
        self.reservationInfo_children.setStyleSheet(u"color : #a2abef;\n"
"font-size:10px;")

        self.verticalLayout_27.addWidget(self.reservationInfo_children)


        self.horizontalLayout_50.addWidget(self.widget_24)


        self.horizontalLayout_5.addWidget(self.widget_29)


        self.verticalLayout_32.addWidget(self.widget_21, 0, Qt.AlignmentFlag.AlignBottom)

        self.widget_31 = QWidget(self.widget_9)
        self.widget_31.setObjectName(u"widget_31")
        self.horizontalLayout_4 = QHBoxLayout(self.widget_31)
        self.horizontalLayout_4.setSpacing(15)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.horizontalLayout_4.setContentsMargins(-1, -1, 0, -1)
        self.turnOnCameraBtn_2 = QPushButton(self.widget_31)
        self.turnOnCameraBtn_2.setObjectName(u"turnOnCameraBtn_2")
        self.turnOnCameraBtn_2.setMinimumSize(QSize(90, 40))
        self.turnOnCameraBtn_2.setMaximumSize(QSize(100, 16777215))
        self.turnOnCameraBtn_2.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.turnOnCameraBtn_2.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.turnOnCameraBtn_2.setStyleSheet(u"QPushButton {\n"
"    color: #ffffff;\n"
"    font-weight: 600;\n"
"    border: 1px solid rgba(160, 120, 255, 0.5);\n"
"    border-radius: 12px;\n"
"    padding: 8px 18px;\n"
"    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,\n"
"                stop:0 #7a2cff, stop:1 #5a22e6);\n"
"}\n"
"QPushButton:hover {\n"
"    border: 1px solid rgba(190, 160, 255, 0.8);\n"
"    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,\n"
"                stop:0 #8d45ff, stop:1 #6a35f5);\n"
"}\n"
"QPushButton:pressed {\n"
"    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,\n"
"                stop:0 #6620d9, stop:1 #4a18c0);\n"
"}")
        icon18 = QIcon()
        icon18.addFile(u":/Images/Images/edit_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.turnOnCameraBtn_2.setIcon(icon18)
        self.turnOnCameraBtn_2.setIconSize(QSize(20, 20))

        self.horizontalLayout_4.addWidget(self.turnOnCameraBtn_2)

        self.turnOnCameraBtn_3 = QPushButton(self.widget_31)
        self.turnOnCameraBtn_3.setObjectName(u"turnOnCameraBtn_3")
        self.turnOnCameraBtn_3.setMinimumSize(QSize(90, 40))
        self.turnOnCameraBtn_3.setMaximumSize(QSize(100, 16777215))
        self.turnOnCameraBtn_3.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.turnOnCameraBtn_3.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.turnOnCameraBtn_3.setStyleSheet(u"QPushButton {\n"
"    color: #b9aaf2;\n"
"    font-weight: 600;\n"
"    border: 1px solid rgba(120, 105, 220, 0.35);\n"
"    border-radius: 12px;\n"
"    padding: 8px 18px;\n"
"    background-color: rgba(60, 50, 130, 0.35);\n"
"}\n"
"QPushButton:hover {\n"
"    color: #d4c9ff;\n"
"    border: 1px solid rgba(150, 130, 255, 0.6);\n"
"    background-color: rgba(90, 75, 180, 0.5);\n"
"}\n"
"QPushButton:pressed {\n"
"    background-color: rgba(50, 40, 110, 0.6);\n"
"}")
        icon19 = QIcon()
        icon19.addFile(u":/Images/Images/printer2_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.turnOnCameraBtn_3.setIcon(icon19)
        self.turnOnCameraBtn_3.setIconSize(QSize(20, 20))

        self.horizontalLayout_4.addWidget(self.turnOnCameraBtn_3)

        self.cancelReservationBtn = QPushButton(self.widget_31)
        self.cancelReservationBtn.setObjectName(u"cancelReservationBtn")
        self.cancelReservationBtn.setMinimumSize(QSize(100, 40))
        self.cancelReservationBtn.setMaximumSize(QSize(100, 16777215))
        self.cancelReservationBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.cancelReservationBtn.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.cancelReservationBtn.setStyleSheet(u"QPushButton {\n"
"    color: #ff4d7d;\n"
"    font-weight: 600;\n"
"    border: 1px solid rgba(230, 60, 100, 0.4);\n"
"    border-radius: 12px;\n"
"    padding: 8px 18px;\n"
"    background-color: rgba(120, 20, 55, 0.3);\n"
"}\n"
"QPushButton:hover {\n"
"    color: #ff7096;\n"
"    border: 1px solid rgba(255, 90, 130, 0.7);\n"
"    background-color: rgba(170, 30, 70, 0.45);\n"
"}\n"
"QPushButton:pressed {\n"
"    background-color: rgba(100, 15, 45, 0.6);\n"
"}")
        icon20 = QIcon()
        icon20.addFile(u":/Images/Images/trash_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.cancelReservationBtn.setIcon(icon20)
        self.cancelReservationBtn.setIconSize(QSize(20, 20))

        self.horizontalLayout_4.addWidget(self.cancelReservationBtn)


        self.verticalLayout_32.addWidget(self.widget_31, 0, Qt.AlignmentFlag.AlignBottom)


        self.verticalLayout_4.addWidget(self.widget_9, 0, Qt.AlignmentFlag.AlignTop)

        self.stackedReservationInfo.addWidget(self.ReservationInfoShowPage)
        self.ReservationInfoDefaultPage = QWidget()
        self.ReservationInfoDefaultPage.setObjectName(u"ReservationInfoDefaultPage")
        self.ReservationInfoDefaultPage.setStyleSheet(u"")
        self.verticalLayout_25 = QVBoxLayout(self.ReservationInfoDefaultPage)
        self.verticalLayout_25.setObjectName(u"verticalLayout_25")
        self.verticalLayout_25.setContentsMargins(-1, 0, -1, 0)
        self.widget_3 = QWidget(self.ReservationInfoDefaultPage)
        self.widget_3.setObjectName(u"widget_3")
        self.verticalLayout = QVBoxLayout(self.widget_3)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.content_2 = QWidget(self.widget_3)
        self.content_2.setObjectName(u"content_2")
        self.verticalLayout_15 = QVBoxLayout(self.content_2)
        self.verticalLayout_15.setObjectName(u"verticalLayout_15")
        self.verticalLayout_15.setContentsMargins(-1, 0, -1, -1)
        self.label_9 = QLabel(self.content_2)
        self.label_9.setObjectName(u"label_9")
        self.label_9.setMinimumSize(QSize(150, 130))
        self.label_9.setMaximumSize(QSize(150, 130))
        self.label_9.setPixmap(QPixmap(u":/Images/Images/avatar_icon_hd.png"))
        self.label_9.setScaledContents(True)

        self.verticalLayout_15.addWidget(self.label_9, 0, Qt.AlignmentFlag.AlignHCenter)

        self.label_10 = QLabel(self.content_2)
        self.label_10.setObjectName(u"label_10")
        self.label_10.setStyleSheet(u"font: 700 13pt \"Inter 24pt 24pt ExtraBold\";\n"
"margin-top:20px")

        self.verticalLayout_15.addWidget(self.label_10, 0, Qt.AlignmentFlag.AlignHCenter)

        self.label_11 = QLabel(self.content_2)
        self.label_11.setObjectName(u"label_11")
        self.label_11.setMinimumSize(QSize(220, 26))
        self.label_11.setMaximumSize(QSize(250, 16777215))
        self.label_11.setStyleSheet(u"qproperty-alignment: AlignCenter;\n"
"font-weight : 500;\n"
"color : rgb(195, 197, 247);\n"
"font-size : 11px")
        self.label_11.setWordWrap(True)

        self.verticalLayout_15.addWidget(self.label_11, 0, Qt.AlignmentFlag.AlignHCenter)

        self.createReservationBtn = QPushButton(self.content_2)
        self.createReservationBtn.setObjectName(u"createReservationBtn")
        self.createReservationBtn.setMinimumSize(QSize(90, 40))
        self.createReservationBtn.setMaximumSize(QSize(190, 16777215))
        self.createReservationBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.createReservationBtn.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.createReservationBtn.setStyleSheet(u"QPushButton {\n"
"    color: #ffffff;\n"
"    font-weight: 500;\n"
"    border: 1px solid rgba(160, 120, 255, 0.5);\n"
"    border-radius: 12px;\n"
"    padding: 8px 18px;\n"
"	margin-top : 20px;\n"
"    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,\n"
"                stop:0 #7a2cff, stop:1 #5a22e6);\n"
"}\n"
"QPushButton:hover {\n"
"    border: 1px solid rgba(190, 160, 255, 0.8);\n"
"    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,\n"
"                stop:0 #8d45ff, stop:1 #6a35f5);\n"
"}\n"
"QPushButton:pressed {\n"
"    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,\n"
"                stop:0 #6620d9, stop:1 #4a18c0);\n"
"}")
        icon21 = QIcon()
        icon21.addFile(u":/Images/Images/hotel_bell_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.createReservationBtn.setIcon(icon21)
        self.createReservationBtn.setIconSize(QSize(20, 20))

        self.verticalLayout_15.addWidget(self.createReservationBtn, 0, Qt.AlignmentFlag.AlignHCenter)


        self.verticalLayout.addWidget(self.content_2, 0, Qt.AlignmentFlag.AlignTop)


        self.verticalLayout_25.addWidget(self.widget_3)

        self.stackedReservationInfo.addWidget(self.ReservationInfoDefaultPage)

        self.verticalLayout_22.addWidget(self.stackedReservationInfo)


        self.verticalLayout_12.addWidget(self.guestInfo)

        self.quickActionsCard = QFrame(self.block2)
        self.quickActionsCard.setObjectName(u"quickActionsCard")
        sizePolicy3.setHeightForWidth(self.quickActionsCard.sizePolicy().hasHeightForWidth())
        self.quickActionsCard.setSizePolicy(sizePolicy3)
        self.quickActionsCard.setMinimumSize(QSize(100, 0))
        self.quickActionsCard.setMaximumSize(QSize(400, 999))
        self.quickActionsCard.setStyleSheet(u"QFrame#quickActionsCard {\n"
"    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,\n"
"        stop:0 #17174A,\n"
"        stop:0.5 #11113A,\n"
"        stop:1 #0C0C2C);\n"
"    border: 1px solid #332E75;\n"
"    border-radius: 14px;\n"
"\n"
"}\n"
"\n"
"QFrame#quickActionsCard * {\n"
"	background-color:transparent;\n"
"}")
        self.quickActionsCard.setFrameShape(QFrame.Shape.StyledPanel)
        self.quickActionsCard.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_13 = QVBoxLayout(self.quickActionsCard)
        self.verticalLayout_13.setSpacing(5)
        self.verticalLayout_13.setObjectName(u"verticalLayout_13")
        self.verticalLayout_13.setContentsMargins(-1, 0, -1, -1)
        self.content_9 = QWidget(self.quickActionsCard)
        self.content_9.setObjectName(u"content_9")
        sizePolicy3.setHeightForWidth(self.content_9.sizePolicy().hasHeightForWidth())
        self.content_9.setSizePolicy(sizePolicy3)
        self.content_9.setStyleSheet(u"")
        self.horizontalLayout_47 = QHBoxLayout(self.content_9)
        self.horizontalLayout_47.setSpacing(10)
        self.horizontalLayout_47.setObjectName(u"horizontalLayout_47")
        self.horizontalLayout_47.setContentsMargins(0, -1, 0, 5)
        self.action_viewReservationCard = QWidget(self.content_9)
        self.action_viewReservationCard.setObjectName(u"action_viewReservationCard")
        self.action_viewReservationCard.setMinimumSize(QSize(100, 0))
        self.action_viewReservationCard.setMaximumSize(QSize(130, 16777215))
        self.action_viewReservationCard.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.action_viewReservationCard.setStyleSheet(u"#action_viewReservationCard{\n"
"	color: #F1EEFF;\n"
"    font-size: 14px;\n"
"    font-weight: 600;\n"
"    border-radius: 14px;\n"
"    padding: 12px;\n"
"	 background-color: qlineargradient(x1:0, y1:0, x2:0.6, y2:1,\n"
"        stop:0 rgba(72, 28, 190, 215),\n"
"        stop:0.5 rgba(52, 20, 148, 200),\n"
"        stop:1 rgba(40, 18, 112, 185));\n"
"    border: 1px solid rgba(132, 88, 255, 120);\n"
"}\n"
"#action_viewReservationCard:hover {\n"
"    background-color: qlineargradient(x1:0, y1:0, x2:0.6, y2:1,\n"
"        stop:0 rgba(98, 46, 232, 235),\n"
"        stop:0.5 rgba(70, 30, 184, 225),\n"
"        stop:1 rgba(52, 24, 140, 210));\n"
"    border: 1px solid rgba(165, 128, 255, 230);\n"
"}\n"
"\n"
"#action_viewReservationCard *{\n"
"	background-color : transparent;\n"
"}")
        self.verticalLayout_46 = QVBoxLayout(self.action_viewReservationCard)
        self.verticalLayout_46.setSpacing(10)
        self.verticalLayout_46.setObjectName(u"verticalLayout_46")
        self.verticalLayout_46.setContentsMargins(10, 10, 10, 10)
        self.label_20 = QLabel(self.action_viewReservationCard)
        self.label_20.setObjectName(u"label_20")
        self.label_20.setMaximumSize(QSize(30, 30))
        self.label_20.setPixmap(QPixmap(u":/Images/Images/options_icon.png"))
        self.label_20.setScaledContents(True)

        self.verticalLayout_46.addWidget(self.label_20, 0, Qt.AlignmentFlag.AlignHCenter)

        self.viewReservationDetailText = QLabel(self.action_viewReservationCard)
        self.viewReservationDetailText.setObjectName(u"viewReservationDetailText")
        self.viewReservationDetailText.setStyleSheet(u"qproperty-alignment: AlignCenter;\n"
"font: 500 9pt \"Inter 18pt\";")
        self.viewReservationDetailText.setWordWrap(True)

        self.verticalLayout_46.addWidget(self.viewReservationDetailText, 0, Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignTop)


        self.horizontalLayout_47.addWidget(self.action_viewReservationCard, 0, Qt.AlignmentFlag.AlignTop)

        self.action_addNoteCard = QWidget(self.content_9)
        self.action_addNoteCard.setObjectName(u"action_addNoteCard")
        self.action_addNoteCard.setMinimumSize(QSize(100, 0))
        self.action_addNoteCard.setMaximumSize(QSize(140, 16777215))
        self.action_addNoteCard.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.action_addNoteCard.setStyleSheet(u"#action_addNoteCard{\n"
"	color: #F1EEFF;\n"
"    font-size: 14px;\n"
"    font-weight: 600;\n"
"    border-radius: 14px;\n"
"    padding: 12px;\n"
"	 background-color: qlineargradient(x1:0, y1:0, x2:0.6, y2:1,\n"
"        stop:0 rgba(18, 58, 148, 215),\n"
"        stop:0.5 rgba(16, 40, 118, 200),\n"
"        stop:1 rgba(20, 30, 96, 185));\n"
"    border: 1px solid rgba(62, 124, 255, 130);\n"
"}\n"
"#action_addNoteCard:hover {\n"
"   background-color: qlineargradient(x1:0, y1:0, x2:0.6, y2:1,\n"
"        stop:0 rgba(28, 82, 196, 235),\n"
"        stop:0.5 rgba(24, 58, 156, 225),\n"
"        stop:1 rgba(28, 42, 126, 210));\n"
"    border: 1px solid rgba(100, 160, 255, 230);\n"
"}\n"
"\n"
"#action_addNoteCard *{\n"
"	background-color : transparent;\n"
"}")
        self.verticalLayout_47 = QVBoxLayout(self.action_addNoteCard)
        self.verticalLayout_47.setSpacing(10)
        self.verticalLayout_47.setObjectName(u"verticalLayout_47")
        self.verticalLayout_47.setContentsMargins(20, 10, 20, 10)
        self.label_70 = QLabel(self.action_addNoteCard)
        self.label_70.setObjectName(u"label_70")
        self.label_70.setMaximumSize(QSize(30, 30))
        self.label_70.setPixmap(QPixmap(u":/Images/Images/addFile_icon.png"))
        self.label_70.setScaledContents(True)

        self.verticalLayout_47.addWidget(self.label_70, 0, Qt.AlignmentFlag.AlignHCenter)

        self.viewReservationDetailText_2 = QLabel(self.action_addNoteCard)
        self.viewReservationDetailText_2.setObjectName(u"viewReservationDetailText_2")
        self.viewReservationDetailText_2.setStyleSheet(u"qproperty-alignment: AlignCenter;\n"
"font: 500 9pt \"Inter 18pt\";")
        self.viewReservationDetailText_2.setWordWrap(True)

        self.verticalLayout_47.addWidget(self.viewReservationDetailText_2, 0, Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignTop)


        self.horizontalLayout_47.addWidget(self.action_addNoteCard, 0, Qt.AlignmentFlag.AlignTop)

        self.action_addNoteCard_2 = QWidget(self.content_9)
        self.action_addNoteCard_2.setObjectName(u"action_addNoteCard_2")
        self.action_addNoteCard_2.setMinimumSize(QSize(100, 0))
        self.action_addNoteCard_2.setMaximumSize(QSize(140, 16777215))
        self.action_addNoteCard_2.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.action_addNoteCard_2.setStyleSheet(u"#action_addNoteCard_2{\n"
"	color: #F1EEFF;\n"
"    font-size: 14px;\n"
"    font-weight: 600;\n"
"    border-radius: 14px;\n"
"    padding: 12px;\n"
"	 background-color: qlineargradient(x1:0, y1:0, x2:0.6, y2:1,\n"
"        stop:0 rgba(72, 28, 190, 215),\n"
"        stop:0.5 rgba(52, 20, 148, 200),\n"
"        stop:1 rgba(40, 18, 112, 185));\n"
"    border: 1px solid rgba(132, 88, 255, 120);\n"
"}\n"
"#action_addNoteCard_2:hover {\n"
"    background-color: qlineargradient(x1:0, y1:0, x2:0.6, y2:1,\n"
"        stop:0 rgba(98, 46, 232, 235),\n"
"        stop:0.5 rgba(70, 30, 184, 225),\n"
"        stop:1 rgba(52, 24, 140, 210));\n"
"    border: 1px solid rgba(165, 128, 255, 230);\n"
"}\n"
"\n"
"#action_addNoteCard_2 *{\n"
"	background-color : transparent;\n"
"}")
        self.verticalLayout_51 = QVBoxLayout(self.action_addNoteCard_2)
        self.verticalLayout_51.setSpacing(10)
        self.verticalLayout_51.setObjectName(u"verticalLayout_51")
        self.verticalLayout_51.setContentsMargins(20, 10, 20, 10)
        self.label_73 = QLabel(self.action_addNoteCard_2)
        self.label_73.setObjectName(u"label_73")
        self.label_73.setMaximumSize(QSize(30, 30))
        self.label_73.setPixmap(QPixmap(u":/Images/Images/printer_icon.png"))
        self.label_73.setScaledContents(True)

        self.verticalLayout_51.addWidget(self.label_73, 0, Qt.AlignmentFlag.AlignHCenter)

        self.viewReservationDetailText_3 = QLabel(self.action_addNoteCard_2)
        self.viewReservationDetailText_3.setObjectName(u"viewReservationDetailText_3")
        self.viewReservationDetailText_3.setStyleSheet(u"qproperty-alignment: AlignCenter;\n"
"font: 500 9pt \"Inter 18pt\";")
        self.viewReservationDetailText_3.setWordWrap(True)

        self.verticalLayout_51.addWidget(self.viewReservationDetailText_3, 0, Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignTop)


        self.horizontalLayout_47.addWidget(self.action_addNoteCard_2, 0, Qt.AlignmentFlag.AlignTop)


        self.verticalLayout_13.addWidget(self.content_9)

        self.saveReservationBtn = QWidget(self.quickActionsCard)
        self.saveReservationBtn.setObjectName(u"saveReservationBtn")
        sizePolicy1.setHeightForWidth(self.saveReservationBtn.sizePolicy().hasHeightForWidth())
        self.saveReservationBtn.setSizePolicy(sizePolicy1)
        self.saveReservationBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.saveReservationBtn.setStyleSheet(u"#saveReservationBtn{\n"
"	background-color: qlineargradient(x1:0, y1:0, x2:1, y2:1,\n"
"                                      stop:0    #8C5CFA,\n"
"                                      stop:0.15 #8553FB,\n"
"                                      stop:0.30 #7144F8,\n"
"                                      stop:0.45 #4F2DD8,\n"
"                                      stop:0.58 #3E22B8,\n"
"                                      stop:0.70 #4C2BD3,\n"
"                                      stop:0.85 #6B3CF6,\n"
"                                      stop:1    #8049FE);\n"
"    border: 1px solid #7A52F0;\n"
"    border-radius: 16px;\n"
"}\n"
"\n"
"#saveReservationBtn:hover{\n"
"background-color: qlineargradient(x1:0, y1:0, x2:1, y2:1,\n"
"                                      stop:0    #9B6DFF,\n"
"                                      stop:0.15 #9462FF,\n"
"                                      stop:0.30 #8254FF,\n"
"                                      stop:0.45 #5F3CEA,\n"
"                                    "
                        "  stop:0.58 #4D30CB,\n"
"                                      stop:0.70 #5B3AE6,\n"
"                                      stop:0.85 #7A4CFF,\n"
"                                      stop:1    #905AFF);\n"
"    border: 1px solid #A07CFF;\n"
"}")
        self.horizontalLayout_44 = QHBoxLayout(self.saveReservationBtn)
        self.horizontalLayout_44.setSpacing(0)
        self.horizontalLayout_44.setObjectName(u"horizontalLayout_44")
        self.horizontalLayout_44.setContentsMargins(15, 5, 15, 5)
        self.widget_36 = QWidget(self.saveReservationBtn)
        self.widget_36.setObjectName(u"widget_36")
        sizePolicy1.setHeightForWidth(self.widget_36.sizePolicy().hasHeightForWidth())
        self.widget_36.setSizePolicy(sizePolicy1)
        self.horizontalLayout_46 = QHBoxLayout(self.widget_36)
        self.horizontalLayout_46.setObjectName(u"horizontalLayout_46")
        self.horizontalLayout_46.setContentsMargins(0, 0, 0, 0)
        self.label_63 = QLabel(self.widget_36)
        self.label_63.setObjectName(u"label_63")
        self.label_63.setMinimumSize(QSize(50, 50))
        self.label_63.setMaximumSize(QSize(50, 50))
        self.label_63.setStyleSheet(u"padding : 10px;\n"
"background-color : rgba(107, 180, 254, 20);\n"
"border : 1px solid rgba(107, 180, 254, 20);\n"
"border-radius : 25px")
        self.label_63.setPixmap(QPixmap(u":/Images/Images/check3_icon.png"))
        self.label_63.setScaledContents(True)
        self.label_63.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_46.addWidget(self.label_63, 0, Qt.AlignmentFlag.AlignTop)

        self.widget_38 = QWidget(self.widget_36)
        self.widget_38.setObjectName(u"widget_38")
        self.widget_38.setStyleSheet(u"")
        self.verticalLayout_45 = QVBoxLayout(self.widget_38)
        self.verticalLayout_45.setSpacing(0)
        self.verticalLayout_45.setObjectName(u"verticalLayout_45")
        self.verticalLayout_45.setContentsMargins(13, 0, 0, 0)
        self.label_64 = QLabel(self.widget_38)
        self.label_64.setObjectName(u"label_64")
        self.label_64.setStyleSheet(u"font: 600 14pt \"Inter 24pt\";")

        self.verticalLayout_45.addWidget(self.label_64, 0, Qt.AlignmentFlag.AlignLeft)

        self.label_66 = QLabel(self.widget_38)
        self.label_66.setObjectName(u"label_66")
        self.label_66.setStyleSheet(u"font: 9pt \"Inter 24pt\";\n"
"color:#ddd")

        self.verticalLayout_45.addWidget(self.label_66)


        self.horizontalLayout_46.addWidget(self.widget_38, 0, Qt.AlignmentFlag.AlignVCenter)


        self.horizontalLayout_44.addWidget(self.widget_36)

        self.pushButton_17 = QPushButton(self.saveReservationBtn)
        self.pushButton_17.setObjectName(u"pushButton_17")
        self.pushButton_17.setStyleSheet(u"border : none;")
        icon22 = QIcon()
        icon22.addFile(u":/Images/Images/rightAngle_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton_17.setIcon(icon22)
        self.pushButton_17.setIconSize(QSize(20, 20))

        self.horizontalLayout_44.addWidget(self.pushButton_17, 0, Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignVCenter)


        self.verticalLayout_13.addWidget(self.saveReservationBtn)


        self.verticalLayout_12.addWidget(self.quickActionsCard, 0, Qt.AlignmentFlag.AlignBottom)


        self.horizontalLayout_40.addWidget(self.block2)


        self.horizontalLayout_9.addWidget(self.widget)


        self.retranslateUi(Form)

        self.stackedCameraStatus.setCurrentIndex(0)
        self.stackedImageDetection.setCurrentIndex(1)
        self.stackedStatusBadge.setCurrentIndex(0)
        self.stackedDetectedFacesList_2.setCurrentIndex(1)
        self.stackedGuestInfo_2.setCurrentIndex(0)
        self.stackedGuestInfo_3.setCurrentIndex(1)
        self.stackedReservationInfo.setCurrentIndex(1)
        self.stackedCameraStatus_2.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.label_17.setText("")
        self.searchClientTitle.setText(QCoreApplication.translate("Form", u"Live Camera - Face Recognition", None))
        self.searchClientDescription.setText(QCoreApplication.translate("Form", u"Detect and identify guests using the camera", None))
        self.pushButton_5.setText(QCoreApplication.translate("Form", u"Live", None))
        self.pushButton_16.setText(QCoreApplication.translate("Form", u"Camera : Off", None))
        self.uploadFileButton.setText("")
        self.pushButton_6.setText("")
        self.faceStatusBadge_detected.setText(QCoreApplication.translate("Form", u"   Face detected", None))
        self.faceStatusBadge_NoDetected.setText(QCoreApplication.translate("Form", u"  No Face detected", None))
        self.closeCamBtn.setText("")
        self.label_3.setText("")
        self.label_4.setText(QCoreApplication.translate("Form", u"Camera is currently off", None))
        self.label_5.setText(QCoreApplication.translate("Form", u"Click the button bellow to activate the camera", None))
        self.turnOnCameraBtn.setText(QCoreApplication.translate("Form", u"  Turn on Camera", None))
        self.label_71.setText("")
        self.label_72.setText(QCoreApplication.translate("Form", u"Detected Faces", None))
        self.facesNumber_2.setText(QCoreApplication.translate("Form", u" 0 Face", None))
        self.pushButton_2.setText(QCoreApplication.translate("Form", u"  Add Guest manually", None))
        self.label_15.setText("")
        self.label_16.setText(QCoreApplication.translate("Form", u"No faces detected yet", None))
        self.label_18.setText(QCoreApplication.translate("Form", u"Insert an image or use the camera", None))
        self.label_26.setText("")
        self.label_30.setText(QCoreApplication.translate("Form", u"Guest Information", None))
        self.label_22.setText(QCoreApplication.translate("Form", u"Details for each guest", None))
        self.pushButton_13.setText(QCoreApplication.translate("Form", u"Edit Info", None))
        self.avatarSelectedGuest.setText("")
        self.label.setText(QCoreApplication.translate("Form", u"Full Name", None))
        self.guestInfo_fullName.setText(QCoreApplication.translate("Form", u"  Haider Haj Ali", None))
        self.label_19.setText(QCoreApplication.translate("Form", u"Email", None))
        self.guestInfo_email.setText(QCoreApplication.translate("Form", u"  haider@gmail.com", None))
        self.label_6.setText(QCoreApplication.translate("Form", u"Phone", None))
        self.guestInfo_phone.setText(QCoreApplication.translate("Form", u"  +216 55 125 458", None))
        self.label_8.setText(QCoreApplication.translate("Form", u"Passport", None))
        self.guestInfo_passport.setText(QCoreApplication.translate("Form", u"  A12875", None))
        self.label_7.setText(QCoreApplication.translate("Form", u"Notes", None))
        self.guestInfo_notes.setText("")
        self.label_12.setText("")
        self.label_13.setText(QCoreApplication.translate("Form", u"No Guest Selected", None))
        self.label_14.setText(QCoreApplication.translate("Form", u"Insert a photo to recognize the guest and view their information", None))
        self.label_31.setText("")
        self.label_32.setText(QCoreApplication.translate("Form", u"Room & Stay Summary", None))
        self.label_23.setText(QCoreApplication.translate("Form", u"Reservation Overview", None))
        self.roomImage.setText("")
        self.pushButton_18.setText(QCoreApplication.translate("Form", u"  Delux Room", None))
        self.pushButton_19.setText(QCoreApplication.translate("Form", u"  4 Guests", None))
        self.pushButton_20.setText(QCoreApplication.translate("Form", u"  Apr 28 - Apr 30, 2026", None))
        self.pushButton_8.setText(QCoreApplication.translate("Form", u"  Non-Smoking", None))
        self.label_33.setText("")
        self.label_36.setText(QCoreApplication.translate("Form", u"No Room Selected", None))
        self.label_43.setText(QCoreApplication.translate("Form", u"Select a room to view room details and reservation information", None))
        self.label_24.setText("")
        self.label_25.setText(QCoreApplication.translate("Form", u"Reservation Information", None))
        self.pushButton_10.setText(QCoreApplication.translate("Form", u"Edit  ", None))
        self.pushButton_7.setText(QCoreApplication.translate("Form", u"Confirmed", None))
        self.pushButton_21.setText(QCoreApplication.translate("Form", u"Camera : Off", None))
        self.reservationInfo_ID.setText(QCoreApplication.translate("Form", u" Reservation #R-2026-0428-001", None))
        self.reservationInfo_CheckIn.setText(QCoreApplication.translate("Form", u"CheckIn", None))
        self.reservationInfo_CheckOut.setText(QCoreApplication.translate("Form", u"CheckOut", None))
        self.reservationInfo_Notes.setText(QCoreApplication.translate("Form", u"Notes", None))
        self.label_27.setText("")
        self.label_34.setText(QCoreApplication.translate("Form", u"Adults", None))
        self.reservationInfo_adults.setText(QCoreApplication.translate("Form", u"2 Poeple", None))
        self.label_40.setText("")
        self.label_41.setText(QCoreApplication.translate("Form", u"Children", None))
        self.reservationInfo_children.setText(QCoreApplication.translate("Form", u"3 Poeple", None))
        self.turnOnCameraBtn_2.setText(QCoreApplication.translate("Form", u"  Edit", None))
        self.turnOnCameraBtn_3.setText(QCoreApplication.translate("Form", u"  Print", None))
        self.cancelReservationBtn.setText(QCoreApplication.translate("Form", u"  Cancel", None))
        self.label_9.setText("")
        self.label_10.setText(QCoreApplication.translate("Form", u"No Reservation Selected", None))
        self.label_11.setText(QCoreApplication.translate("Form", u"Select or create a reservation to view and edit their information", None))
        self.createReservationBtn.setText(QCoreApplication.translate("Form", u" Create Reservation", None))
        self.label_20.setText("")
        self.viewReservationDetailText.setText(QCoreApplication.translate("Form", u"Room preferences", None))
        self.label_70.setText("")
        self.viewReservationDetailText_2.setText(QCoreApplication.translate("Form", u"Add Note", None))
        self.label_73.setText("")
        self.viewReservationDetailText_3.setText(QCoreApplication.translate("Form", u"Add Note", None))
        self.label_63.setText("")
        self.label_64.setText(QCoreApplication.translate("Form", u"Confirm Reservation", None))
        self.label_66.setText(QCoreApplication.translate("Form", u"Save the reservation", None))
        self.pushButton_17.setText("")
    # retranslateUi

