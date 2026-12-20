# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'ClientSearchPage.ui'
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
    QLineEdit, QPushButton, QScrollArea, QSizePolicy,
    QStackedWidget, QVBoxLayout, QWidget)

from UI.components.Custom_Buttons import (ClickableWidget, HoverCollapsedButton)
from UI.components.Custom_Widget_Background import (CustomCameraFrameBackground, CustomResultCameraDetectionBackground, CustomSecurityFrameBackground, CustomWaitingCameraDetectionBackground)
from . import ClientSearchPage_Resources_rc

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(1243, 701)
        self.horizontalLayout_11 = QHBoxLayout(Form)
        self.horizontalLayout_11.setObjectName(u"horizontalLayout_11")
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
        self.verticalLayout_38 = QVBoxLayout(self.block1)
        self.verticalLayout_38.setObjectName(u"verticalLayout_38")
        self.verticalLayout_38.setContentsMargins(-1, 0, 0, 0)
        self.searchClientCameraBox = QFrame(self.block1)
        self.searchClientCameraBox.setObjectName(u"searchClientCameraBox")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.searchClientCameraBox.sizePolicy().hasHeightForWidth())
        self.searchClientCameraBox.setSizePolicy(sizePolicy1)
        self.searchClientCameraBox.setMinimumSize(QSize(782, 486))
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
        self.horizontalLayout_17.setObjectName(u"horizontalLayout_17")
        self.pushButton_5 = QPushButton(self.widget_20)
        self.pushButton_5.setObjectName(u"pushButton_5")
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

        self.horizontalLayout_17.addWidget(self.pushButton_5)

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
        icon1 = QIcon()
        icon1.addFile(u":/Images/Images/upload2_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.uploadFileButton.setIcon(icon1)

        self.horizontalLayout_17.addWidget(self.uploadFileButton)

        self.pushButton_6 = QPushButton(self.widget_20)
        self.pushButton_6.setObjectName(u"pushButton_6")
        self.pushButton_6.setStyleSheet(u"background-color :#22216e;\n"
"padding : 8px;\n"
"border-radius : 15px")
        icon2 = QIcon()
        icon2.addFile(u":/Images/Images/settings_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton_6.setIcon(icon2)

        self.horizontalLayout_17.addWidget(self.pushButton_6)


        self.horizontalLayout_13.addWidget(self.widget_20, 0, Qt.AlignmentFlag.AlignRight)


        self.verticalLayout_16.addWidget(self.header_recentActivity_3, 0, Qt.AlignmentFlag.AlignTop)

        self.content_3 = QWidget(self.searchClientCameraBox)
        self.content_3.setObjectName(u"content_3")
        sizePolicy1.setHeightForWidth(self.content_3.sizePolicy().hasHeightForWidth())
        self.content_3.setSizePolicy(sizePolicy1)
        self.content_3.setMinimumSize(QSize(812, 409))
        self.content_3.setStyleSheet(u"")
        self.horizontalLayout_18 = QHBoxLayout(self.content_3)
        self.horizontalLayout_18.setSpacing(10)
        self.horizontalLayout_18.setObjectName(u"horizontalLayout_18")
        self.horizontalLayout_18.setContentsMargins(-1, -1, 9, -1)
        self.stackedImageDetection = QStackedWidget(self.content_3)
        self.stackedImageDetection.setObjectName(u"stackedImageDetection")
        self.ImageInsertedPage = QWidget()
        self.ImageInsertedPage.setObjectName(u"ImageInsertedPage")
        self.verticalLayout_8 = QVBoxLayout(self.ImageInsertedPage)
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.camera_frame = CustomCameraFrameBackground(self.ImageInsertedPage)
        self.camera_frame.setObjectName(u"camera_frame")
        sizePolicy.setHeightForWidth(self.camera_frame.sizePolicy().hasHeightForWidth())
        self.camera_frame.setSizePolicy(sizePolicy)
        self.camera_frame.setMinimumSize(QSize(450, 350))
        self.camera_frame.setStyleSheet(u"#camera_frame{\n"
"	margin-right : 20px;\n"
"\n"
"}")
        self.horizontalLayout_22 = QHBoxLayout(self.camera_frame)
        self.horizontalLayout_22.setObjectName(u"horizontalLayout_22")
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
        icon3 = QIcon()
        icon3.addFile(u":/Images/Images/check2_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.faceStatusBadge_detected.setIcon(icon3)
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
        icon4 = QIcon()
        icon4.addFile(u":/Images/Images/xCircle_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.faceStatusBadge_NoDetected.setIcon(icon4)
        self.faceStatusBadge_NoDetected.setIconSize(QSize(20, 20))

        self.verticalLayout_7.addWidget(self.faceStatusBadge_NoDetected)

        self.stackedStatusBadge.addWidget(self.noDetectedPage)

        self.horizontalLayout_22.addWidget(self.stackedStatusBadge, 0, Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)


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
"\n"
"background-color: qlineargradient(x1:0, y1:0, x2:1, y2:1,\n"
"                                      stop:0    #131E54,\n"
"                                      stop:0.5  #15215E,\n"
"                                      stop:0.75 #17256F,\n"
"                                      stop:0.9  #1C329C,\n"
"                                      stop:1    #2B4EE6);\n"
"    border: 1px dashed #3F66BF;\n"
"    border-radius: 22px;\n"
"}")
        self.verticalLayout_14 = QVBoxLayout(self.noImageDetectedFrame)
        self.verticalLayout_14.setObjectName(u"verticalLayout_14")
        self.verticalLayout_14.setContentsMargins(-1, 25, -1, -1)
        self.widget_4 = QWidget(self.noImageDetectedFrame)
        self.widget_4.setObjectName(u"widget_4")
        self.verticalLayout_9 = QVBoxLayout(self.widget_4)
        self.verticalLayout_9.setSpacing(0)
        self.verticalLayout_9.setObjectName(u"verticalLayout_9")
        self.label_3 = QLabel(self.widget_4)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setMinimumSize(QSize(229, 150))
        self.label_3.setMaximumSize(QSize(229, 150))
        self.label_3.setPixmap(QPixmap(u":/Images/Images/bigCamera_icon.png"))
        self.label_3.setScaledContents(True)

        self.verticalLayout_9.addWidget(self.label_3, 0, Qt.AlignmentFlag.AlignHCenter)

        self.widget_5 = QWidget(self.widget_4)
        self.widget_5.setObjectName(u"widget_5")
        self.verticalLayout_10 = QVBoxLayout(self.widget_5)
        self.verticalLayout_10.setSpacing(0)
        self.verticalLayout_10.setObjectName(u"verticalLayout_10")
        self.label_4 = QLabel(self.widget_5)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setStyleSheet(u"font: 800 19pt \"Inter 24pt 24pt ExtraBold\";")

        self.verticalLayout_10.addWidget(self.label_4, 0, Qt.AlignmentFlag.AlignHCenter)

        self.label_5 = QLabel(self.widget_5)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setMinimumSize(QSize(280, 50))
        self.label_5.setMaximumSize(QSize(280, 16777215))
        self.label_5.setStyleSheet(u"qproperty-alignment: AlignCenter;\n"
"color : #a2abef;\n"
"font-size : 13px;\n"
"font-weight : 600")
        self.label_5.setWordWrap(True)

        self.verticalLayout_10.addWidget(self.label_5)


        self.verticalLayout_9.addWidget(self.widget_5)

        self.uploadFileButton_2 = QPushButton(self.widget_4)
        self.uploadFileButton_2.setObjectName(u"uploadFileButton_2")
        self.uploadFileButton_2.setMinimumSize(QSize(150, 35))
        self.uploadFileButton_2.setMaximumSize(QSize(250, 16777215))
        self.uploadFileButton_2.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.uploadFileButton_2.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.uploadFileButton_2.setStyleSheet(u" background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0,\n"
"                                      stop:0   #2C1996,\n"
"                                      stop:0.5 #291A93,\n"
"                                      stop:0.75 #231F99,\n"
"                                      stop:1   #1B25A2);\n"
"    border: 1px solid #4430BC;\n"
"    border-radius: 15px; \n"
"    color: #E2DEF4;\n"
"font: 500 10pt \"Inter 18pt\";\n"
"	padding : 3px 5px\n"
"")
        icon5 = QIcon()
        icon5.addFile(u":/Images/Images/photoCamera_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.uploadFileButton_2.setIcon(icon5)
        self.uploadFileButton_2.setIconSize(QSize(20, 20))

        self.verticalLayout_9.addWidget(self.uploadFileButton_2, 0, Qt.AlignmentFlag.AlignHCenter)


        self.verticalLayout_14.addWidget(self.widget_4, 0, Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignTop)


        self.horizontalLayout_8.addWidget(self.noImageDetectedFrame)

        self.stackedImageDetection.addWidget(self.NoImageInsertedPage)

        self.horizontalLayout_18.addWidget(self.stackedImageDetection)

        self.stackedRecognitionResult = QStackedWidget(self.content_3)
        self.stackedRecognitionResult.setObjectName(u"stackedRecognitionResult")
        self.stackedRecognitionResult.setMinimumSize(QSize(0, 0))
        self.recognizedResultPage = QWidget()
        self.recognizedResultPage.setObjectName(u"recognizedResultPage")
        self.horizontalLayout_2 = QHBoxLayout(self.recognizedResultPage)
        self.horizontalLayout_2.setSpacing(0)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(0, 22, 0, 0)
        self.result_detection_camera = CustomResultCameraDetectionBackground(self.recognizedResultPage)
        self.result_detection_camera.setObjectName(u"result_detection_camera")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Expanding)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.result_detection_camera.sizePolicy().hasHeightForWidth())
        self.result_detection_camera.setSizePolicy(sizePolicy2)
        self.result_detection_camera.setMinimumSize(QSize(260, 113))
        self.result_detection_camera.setMaximumSize(QSize(260, 999999))
        self.result_detection_camera.setStyleSheet(u"#result_detection_camera{\n"
"\n"
"}")
        self.verticalLayout_21 = QVBoxLayout(self.result_detection_camera)
        self.verticalLayout_21.setObjectName(u"verticalLayout_21")
        self.verticalLayout_21.setContentsMargins(0, 10, 0, 0)
        self.content_4 = QWidget(self.result_detection_camera)
        self.content_4.setObjectName(u"content_4")
        self.verticalLayout_17 = QVBoxLayout(self.content_4)
        self.verticalLayout_17.setObjectName(u"verticalLayout_17")
        self.verticalLayout_17.setContentsMargins(0, 20, 0, 0)
        self.label_21 = QLabel(self.content_4)
        self.label_21.setObjectName(u"label_21")
        self.label_21.setMinimumSize(QSize(100, 100))
        self.label_21.setMaximumSize(QSize(150, 130))
        self.label_21.setPixmap(QPixmap(u":/Images/Images/neonChecked_icon.png"))
        self.label_21.setScaledContents(True)

        self.verticalLayout_17.addWidget(self.label_21, 0, Qt.AlignmentFlag.AlignHCenter)

        self.label_22 = QLabel(self.content_4)
        self.label_22.setObjectName(u"label_22")
        self.label_22.setStyleSheet(u"font: 700 17pt \"Inter 28pt 28pt SemiBold\";\n"
"color : rgb(204, 244, 239);")

        self.verticalLayout_17.addWidget(self.label_22, 0, Qt.AlignmentFlag.AlignHCenter)

        self.label_23 = QLabel(self.content_4)
        self.label_23.setObjectName(u"label_23")
        self.label_23.setStyleSheet(u"color : #c8efea;\n"
"font-size : 13px;\n"
"font-weight : 500")

        self.verticalLayout_17.addWidget(self.label_23, 0, Qt.AlignmentFlag.AlignHCenter)


        self.verticalLayout_21.addWidget(self.content_4, 0, Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignTop)


        self.horizontalLayout_2.addWidget(self.result_detection_camera)

        self.stackedRecognitionResult.addWidget(self.recognizedResultPage)
        self.unRecognizedResultPage = QWidget()
        self.unRecognizedResultPage.setObjectName(u"unRecognizedResultPage")
        self.unRecognizedResultPage.setMinimumSize(QSize(250, 0))
        self.horizontalLayout_3 = QHBoxLayout(self.unRecognizedResultPage)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.horizontalLayout_3.setContentsMargins(0, -1, 0, -1)
        self.result_detection_camera_2 = QWidget(self.unRecognizedResultPage)
        self.result_detection_camera_2.setObjectName(u"result_detection_camera_2")
        sizePolicy2.setHeightForWidth(self.result_detection_camera_2.sizePolicy().hasHeightForWidth())
        self.result_detection_camera_2.setSizePolicy(sizePolicy2)
        self.result_detection_camera_2.setMinimumSize(QSize(122, 150))
        self.result_detection_camera_2.setStyleSheet(u"#result_detection_camera_2{\n"
"background-color: qradialgradient(cx:0, cy:0, radius:1.2, fx:0, fy:0,\n"
"                                      stop:0 #321230,\n"
"                                      stop:0.2 #241131,\n"
"                                      stop:0.45 #121032,\n"
"                                      stop:0.7 #0F0F31,\n"
"                                      stop:1 #0C0F2D);\n"
"    border: 1px solid #43339A;\n"
"    border-radius: 16px;\n"
"}")
        self.verticalLayout_24 = QVBoxLayout(self.result_detection_camera_2)
        self.verticalLayout_24.setSpacing(10)
        self.verticalLayout_24.setObjectName(u"verticalLayout_24")
        self.verticalLayout_24.setContentsMargins(9, -1, -1, 2)
        self.content_8 = QWidget(self.result_detection_camera_2)
        self.content_8.setObjectName(u"content_8")
        self.verticalLayout_20 = QVBoxLayout(self.content_8)
        self.verticalLayout_20.setObjectName(u"verticalLayout_20")
        self.verticalLayout_20.setContentsMargins(0, 5, 0, 0)
        self.label_2 = QLabel(self.content_8)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setMinimumSize(QSize(100, 100))
        self.label_2.setMaximumSize(QSize(100, 100))
        self.label_2.setStyleSheet(u"background-color: qradialgradient(cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5,\n"
"                                      stop:0 #FC314B,\n"
"                                      stop:0.48 #FC314B,\n"
"                                      stop:0.50 rgba(252, 49, 75, 90),\n"
"                                      stop:0.72 rgba(252, 49, 75, 65),\n"
"                                      stop:0.74 rgba(252, 49, 75, 35),\n"
"                                      stop:1 rgba(252, 49, 75, 0));\n"
"color: white;\n"
"font: bold 32px \"Segoe UI\";\n"
"qproperty-alignment: AlignCenter;\n"
"border: none;")

        self.verticalLayout_20.addWidget(self.label_2, 0, Qt.AlignmentFlag.AlignHCenter)

        self.label_31 = QLabel(self.content_8)
        self.label_31.setObjectName(u"label_31")
        self.label_31.setStyleSheet(u"font: 700 12pt \"Inter 28pt 28pt SemiBold\";\n"
"color : #fff;")

        self.verticalLayout_20.addWidget(self.label_31, 0, Qt.AlignmentFlag.AlignHCenter)

        self.label_32 = QLabel(self.content_8)
        self.label_32.setObjectName(u"label_32")
        self.label_32.setStyleSheet(u"color : #eee;\n"
"font-size : 11px;\n"
"font-weight : 500")

        self.verticalLayout_20.addWidget(self.label_32, 0, Qt.AlignmentFlag.AlignHCenter)


        self.verticalLayout_24.addWidget(self.content_8, 0, Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignTop)

        self.widget_2 = QWidget(self.result_detection_camera_2)
        self.widget_2.setObjectName(u"widget_2")
        self.verticalLayout_3 = QVBoxLayout(self.widget_2)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.label = QLabel(self.widget_2)
        self.label.setObjectName(u"label")
        self.label.setStyleSheet(u"color : rgb(195, 197, 247);\n"
"font-weight : 500")

        self.verticalLayout_3.addWidget(self.label)

        self.registreGuestButton = ClickableWidget(self.widget_2)
        self.registreGuestButton.setObjectName(u"registreGuestButton")
        sizePolicy3 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)
        sizePolicy3.setHorizontalStretch(0)
        sizePolicy3.setVerticalStretch(0)
        sizePolicy3.setHeightForWidth(self.registreGuestButton.sizePolicy().hasHeightForWidth())
        self.registreGuestButton.setSizePolicy(sizePolicy3)
        self.registreGuestButton.setMinimumSize(QSize(285, 0))
        self.registreGuestButton.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.registreGuestButton.setStyleSheet(u"#registreGuestButton {\n"
"   background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0,\n"
"                                      stop:0 #5A1FE6,\n"
"                                      stop:0.22 #3B19AA,\n"
"                                      stop:0.5 #301690,\n"
"                                      stop:0.75 #2A1D9C,\n"
"                                      stop:1 #213DCC);;\n"
"    border: 1px solid #6A3AE8;\n"
"    border-radius: 14px;\n"
"}\n"
"\n"
"#registreGuestButton:hover {\n"
"   background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0,\n"
"                                      stop:0 #6E3AF2,\n"
"                                      stop:0.22 #4C28C4,\n"
"                                      stop:0.5 #3F21A8,\n"
"                                      stop:0.75 #3629B4,\n"
"                                      stop:1 #2F52E0);\n"
"    border: 1px solid #8A5CF5;\n"
"}\n"
"\n"
"\n"
"#titleLabel {\n"
"    color: #FFFFFF;\n"
"    font: bold 16px \"Segoe UI\";\n"
"    background: transparent;\n"
""
                        "}\n"
"\n"
"#subtitleLabel {\n"
"    color: #D6D0FF;\n"
"    font: 13px \"Segoe UI\";\n"
"    background: transparent;\n"
"}\n"
"\n"
"#iconLabel {\n"
"    background-color: #4D24FC;\n"
"    border-radius: 16px;\n"
"}")
        self.horizontalLayout_45 = QHBoxLayout(self.registreGuestButton)
        self.horizontalLayout_45.setSpacing(20)
        self.horizontalLayout_45.setObjectName(u"horizontalLayout_45")
        self.horizontalLayout_45.setContentsMargins(10, 10, 10, 10)
        self.widget_43 = QWidget(self.registreGuestButton)
        self.widget_43.setObjectName(u"widget_43")
        sizePolicy3.setHeightForWidth(self.widget_43.sizePolicy().hasHeightForWidth())
        self.widget_43.setSizePolicy(sizePolicy3)
        self.horizontalLayout_48 = QHBoxLayout(self.widget_43)
        self.horizontalLayout_48.setSpacing(0)
        self.horizontalLayout_48.setObjectName(u"horizontalLayout_48")
        self.horizontalLayout_48.setContentsMargins(0, 0, 0, 0)
        self.iconLabel_3 = QLabel(self.widget_43)
        self.iconLabel_3.setObjectName(u"iconLabel_3")
        self.iconLabel_3.setMinimumSize(QSize(50, 50))
        self.iconLabel_3.setMaximumSize(QSize(50, 50))
        self.iconLabel_3.setStyleSheet(u"padding : 10px;\n"
"background-color : rgba(107, 180, 254, 20);\n"
"border : 1px solid rgba(107, 180, 254, 20);\n"
"border-radius : 25px")
        self.iconLabel_3.setPixmap(QPixmap(u":/Images/Images/addUser_icon.png"))
        self.iconLabel_3.setScaledContents(True)
        self.iconLabel_3.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_48.addWidget(self.iconLabel_3, 0, Qt.AlignmentFlag.AlignTop)

        self.widget_44 = QWidget(self.widget_43)
        self.widget_44.setObjectName(u"widget_44")
        self.widget_44.setStyleSheet(u"")
        self.verticalLayout_40 = QVBoxLayout(self.widget_44)
        self.verticalLayout_40.setSpacing(0)
        self.verticalLayout_40.setObjectName(u"verticalLayout_40")
        self.verticalLayout_40.setContentsMargins(13, 0, 0, 0)
        self.titleLabel_3 = QLabel(self.widget_44)
        self.titleLabel_3.setObjectName(u"titleLabel_3")
        self.titleLabel_3.setStyleSheet(u"font: 600 11pt \"Inter 24pt\";")

        self.verticalLayout_40.addWidget(self.titleLabel_3, 0, Qt.AlignmentFlag.AlignLeft)

        self.subtitleLabel_3 = QLabel(self.widget_44)
        self.subtitleLabel_3.setObjectName(u"subtitleLabel_3")
        self.subtitleLabel_3.setStyleSheet(u"font: 8pt \"Inter 24pt\";\n"
"font-weight:500;\n"
"color : rgb(195, 197, 247);")

        self.verticalLayout_40.addWidget(self.subtitleLabel_3)


        self.horizontalLayout_48.addWidget(self.widget_44, 0, Qt.AlignmentFlag.AlignVCenter)


        self.horizontalLayout_45.addWidget(self.widget_43, 0, Qt.AlignmentFlag.AlignLeft)

        self.pushButton_14 = QPushButton(self.registreGuestButton)
        self.pushButton_14.setObjectName(u"pushButton_14")
        self.pushButton_14.setStyleSheet(u"border : none;")
        icon6 = QIcon()
        icon6.addFile(u":/Images/Images/rightArrow2_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton_14.setIcon(icon6)
        self.pushButton_14.setIconSize(QSize(25, 25))

        self.horizontalLayout_45.addWidget(self.pushButton_14, 0, Qt.AlignmentFlag.AlignRight)


        self.verticalLayout_3.addWidget(self.registreGuestButton)

        self.createReservationButton = QWidget(self.widget_2)
        self.createReservationButton.setObjectName(u"createReservationButton")
        sizePolicy3.setHeightForWidth(self.createReservationButton.sizePolicy().hasHeightForWidth())
        self.createReservationButton.setSizePolicy(sizePolicy3)
        self.createReservationButton.setMinimumSize(QSize(285, 0))
        self.createReservationButton.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.createReservationButton.setStyleSheet(u"#createReservationButton {\n"
"    background-color: #13173e;\n"
"    border: 1px solid rgba(107, 180, 254, 20);\n"
"    border-radius: 14px;\n"
"}\n"
"\n"
"#createReservationButton:hover {\n"
"    background-color: #1a1f52;\n"
"  border-color: rgba(107, 180, 254, 0.5);\n"
"  box-shadow: 0 0 20px rgba(107, 180, 254, 0.15);\n"
"}\n"
"\n"
"#createReservationButton:pressed {\n"
"    background-color: #0F1232;\n"
"    border: 1px solid rgba(107, 180, 254, 60);\n"
"}\n"
"\n"
"#titleLabel {\n"
"    color: #FFFFFF;\n"
"    font: bold 16px \"Segoe UI\";\n"
"    background: transparent;\n"
"}\n"
"\n"
"#subtitleLabel {\n"
"    color: #D6D0FF;\n"
"    font: 13px \"Segoe UI\";\n"
"    background: transparent;\n"
"}\n"
"\n"
"#iconLabel {\n"
"    background-color: #4D24FC;\n"
"    border-radius: 16px;\n"
"}")
        self.horizontalLayout_39 = QHBoxLayout(self.createReservationButton)
        self.horizontalLayout_39.setSpacing(20)
        self.horizontalLayout_39.setObjectName(u"horizontalLayout_39")
        self.horizontalLayout_39.setContentsMargins(10, 10, 10, 10)
        self.widget_41 = QWidget(self.createReservationButton)
        self.widget_41.setObjectName(u"widget_41")
        sizePolicy3.setHeightForWidth(self.widget_41.sizePolicy().hasHeightForWidth())
        self.widget_41.setSizePolicy(sizePolicy3)
        self.horizontalLayout_47 = QHBoxLayout(self.widget_41)
        self.horizontalLayout_47.setSpacing(0)
        self.horizontalLayout_47.setObjectName(u"horizontalLayout_47")
        self.horizontalLayout_47.setContentsMargins(0, 0, 0, 0)
        self.iconLabel_2 = QLabel(self.widget_41)
        self.iconLabel_2.setObjectName(u"iconLabel_2")
        self.iconLabel_2.setMinimumSize(QSize(50, 50))
        self.iconLabel_2.setMaximumSize(QSize(50, 50))
        self.iconLabel_2.setStyleSheet(u"padding : 10px;\n"
"background-color : rgba(107, 180, 254, 20);\n"
"border : 1px solid rgba(107, 180, 254, 20);\n"
"border-radius : 25px")
        self.iconLabel_2.setPixmap(QPixmap(u":/Images/Images/booking_icon.png"))
        self.iconLabel_2.setScaledContents(True)
        self.iconLabel_2.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_47.addWidget(self.iconLabel_2, 0, Qt.AlignmentFlag.AlignTop)

        self.widget_42 = QWidget(self.widget_41)
        self.widget_42.setObjectName(u"widget_42")
        self.widget_42.setStyleSheet(u"")
        self.verticalLayout_37 = QVBoxLayout(self.widget_42)
        self.verticalLayout_37.setSpacing(0)
        self.verticalLayout_37.setObjectName(u"verticalLayout_37")
        self.verticalLayout_37.setContentsMargins(13, 0, 0, 0)
        self.titleLabel_2 = QLabel(self.widget_42)
        self.titleLabel_2.setObjectName(u"titleLabel_2")
        self.titleLabel_2.setStyleSheet(u"font: 600 11pt \"Inter 24pt\";")

        self.verticalLayout_37.addWidget(self.titleLabel_2, 0, Qt.AlignmentFlag.AlignLeft)

        self.subtitleLabel_2 = QLabel(self.widget_42)
        self.subtitleLabel_2.setObjectName(u"subtitleLabel_2")
        self.subtitleLabel_2.setStyleSheet(u"font: 8pt \"Inter 24pt\";\n"
"font-weight:500;\n"
"color : rgb(195, 197, 247);")

        self.verticalLayout_37.addWidget(self.subtitleLabel_2)


        self.horizontalLayout_47.addWidget(self.widget_42, 0, Qt.AlignmentFlag.AlignVCenter)


        self.horizontalLayout_39.addWidget(self.widget_41, 0, Qt.AlignmentFlag.AlignLeft)

        self.pushButton_13 = QPushButton(self.createReservationButton)
        self.pushButton_13.setObjectName(u"pushButton_13")
        self.pushButton_13.setStyleSheet(u"border : none;")
        self.pushButton_13.setIcon(icon6)
        self.pushButton_13.setIconSize(QSize(25, 25))

        self.horizontalLayout_39.addWidget(self.pushButton_13, 0, Qt.AlignmentFlag.AlignRight)


        self.verticalLayout_3.addWidget(self.createReservationButton)


        self.verticalLayout_24.addWidget(self.widget_2)


        self.horizontalLayout_3.addWidget(self.result_detection_camera_2)

        self.stackedRecognitionResult.addWidget(self.unRecognizedResultPage)
        self.page = QWidget()
        self.page.setObjectName(u"page")
        self.verticalLayout_12 = QVBoxLayout(self.page)
        self.verticalLayout_12.setObjectName(u"verticalLayout_12")
        self.WaitingInputCard = CustomWaitingCameraDetectionBackground(self.page)
        self.WaitingInputCard.setObjectName(u"WaitingInputCard")
        self.WaitingInputCard.setMinimumSize(QSize(270, 0))
        self.WaitingInputCard.setMaximumSize(QSize(300, 16777215))
        self.verticalLayout_13 = QVBoxLayout(self.WaitingInputCard)
        self.verticalLayout_13.setObjectName(u"verticalLayout_13")
        self.content = QWidget(self.WaitingInputCard)
        self.content.setObjectName(u"content")
        self.verticalLayout_11 = QVBoxLayout(self.content)
        self.verticalLayout_11.setObjectName(u"verticalLayout_11")
        self.label_6 = QLabel(self.content)
        self.label_6.setObjectName(u"label_6")
        self.label_6.setMaximumSize(QSize(150, 150))
        self.label_6.setPixmap(QPixmap(u":/Images/Images/fingerprint_icon.png"))
        self.label_6.setScaledContents(True)

        self.verticalLayout_11.addWidget(self.label_6, 0, Qt.AlignmentFlag.AlignHCenter)

        self.label_7 = QLabel(self.content)
        self.label_7.setObjectName(u"label_7")
        self.label_7.setStyleSheet(u"font: 700 15pt \"Inter 24pt 24pt ExtraBold\";")

        self.verticalLayout_11.addWidget(self.label_7, 0, Qt.AlignmentFlag.AlignHCenter)

        self.label_8 = QLabel(self.content)
        self.label_8.setObjectName(u"label_8")
        self.label_8.setMinimumSize(QSize(220, 0))
        self.label_8.setMaximumSize(QSize(250, 16777215))
        self.label_8.setStyleSheet(u"qproperty-alignment: AlignCenter;\n"
"font-weight : 500;\n"
"color : #ddd;\n"
"font-size : 12px")
        self.label_8.setWordWrap(True)

        self.verticalLayout_11.addWidget(self.label_8)


        self.verticalLayout_13.addWidget(self.content, 0, Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignTop)


        self.verticalLayout_12.addWidget(self.WaitingInputCard, 0, Qt.AlignmentFlag.AlignHCenter)

        self.stackedRecognitionResult.addWidget(self.page)

        self.horizontalLayout_18.addWidget(self.stackedRecognitionResult)


        self.verticalLayout_16.addWidget(self.content_3)


        self.verticalLayout_38.addWidget(self.searchClientCameraBox)

        self.widget_34 = QWidget(self.block1)
        self.widget_34.setObjectName(u"widget_34")
        self.horizontalLayout_46 = QHBoxLayout(self.widget_34)
        self.horizontalLayout_46.setSpacing(10)
        self.horizontalLayout_46.setObjectName(u"horizontalLayout_46")
        self.horizontalLayout_46.setContentsMargins(0, 10, 0, 0)
        self.detectedFacesCard = QFrame(self.widget_34)
        self.detectedFacesCard.setObjectName(u"detectedFacesCard")
        sizePolicy2.setHeightForWidth(self.detectedFacesCard.sizePolicy().hasHeightForWidth())
        self.detectedFacesCard.setSizePolicy(sizePolicy2)
        self.detectedFacesCard.setMinimumSize(QSize(400, 0))
        self.detectedFacesCard.setMaximumSize(QSize(400, 16777215))
        self.detectedFacesCard.setStyleSheet(u"QFrame#detectedFacesCard {\n"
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
        self.detectedFacesCard.setFrameShape(QFrame.Shape.StyledPanel)
        self.detectedFacesCard.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_26 = QVBoxLayout(self.detectedFacesCard)
        self.verticalLayout_26.setObjectName(u"verticalLayout_26")
        self.verticalLayout_26.setContentsMargins(-1, -1, -1, 0)
        self.header_recentActivity_4 = QWidget(self.detectedFacesCard)
        self.header_recentActivity_4.setObjectName(u"header_recentActivity_4")
        self.header_recentActivity_4.setStyleSheet(u"")
        self.horizontalLayout_36 = QHBoxLayout(self.header_recentActivity_4)
        self.horizontalLayout_36.setObjectName(u"horizontalLayout_36")
        self.horizontalLayout_36.setContentsMargins(-1, 0, -1, 0)
        self.widget_36 = QWidget(self.header_recentActivity_4)
        self.widget_36.setObjectName(u"widget_36")
        self.horizontalLayout_37 = QHBoxLayout(self.widget_36)
        self.horizontalLayout_37.setSpacing(15)
        self.horizontalLayout_37.setObjectName(u"horizontalLayout_37")
        self.horizontalLayout_37.setContentsMargins(-1, 0, -1, 0)
        self.label_63 = QLabel(self.widget_36)
        self.label_63.setObjectName(u"label_63")
        self.label_63.setMaximumSize(QSize(30, 30))
        self.label_63.setPixmap(QPixmap(u":/Images/Images/users3_icon.png"))
        self.label_63.setScaledContents(True)

        self.horizontalLayout_37.addWidget(self.label_63)

        self.label_64 = QLabel(self.widget_36)
        self.label_64.setObjectName(u"label_64")
        self.label_64.setStyleSheet(u"font-size : 16px")

        self.horizontalLayout_37.addWidget(self.label_64)


        self.horizontalLayout_36.addWidget(self.widget_36, 0, Qt.AlignmentFlag.AlignLeft)

        self.facesNumber = QPushButton(self.header_recentActivity_4)
        self.facesNumber.setObjectName(u"facesNumber")
        self.facesNumber.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.facesNumber.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.facesNumber.setStyleSheet(u"	background-color: #34188a;\n"
"    border: 1px solid rgba(233, 222, 107, 50);\n"
"    border-radius: 10px;\n"
"    color: #fff;\n"
"	font: 500 10pt \"Inter 18pt\";\n"
"	padding : 3px 5px\n"
"")
        icon7 = QIcon()
        icon7.addFile(u":/Images/Images/group_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.facesNumber.setIcon(icon7)
        self.facesNumber.setIconSize(QSize(20, 20))

        self.horizontalLayout_36.addWidget(self.facesNumber, 0, Qt.AlignmentFlag.AlignRight)


        self.verticalLayout_26.addWidget(self.header_recentActivity_4, 0, Qt.AlignmentFlag.AlignTop)

        self.stackedDetectedFacesList = QStackedWidget(self.detectedFacesCard)
        self.stackedDetectedFacesList.setObjectName(u"stackedDetectedFacesList")
        self.detectedListPage = QWidget()
        self.detectedListPage.setObjectName(u"detectedListPage")
        self.horizontalLayout_10 = QHBoxLayout(self.detectedListPage)
        self.horizontalLayout_10.setObjectName(u"horizontalLayout_10")
        self.widget_7 = QWidget(self.detectedListPage)
        self.widget_7.setObjectName(u"widget_7")
        self.horizontalLayout_9 = QHBoxLayout(self.widget_7)
        self.horizontalLayout_9.setSpacing(0)
        self.horizontalLayout_9.setObjectName(u"horizontalLayout_9")
        self.horizontalLayout_9.setContentsMargins(0, 0, 0, 0)
        self.scrollArea = QScrollArea(self.widget_7)
        self.scrollArea.setObjectName(u"scrollArea")
        self.scrollArea.setMaximumSize(QSize(16777215, 160))
        self.scrollArea.setWidgetResizable(True)
        self.detectedFaces_scrollArea_3 = QWidget()
        self.detectedFaces_scrollArea_3.setObjectName(u"detectedFaces_scrollArea_3")
        self.verticalLayout_30 = QVBoxLayout(self.detectedFaces_scrollArea_3)
        self.verticalLayout_30.setObjectName(u"verticalLayout_30")
        self.detectedFaces_layout_3 = QVBoxLayout()
        self.detectedFaces_layout_3.setSpacing(3)
        self.detectedFaces_layout_3.setObjectName(u"detectedFaces_layout_3")

        self.verticalLayout_30.addLayout(self.detectedFaces_layout_3)

        self.scrollArea.setWidget(self.detectedFaces_scrollArea_3)

        self.horizontalLayout_9.addWidget(self.scrollArea)


        self.horizontalLayout_10.addWidget(self.widget_7)

        self.stackedDetectedFacesList.addWidget(self.detectedListPage)
        self.detectedEmptyListPage = QWidget()
        self.detectedEmptyListPage.setObjectName(u"detectedEmptyListPage")
        self.horizontalLayout_12 = QHBoxLayout(self.detectedEmptyListPage)
        self.horizontalLayout_12.setObjectName(u"horizontalLayout_12")
        self.content_9 = QWidget(self.detectedEmptyListPage)
        self.content_9.setObjectName(u"content_9")
        self.verticalLayout_31 = QVBoxLayout(self.content_9)
        self.verticalLayout_31.setSpacing(2)
        self.verticalLayout_31.setObjectName(u"verticalLayout_31")
        self.label_12 = QLabel(self.content_9)
        self.label_12.setObjectName(u"label_12")
        self.label_12.setMaximumSize(QSize(76, 50))
        self.label_12.setPixmap(QPixmap(u":/Images/Images/usersGroup_icon.png"))
        self.label_12.setScaledContents(True)

        self.verticalLayout_31.addWidget(self.label_12, 0, Qt.AlignmentFlag.AlignHCenter)

        self.label_13 = QLabel(self.content_9)
        self.label_13.setObjectName(u"label_13")
        self.label_13.setStyleSheet(u"font: 12pt \"Inter 18pt\";\n"
"margin-top:5px")

        self.verticalLayout_31.addWidget(self.label_13, 0, Qt.AlignmentFlag.AlignHCenter)

        self.label_14 = QLabel(self.content_9)
        self.label_14.setObjectName(u"label_14")
        self.label_14.setMinimumSize(QSize(220, 0))
        self.label_14.setMaximumSize(QSize(250, 16777215))
        self.label_14.setStyleSheet(u"qproperty-alignment: AlignCenter;\n"
"font-weight : 500;\n"
"color : #a2abef;\n"
"font-size : 14px")
        self.label_14.setWordWrap(True)

        self.verticalLayout_31.addWidget(self.label_14, 0, Qt.AlignmentFlag.AlignHCenter)


        self.horizontalLayout_12.addWidget(self.content_9)

        self.stackedDetectedFacesList.addWidget(self.detectedEmptyListPage)

        self.verticalLayout_26.addWidget(self.stackedDetectedFacesList)


        self.horizontalLayout_46.addWidget(self.detectedFacesCard)

        self.quickActionsCard = QFrame(self.widget_34)
        self.quickActionsCard.setObjectName(u"quickActionsCard")
        sizePolicy2.setHeightForWidth(self.quickActionsCard.sizePolicy().hasHeightForWidth())
        self.quickActionsCard.setSizePolicy(sizePolicy2)
        self.quickActionsCard.setMinimumSize(QSize(100, 0))
        self.quickActionsCard.setMaximumSize(QSize(400, 16777215))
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
        self.verticalLayout_39 = QVBoxLayout(self.quickActionsCard)
        self.verticalLayout_39.setSpacing(0)
        self.verticalLayout_39.setObjectName(u"verticalLayout_39")
        self.verticalLayout_39.setContentsMargins(0, 0, 0, 0)
        self.header_recentActivity_5 = QWidget(self.quickActionsCard)
        self.header_recentActivity_5.setObjectName(u"header_recentActivity_5")
        self.header_recentActivity_5.setStyleSheet(u"")
        self.horizontalLayout_42 = QHBoxLayout(self.header_recentActivity_5)
        self.horizontalLayout_42.setObjectName(u"horizontalLayout_42")
        self.horizontalLayout_42.setContentsMargins(-1, 0, -1, 0)
        self.widget_38 = QWidget(self.header_recentActivity_5)
        self.widget_38.setObjectName(u"widget_38")
        self.horizontalLayout_43 = QHBoxLayout(self.widget_38)
        self.horizontalLayout_43.setSpacing(5)
        self.horizontalLayout_43.setObjectName(u"horizontalLayout_43")
        self.horizontalLayout_43.setContentsMargins(-1, -1, -1, 0)
        self.label_66 = QLabel(self.widget_38)
        self.label_66.setObjectName(u"label_66")
        self.label_66.setMaximumSize(QSize(40, 40))
        self.label_66.setPixmap(QPixmap(u":/Images/Images/quick_icon.png"))
        self.label_66.setScaledContents(True)

        self.horizontalLayout_43.addWidget(self.label_66)

        self.label_69 = QLabel(self.widget_38)
        self.label_69.setObjectName(u"label_69")
        self.label_69.setStyleSheet(u"font-size : 16px")

        self.horizontalLayout_43.addWidget(self.label_69)


        self.horizontalLayout_42.addWidget(self.widget_38, 0, Qt.AlignmentFlag.AlignLeft)


        self.verticalLayout_39.addWidget(self.header_recentActivity_5, 0, Qt.AlignmentFlag.AlignTop)

        self.content_7 = QWidget(self.quickActionsCard)
        self.content_7.setObjectName(u"content_7")
        sizePolicy2.setHeightForWidth(self.content_7.sizePolicy().hasHeightForWidth())
        self.content_7.setSizePolicy(sizePolicy2)
        self.content_7.setStyleSheet(u"")
        self.horizontalLayout_44 = QHBoxLayout(self.content_7)
        self.horizontalLayout_44.setObjectName(u"horizontalLayout_44")
        self.action_viewReservationCard = QWidget(self.content_7)
        self.action_viewReservationCard.setObjectName(u"action_viewReservationCard")
        self.action_viewReservationCard.setMaximumSize(QSize(140, 16777215))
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
        self.verticalLayout_41 = QVBoxLayout(self.action_viewReservationCard)
        self.verticalLayout_41.setSpacing(10)
        self.verticalLayout_41.setObjectName(u"verticalLayout_41")
        self.verticalLayout_41.setContentsMargins(20, 20, 20, 20)
        self.label_20 = QLabel(self.action_viewReservationCard)
        self.label_20.setObjectName(u"label_20")
        self.label_20.setMaximumSize(QSize(30, 30))
        self.label_20.setPixmap(QPixmap(u":/Images/Images/booking_icon.png"))
        self.label_20.setScaledContents(True)

        self.verticalLayout_41.addWidget(self.label_20, 0, Qt.AlignmentFlag.AlignHCenter)

        self.viewReservationDetailText = QLabel(self.action_viewReservationCard)
        self.viewReservationDetailText.setObjectName(u"viewReservationDetailText")
        self.viewReservationDetailText.setStyleSheet(u"qproperty-alignment: AlignCenter;\n"
"font: 500 9pt \"Inter 18pt\";")
        self.viewReservationDetailText.setWordWrap(True)

        self.verticalLayout_41.addWidget(self.viewReservationDetailText, 0, Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignTop)


        self.horizontalLayout_44.addWidget(self.action_viewReservationCard, 0, Qt.AlignmentFlag.AlignTop)

        self.action_addNoteCard = QWidget(self.content_7)
        self.action_addNoteCard.setObjectName(u"action_addNoteCard")
        self.action_addNoteCard.setMinimumSize(QSize(116, 0))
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
        self.verticalLayout_42 = QVBoxLayout(self.action_addNoteCard)
        self.verticalLayout_42.setSpacing(10)
        self.verticalLayout_42.setObjectName(u"verticalLayout_42")
        self.verticalLayout_42.setContentsMargins(20, 20, 20, 20)
        self.label_70 = QLabel(self.action_addNoteCard)
        self.label_70.setObjectName(u"label_70")
        self.label_70.setMaximumSize(QSize(30, 30))
        self.label_70.setPixmap(QPixmap(u":/Images/Images/addFile_icon.png"))
        self.label_70.setScaledContents(True)

        self.verticalLayout_42.addWidget(self.label_70, 0, Qt.AlignmentFlag.AlignHCenter)

        self.viewReservationDetailText_2 = QLabel(self.action_addNoteCard)
        self.viewReservationDetailText_2.setObjectName(u"viewReservationDetailText_2")
        self.viewReservationDetailText_2.setStyleSheet(u"qproperty-alignment: AlignCenter;\n"
"font: 500 9pt \"Inter 18pt\";")
        self.viewReservationDetailText_2.setWordWrap(True)

        self.verticalLayout_42.addWidget(self.viewReservationDetailText_2, 0, Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignTop)


        self.horizontalLayout_44.addWidget(self.action_addNoteCard, 0, Qt.AlignmentFlag.AlignTop)


        self.verticalLayout_39.addWidget(self.content_7, 0, Qt.AlignmentFlag.AlignLeft)


        self.horizontalLayout_46.addWidget(self.quickActionsCard)


        self.verticalLayout_38.addWidget(self.widget_34)


        self.horizontalLayout_40.addWidget(self.block1)

        self.block2 = QWidget(self.widget)
        self.block2.setObjectName(u"block2")
        sizePolicy1.setHeightForWidth(self.block2.sizePolicy().hasHeightForWidth())
        self.block2.setSizePolicy(sizePolicy1)
        self.block2.setMinimumSize(QSize(200, 0))
        self.verticalLayout_47 = QVBoxLayout(self.block2)
        self.verticalLayout_47.setSpacing(10)
        self.verticalLayout_47.setObjectName(u"verticalLayout_47")
        self.verticalLayout_47.setContentsMargins(-1, 0, 9, 0)
        self.guestInfo = QFrame(self.block2)
        self.guestInfo.setObjectName(u"guestInfo")
        sizePolicy3.setHeightForWidth(self.guestInfo.sizePolicy().hasHeightForWidth())
        self.guestInfo.setSizePolicy(sizePolicy3)
        self.guestInfo.setMinimumSize(QSize(350, 495))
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
        self.label_24.setPixmap(QPixmap(u":/Images/Images/group_icon.png"))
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
        icon8 = QIcon()
        icon8.addFile(u":/Images/Images/rightArrow_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton_10.setIcon(icon8)
        self.pushButton_10.setIconSize(QSize(12, 12))

        self.horizontalLayout_27.addWidget(self.pushButton_10, 0, Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)


        self.verticalLayout_22.addWidget(self.guestInfoHeader, 0, Qt.AlignmentFlag.AlignTop)

        self.stackedGuestInfo = QStackedWidget(self.guestInfo)
        self.stackedGuestInfo.setObjectName(u"stackedGuestInfo")
        self.guestInfoShowPage = QWidget()
        self.guestInfoShowPage.setObjectName(u"guestInfoShowPage")
        self.verticalLayout_4 = QVBoxLayout(self.guestInfoShowPage)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.content_5 = QWidget(self.guestInfoShowPage)
        self.content_5.setObjectName(u"content_5")
        sizePolicy2.setHeightForWidth(self.content_5.sizePolicy().hasHeightForWidth())
        self.content_5.setSizePolicy(sizePolicy2)
        self.content_5.setStyleSheet(u"")
        self.verticalLayout_27 = QVBoxLayout(self.content_5)
        self.verticalLayout_27.setSpacing(2)
        self.verticalLayout_27.setObjectName(u"verticalLayout_27")
        self.verticalLayout_27.setContentsMargins(-1, 0, 4, -1)
        self.guestInfoContentHeader = QWidget(self.content_5)
        self.guestInfoContentHeader.setObjectName(u"guestInfoContentHeader")
        self.horizontalLayout_29 = QHBoxLayout(self.guestInfoContentHeader)
        self.horizontalLayout_29.setObjectName(u"horizontalLayout_29")
        self.horizontalLayout_29.setContentsMargins(-1, 0, -1, 0)
        self.avatrGuest = QLabel(self.guestInfoContentHeader)
        self.avatrGuest.setObjectName(u"avatrGuest")
        self.avatrGuest.setMinimumSize(QSize(100, 100))
        self.avatrGuest.setMaximumSize(QSize(100, 100))
        self.avatrGuest.setStyleSheet(u"QLabel#avatrGuest {\n"
"    background: transparent;\n"
"    border: 3px solid #2EF2B0;\n"
"    border-radius: 50px;\n"
"}")
        self.avatrGuest.setScaledContents(True)

        self.horizontalLayout_29.addWidget(self.avatrGuest)

        self.widget_32 = QWidget(self.guestInfoContentHeader)
        self.widget_32.setObjectName(u"widget_32")
        self.verticalLayout_32 = QVBoxLayout(self.widget_32)
        self.verticalLayout_32.setObjectName(u"verticalLayout_32")
        self.verticalLayout_32.setContentsMargins(-1, 0, -1, 0)
        self.guestInfoName = QLabel(self.widget_32)
        self.guestInfoName.setObjectName(u"guestInfoName")
        self.guestInfoName.setStyleSheet(u"font: 700 17pt \"Inter 28pt 28pt SemiBold\";")

        self.verticalLayout_32.addWidget(self.guestInfoName, 0, Qt.AlignmentFlag.AlignVCenter)

        self.checkInDatabase = QWidget(self.widget_32)
        self.checkInDatabase.setObjectName(u"checkInDatabase")
        self.checkInDatabase.setStyleSheet(u"#checkInDatabase{\n"
"		background-color: rgba(0, 230, 130, 60);\n"
"		border-radius : 10px;\n"
"		padding : 0 10px 0 0;\n"
"}")
        self.horizontalLayout_30 = QHBoxLayout(self.checkInDatabase)
        self.horizontalLayout_30.setObjectName(u"horizontalLayout_30")
        self.horizontalLayout_30.setContentsMargins(0, 0, 10, 0)
        self.label_34 = QLabel(self.checkInDatabase)
        self.label_34.setObjectName(u"label_34")
        self.label_34.setMaximumSize(QSize(25, 25))
        self.label_34.setStyleSheet(u"")
        self.label_34.setPixmap(QPixmap(u":/Images/Images/check2_icon.png"))
        self.label_34.setScaledContents(True)

        self.horizontalLayout_30.addWidget(self.label_34, 0, Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)

        self.label_35 = QLabel(self.checkInDatabase)
        self.label_35.setObjectName(u"label_35")
        self.label_35.setStyleSheet(u"	color: #2EF29A;\n"
"    font-weight: bold;\n"
"	\n"
"font: 600 10pt \"Inter 24pt\";")

        self.horizontalLayout_30.addWidget(self.label_35, 0, Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignVCenter)


        self.verticalLayout_32.addWidget(self.checkInDatabase, 0, Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)


        self.horizontalLayout_29.addWidget(self.widget_32, 0, Qt.AlignmentFlag.AlignVCenter)


        self.verticalLayout_27.addWidget(self.guestInfoContentHeader, 0, Qt.AlignmentFlag.AlignLeft)

        self.widget_21 = QWidget(self.content_5)
        self.widget_21.setObjectName(u"widget_21")
        sizePolicy3.setHeightForWidth(self.widget_21.sizePolicy().hasHeightForWidth())
        self.widget_21.setSizePolicy(sizePolicy3)
        self.widget_21.setMinimumSize(QSize(0, 200))
        self.verticalLayout_34 = QVBoxLayout(self.widget_21)
        self.verticalLayout_34.setObjectName(u"verticalLayout_34")
        self.verticalLayout_34.setContentsMargins(-1, 0, -1, -1)
        self.emailItem = QWidget(self.widget_21)
        self.emailItem.setObjectName(u"emailItem")
        self.emailItem.setStyleSheet(u"#emailItem{\n"
"	border-radius : 12px;\n"
"}\n"
"#emailItem:hover {\n"
"	background-color: qlineargradient(\n"
"       	 	x1:0, y1:0, x2:1, y2:1,\n"
"       		 stop:0   rgba(38, 30, 140, 185),\n"
"        	 stop:0.5 rgba(22, 22, 75, 185),\n"
"       		 stop:1   rgba(42, 33, 115, 185)\n"
"    );\n"
"}")
        self.horizontalLayout_32 = QHBoxLayout(self.emailItem)
        self.horizontalLayout_32.setSpacing(20)
        self.horizontalLayout_32.setObjectName(u"horizontalLayout_32")
        self.label_37 = QLabel(self.emailItem)
        self.label_37.setObjectName(u"label_37")
        self.label_37.setMinimumSize(QSize(25, 25))
        self.label_37.setMaximumSize(QSize(25, 25))
        self.label_37.setPixmap(QPixmap(u":/Images/Images/email_icon.png"))
        self.label_37.setScaledContents(True)

        self.horizontalLayout_32.addWidget(self.label_37)

        self.guestInfoEmail = QLabel(self.emailItem)
        self.guestInfoEmail.setObjectName(u"guestInfoEmail")
        self.guestInfoEmail.setStyleSheet(u"color : rgb(195, 197, 247);\n"
"font: 500 10pt \"Inter 18pt\";")

        self.horizontalLayout_32.addWidget(self.guestInfoEmail)


        self.verticalLayout_34.addWidget(self.emailItem)

        self.phoneItem = QWidget(self.widget_21)
        self.phoneItem.setObjectName(u"phoneItem")
        self.phoneItem.setStyleSheet(u"#phoneItem{\n"
"	border-radius : 12px;\n"
"}\n"
"#phoneItem:hover {\n"
"	background-color: qlineargradient(\n"
"       	 	x1:0, y1:0, x2:1, y2:1,\n"
"       		 stop:0   rgba(38, 30, 140, 185),\n"
"        	 stop:0.5 rgba(22, 22, 75, 185),\n"
"       		 stop:1   rgba(42, 33, 115, 185)\n"
"    );\n"
"}")
        self.horizontalLayout_31 = QHBoxLayout(self.phoneItem)
        self.horizontalLayout_31.setSpacing(20)
        self.horizontalLayout_31.setObjectName(u"horizontalLayout_31")
        self.label_27 = QLabel(self.phoneItem)
        self.label_27.setObjectName(u"label_27")
        self.label_27.setMinimumSize(QSize(20, 20))
        self.label_27.setMaximumSize(QSize(20, 20))
        self.label_27.setPixmap(QPixmap(u":/Images/Images/call_icon.png"))
        self.label_27.setScaledContents(True)

        self.horizontalLayout_31.addWidget(self.label_27)

        self.guestInfoPhone = QLabel(self.phoneItem)
        self.guestInfoPhone.setObjectName(u"guestInfoPhone")
        self.guestInfoPhone.setStyleSheet(u"color : rgb(195, 197, 247);\n"
"font: 500 10pt \"Inter 18pt\";")

        self.horizontalLayout_31.addWidget(self.guestInfoPhone)


        self.verticalLayout_34.addWidget(self.phoneItem)

        self.passportItem = QWidget(self.widget_21)
        self.passportItem.setObjectName(u"passportItem")
        self.passportItem.setStyleSheet(u"#passportItem{\n"
"	border-radius : 12px;\n"
"\n"
"}\n"
"#passportItem:hover {\n"
"	background-color: qlineargradient(\n"
"       	 	x1:0, y1:0, x2:1, y2:1,\n"
"       		 stop:0   rgba(38, 30, 140, 185),\n"
"        	 stop:0.5 rgba(22, 22, 75, 185),\n"
"       		 stop:1   rgba(42, 33, 115, 185)\n"
"    );\n"
"}")
        self.horizontalLayout_33 = QHBoxLayout(self.passportItem)
        self.horizontalLayout_33.setSpacing(20)
        self.horizontalLayout_33.setObjectName(u"horizontalLayout_33")
        self.horizontalLayout_33.setContentsMargins(-1, -1, -1, 9)
        self.label_39 = QLabel(self.passportItem)
        self.label_39.setObjectName(u"label_39")
        self.label_39.setMinimumSize(QSize(30, 30))
        self.label_39.setMaximumSize(QSize(25, 25))
        self.label_39.setPixmap(QPixmap(u":/Images/Images/international_passport_icon.png"))
        self.label_39.setScaledContents(True)

        self.horizontalLayout_33.addWidget(self.label_39)

        self.guestInfoPassport = QLabel(self.passportItem)
        self.guestInfoPassport.setObjectName(u"guestInfoPassport")
        self.guestInfoPassport.setStyleSheet(u"color : rgb(195, 197, 247);\n"
"font: 500 10pt \"Inter 18pt\";")

        self.horizontalLayout_33.addWidget(self.guestInfoPassport)


        self.verticalLayout_34.addWidget(self.passportItem)

        self.currentReservationItem = QWidget(self.widget_21)
        self.currentReservationItem.setObjectName(u"currentReservationItem")
        self.currentReservationItem.setStyleSheet(u"#currentReservationItem{\n"
"	border-top : 1px solid rgba(58, 52, 103,80);\n"
"}")
        self.horizontalLayout_34 = QHBoxLayout(self.currentReservationItem)
        self.horizontalLayout_34.setSpacing(20)
        self.horizontalLayout_34.setObjectName(u"horizontalLayout_34")
        self.label_54 = QLabel(self.currentReservationItem)
        self.label_54.setObjectName(u"label_54")
        self.label_54.setMinimumSize(QSize(25, 25))
        self.label_54.setMaximumSize(QSize(30, 30))
        self.label_54.setPixmap(QPixmap(u":/Images/Images/hotel_bell_icon.png"))
        self.label_54.setScaledContents(True)

        self.horizontalLayout_34.addWidget(self.label_54)

        self.label_55 = QLabel(self.currentReservationItem)
        self.label_55.setObjectName(u"label_55")
        self.label_55.setStyleSheet(u"color : rgb(195, 197, 247);\n"
"font: 500 10pt \"Inter 18pt\";")

        self.horizontalLayout_34.addWidget(self.label_55, 0, Qt.AlignmentFlag.AlignBottom)


        self.verticalLayout_34.addWidget(self.currentReservationItem)

        self.roomCard = QWidget(self.widget_21)
        self.roomCard.setObjectName(u"roomCard")
        sizePolicy3.setHeightForWidth(self.roomCard.sizePolicy().hasHeightForWidth())
        self.roomCard.setSizePolicy(sizePolicy3)
        self.roomCard.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.roomCard.setStyleSheet(u"#roomCard {\n"
"    background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0,\n"
"        stop:0 #1B2766,\n"
"        stop:0.55 #222478,\n"
"        stop:1 #3C35C4);\n"
"    border: 1px solid #34489E;\n"
"    border-radius: 14px;\n"
"}\n"
"\n"
"#roomCard QLabel {\n"
"    background: transparent;\n"
"    border: none;\n"
"    color: #C9CCFF;\n"
"}\n"
"\n"
"#roomCard:hover {\n"
"    background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0,\n"
"        stop:0 #243585,\n"
"        stop:0.55 #2E30A0,\n"
"        stop:1 #5248E8);\n"
"    border: 1px solid #7B8CFF;\n"
"}")
        self.horizontalLayout_35 = QHBoxLayout(self.roomCard)
        self.horizontalLayout_35.setSpacing(0)
        self.horizontalLayout_35.setObjectName(u"horizontalLayout_35")
        self.horizontalLayout_35.setContentsMargins(15, 10, 15, 10)
        self.widget_33 = QWidget(self.roomCard)
        self.widget_33.setObjectName(u"widget_33")
        sizePolicy3.setHeightForWidth(self.widget_33.sizePolicy().hasHeightForWidth())
        self.widget_33.setSizePolicy(sizePolicy3)
        self.horizontalLayout_41 = QHBoxLayout(self.widget_33)
        self.horizontalLayout_41.setObjectName(u"horizontalLayout_41")
        self.horizontalLayout_41.setContentsMargins(0, 0, 0, 0)
        self.label_56 = QLabel(self.widget_33)
        self.label_56.setObjectName(u"label_56")
        self.label_56.setMinimumSize(QSize(50, 50))
        self.label_56.setMaximumSize(QSize(50, 50))
        self.label_56.setStyleSheet(u"padding : 10px;\n"
"background-color : rgba(107, 180, 254, 20);\n"
"border : 1px solid rgba(107, 180, 254, 20);\n"
"border-radius : 25px")
        self.label_56.setPixmap(QPixmap(u":/Images/Images/bed2_icon.png"))
        self.label_56.setScaledContents(True)
        self.label_56.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_41.addWidget(self.label_56, 0, Qt.AlignmentFlag.AlignTop)

        self.widget_35 = QWidget(self.widget_33)
        self.widget_35.setObjectName(u"widget_35")
        self.widget_35.setStyleSheet(u"")
        self.verticalLayout_33 = QVBoxLayout(self.widget_35)
        self.verticalLayout_33.setSpacing(0)
        self.verticalLayout_33.setObjectName(u"verticalLayout_33")
        self.verticalLayout_33.setContentsMargins(13, 0, 0, 0)
        self.label_57 = QLabel(self.widget_35)
        self.label_57.setObjectName(u"label_57")
        self.label_57.setStyleSheet(u"font: 600 14pt \"Inter 24pt\";")

        self.verticalLayout_33.addWidget(self.label_57, 0, Qt.AlignmentFlag.AlignLeft)

        self.label_62 = QLabel(self.widget_35)
        self.label_62.setObjectName(u"label_62")
        self.label_62.setStyleSheet(u"font: 9pt \"Inter 24pt\";")

        self.verticalLayout_33.addWidget(self.label_62)


        self.horizontalLayout_41.addWidget(self.widget_35, 0, Qt.AlignmentFlag.AlignVCenter)


        self.horizontalLayout_35.addWidget(self.widget_33)

        self.pushButton_11 = QPushButton(self.roomCard)
        self.pushButton_11.setObjectName(u"pushButton_11")
        self.pushButton_11.setStyleSheet(u"border : none;")
        icon9 = QIcon()
        icon9.addFile(u":/Images/Images/rightAngle_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton_11.setIcon(icon9)
        self.pushButton_11.setIconSize(QSize(20, 20))

        self.horizontalLayout_35.addWidget(self.pushButton_11, 0, Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignVCenter)


        self.verticalLayout_34.addWidget(self.roomCard, 0, Qt.AlignmentFlag.AlignTop)


        self.verticalLayout_27.addWidget(self.widget_21, 0, Qt.AlignmentFlag.AlignTop)


        self.verticalLayout_4.addWidget(self.content_5)

        self.stackedGuestInfo.addWidget(self.guestInfoShowPage)
        self.guestInfoDefaultPage = QWidget()
        self.guestInfoDefaultPage.setObjectName(u"guestInfoDefaultPage")
        self.guestInfoDefaultPage.setStyleSheet(u"")
        self.verticalLayout_25 = QVBoxLayout(self.guestInfoDefaultPage)
        self.verticalLayout_25.setObjectName(u"verticalLayout_25")
        self.verticalLayout_25.setContentsMargins(-1, 0, -1, 0)
        self.widget_3 = QWidget(self.guestInfoDefaultPage)
        self.widget_3.setObjectName(u"widget_3")
        self.verticalLayout_19 = QVBoxLayout(self.widget_3)
        self.verticalLayout_19.setObjectName(u"verticalLayout_19")
        self.verticalLayout_19.setContentsMargins(-1, -1, -1, 0)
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
        self.label_10.setStyleSheet(u"font: 700 13pt \"Inter 24pt 24pt ExtraBold\";")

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


        self.verticalLayout_19.addWidget(self.content_2)

        self.widget_6 = QWidget(self.widget_3)
        self.widget_6.setObjectName(u"widget_6")
        self.verticalLayout = QVBoxLayout(self.widget_6)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(-1, 0, -1, -1)
        self.infoContent = QWidget(self.widget_6)
        self.infoContent.setObjectName(u"infoContent")
        sizePolicy3.setHeightForWidth(self.infoContent.sizePolicy().hasHeightForWidth())
        self.infoContent.setSizePolicy(sizePolicy3)
        self.infoContent.setMinimumSize(QSize(0, 150))
        self.infoContent.setStyleSheet(u"#infoContent{\n"
"	background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0,\n"
"                                      stop:0    #1B1876,\n"
"                                      stop:0.15 #181670,\n"
"                                      stop:0.40 #121447,\n"
"                                      stop:0.65 #161753,\n"
"                                      stop:0.82 #251C80,\n"
"                                      stop:1    #3A1AC0);\n"
"    border: 1px solid #3D36A8;\n"
"    border-radius: 16px;\n"
"\n"
"}")
        self.verticalLayout_36 = QVBoxLayout(self.infoContent)
        self.verticalLayout_36.setSpacing(0)
        self.verticalLayout_36.setObjectName(u"verticalLayout_36")
        self.verticalLayout_36.setContentsMargins(20, 5, -1, 0)
        self.emailItem_3 = QWidget(self.infoContent)
        self.emailItem_3.setObjectName(u"emailItem_3")
        self.emailItem_3.setStyleSheet(u"#emailItem{\n"
"	border-radius : 12px;\n"
"}\n"
"#emailItem:hover {\n"
"	background-color: qlineargradient(\n"
"       	 	x1:0, y1:0, x2:1, y2:1,\n"
"       		 stop:0   rgba(38, 30, 140, 185),\n"
"        	 stop:0.5 rgba(22, 22, 75, 185),\n"
"       		 stop:1   rgba(42, 33, 115, 185)\n"
"    );\n"
"}")
        self.horizontalLayout_38 = QHBoxLayout(self.emailItem_3)
        self.horizontalLayout_38.setSpacing(20)
        self.horizontalLayout_38.setObjectName(u"horizontalLayout_38")
        self.horizontalLayout_38.setContentsMargins(0, 0, 0, 0)
        self.label_38 = QLabel(self.emailItem_3)
        self.label_38.setObjectName(u"label_38")
        self.label_38.setMinimumSize(QSize(20, 20))
        self.label_38.setMaximumSize(QSize(20, 20))
        self.label_38.setPixmap(QPixmap(u":/Images/Images/email_icon.png"))
        self.label_38.setScaledContents(True)

        self.horizontalLayout_38.addWidget(self.label_38)

        self.guestInfoEmail_2 = QLabel(self.emailItem_3)
        self.guestInfoEmail_2.setObjectName(u"guestInfoEmail_2")
        self.guestInfoEmail_2.setStyleSheet(u"color : rgb(195, 197, 247);\n"
"font: 500 10pt \"Inter 18pt\";")

        self.horizontalLayout_38.addWidget(self.guestInfoEmail_2)


        self.verticalLayout_36.addWidget(self.emailItem_3)

        self.phoneItem_3 = QWidget(self.infoContent)
        self.phoneItem_3.setObjectName(u"phoneItem_3")
        self.phoneItem_3.setStyleSheet(u"#phoneItem{\n"
"	border-radius : 12px;\n"
"}\n"
"#phoneItem:hover {\n"
"	background-color: qlineargradient(\n"
"       	 	x1:0, y1:0, x2:1, y2:1,\n"
"       		 stop:0   rgba(38, 30, 140, 185),\n"
"        	 stop:0.5 rgba(22, 22, 75, 185),\n"
"       		 stop:1   rgba(42, 33, 115, 185)\n"
"    );\n"
"}")
        self.horizontalLayout_49 = QHBoxLayout(self.phoneItem_3)
        self.horizontalLayout_49.setSpacing(25)
        self.horizontalLayout_49.setObjectName(u"horizontalLayout_49")
        self.horizontalLayout_49.setContentsMargins(0, 0, 0, 0)
        self.label_29 = QLabel(self.phoneItem_3)
        self.label_29.setObjectName(u"label_29")
        self.label_29.setMinimumSize(QSize(15, 15))
        self.label_29.setMaximumSize(QSize(15, 15))
        self.label_29.setPixmap(QPixmap(u":/Images/Images/call_icon.png"))
        self.label_29.setScaledContents(True)

        self.horizontalLayout_49.addWidget(self.label_29)

        self.guestInfoPhone_2 = QLabel(self.phoneItem_3)
        self.guestInfoPhone_2.setObjectName(u"guestInfoPhone_2")
        self.guestInfoPhone_2.setStyleSheet(u"color : rgb(195, 197, 247);\n"
"font: 500 10pt \"Inter 18pt\";")

        self.horizontalLayout_49.addWidget(self.guestInfoPhone_2)


        self.verticalLayout_36.addWidget(self.phoneItem_3)

        self.passportItem_3 = QWidget(self.infoContent)
        self.passportItem_3.setObjectName(u"passportItem_3")
        self.passportItem_3.setStyleSheet(u"#passportItem{\n"
"	border-radius : 12px;\n"
"\n"
"}\n"
"#passportItem:hover {\n"
"	background-color: qlineargradient(\n"
"       	 	x1:0, y1:0, x2:1, y2:1,\n"
"       		 stop:0   rgba(38, 30, 140, 185),\n"
"        	 stop:0.5 rgba(22, 22, 75, 185),\n"
"       		 stop:1   rgba(42, 33, 115, 185)\n"
"    );\n"
"}")
        self.horizontalLayout_51 = QHBoxLayout(self.passportItem_3)
        self.horizontalLayout_51.setSpacing(20)
        self.horizontalLayout_51.setObjectName(u"horizontalLayout_51")
        self.horizontalLayout_51.setContentsMargins(0, 0, 0, 0)
        self.label_42 = QLabel(self.passportItem_3)
        self.label_42.setObjectName(u"label_42")
        self.label_42.setMinimumSize(QSize(20, 20))
        self.label_42.setMaximumSize(QSize(20, 20))
        self.label_42.setPixmap(QPixmap(u":/Images/Images/international_passport_icon.png"))
        self.label_42.setScaledContents(True)

        self.horizontalLayout_51.addWidget(self.label_42)

        self.guestInfoPassport_2 = QLabel(self.passportItem_3)
        self.guestInfoPassport_2.setObjectName(u"guestInfoPassport_2")
        self.guestInfoPassport_2.setStyleSheet(u"color : rgb(195, 197, 247);\n"
"font: 500 10pt \"Inter 18pt\";")

        self.horizontalLayout_51.addWidget(self.guestInfoPassport_2)


        self.verticalLayout_36.addWidget(self.passportItem_3)

        self.currentReservationItem_3 = QWidget(self.infoContent)
        self.currentReservationItem_3.setObjectName(u"currentReservationItem_3")
        self.currentReservationItem_3.setStyleSheet(u"#currentReservationItem{\n"
"	border-top : 1px solid rgba(58, 52, 103,80);\n"
"}")
        self.horizontalLayout_53 = QHBoxLayout(self.currentReservationItem_3)
        self.horizontalLayout_53.setSpacing(20)
        self.horizontalLayout_53.setObjectName(u"horizontalLayout_53")
        self.horizontalLayout_53.setContentsMargins(0, 0, 0, -1)
        self.label_67 = QLabel(self.currentReservationItem_3)
        self.label_67.setObjectName(u"label_67")
        self.label_67.setMinimumSize(QSize(20, 20))
        self.label_67.setMaximumSize(QSize(20, 20))
        self.label_67.setPixmap(QPixmap(u":/Images/Images/hotel_bell_icon.png"))
        self.label_67.setScaledContents(True)

        self.horizontalLayout_53.addWidget(self.label_67)

        self.label_68 = QLabel(self.currentReservationItem_3)
        self.label_68.setObjectName(u"label_68")
        self.label_68.setStyleSheet(u"color : rgb(195, 197, 247);\n"
"font: 500 10pt \"Inter 18pt\";")

        self.horizontalLayout_53.addWidget(self.label_68, 0, Qt.AlignmentFlag.AlignVCenter)


        self.verticalLayout_36.addWidget(self.currentReservationItem_3)


        self.verticalLayout.addWidget(self.infoContent)

        self.roomAssignerBtn = QWidget(self.widget_6)
        self.roomAssignerBtn.setObjectName(u"roomAssignerBtn")
        sizePolicy3.setHeightForWidth(self.roomAssignerBtn.sizePolicy().hasHeightForWidth())
        self.roomAssignerBtn.setSizePolicy(sizePolicy3)
        self.roomAssignerBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.roomAssignerBtn.setStyleSheet(u"#roomAssignerBtn{\n"
"	 background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0,\n"
"                                      stop:0    #1420B8,\n"
"                                      stop:0.12 #121A91,\n"
"                                      stop:0.30 #141878,\n"
"                                      stop:0.50 #1B1C83,\n"
"                                      stop:0.67 #281EAA,\n"
"                                      stop:0.80 #381BD2,\n"
"                                      stop:1    #4A1DF8);\n"
"    border: 1px solid #4455E0;\n"
"    border-radius: 16px;\n"
"    color: #FFFFFF;\n"
"}\n"
"\n"
"#roomAssignerBtn:hover{\n"
" background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0,\n"
"                                      stop:0    #2432D0,\n"
"                                      stop:0.12 #1E2AAA,\n"
"                                      stop:0.30 #1F2492,\n"
"                                      stop:0.50 #2A2A9C,\n"
"                                      stop:0.67 #382DC2,\n"
"                "
                        "                      stop:0.80 #4A2BE6,\n"
"                                      stop:1    #5E34FF);\n"
"    border: 1px solid #6A7CFF;\n"
"}")
        self.horizontalLayout_54 = QHBoxLayout(self.roomAssignerBtn)
        self.horizontalLayout_54.setSpacing(0)
        self.horizontalLayout_54.setObjectName(u"horizontalLayout_54")
        self.horizontalLayout_54.setContentsMargins(15, 5, 15, 5)
        self.pushButton = QPushButton(self.roomAssignerBtn)
        self.pushButton.setObjectName(u"pushButton")
        self.pushButton.setStyleSheet(u"font: 500 10pt \"Inter 18pt 18pt SemiBold\";\n"
"border:none")
        icon10 = QIcon()
        icon10.addFile(u":/Images/Images/bed3_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton.setIcon(icon10)
        self.pushButton.setIconSize(QSize(30, 30))

        self.horizontalLayout_54.addWidget(self.pushButton)

        self.pushButton_12 = QPushButton(self.roomAssignerBtn)
        self.pushButton_12.setObjectName(u"pushButton_12")
        self.pushButton_12.setStyleSheet(u"border : none;")
        self.pushButton_12.setIcon(icon9)
        self.pushButton_12.setIconSize(QSize(15, 15))

        self.horizontalLayout_54.addWidget(self.pushButton_12, 0, Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignVCenter)


        self.verticalLayout.addWidget(self.roomAssignerBtn)


        self.verticalLayout_19.addWidget(self.widget_6)


        self.verticalLayout_25.addWidget(self.widget_3)

        self.stackedGuestInfo.addWidget(self.guestInfoDefaultPage)
        self.guestInfoEditPage = QWidget()
        self.guestInfoEditPage.setObjectName(u"guestInfoEditPage")
        self.verticalLayout_5 = QVBoxLayout(self.guestInfoEditPage)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.content_6 = QWidget(self.guestInfoEditPage)
        self.content_6.setObjectName(u"content_6")
        sizePolicy2.setHeightForWidth(self.content_6.sizePolicy().hasHeightForWidth())
        self.content_6.setSizePolicy(sizePolicy2)
        self.content_6.setStyleSheet(u"")
        self.verticalLayout_28 = QVBoxLayout(self.content_6)
        self.verticalLayout_28.setSpacing(2)
        self.verticalLayout_28.setObjectName(u"verticalLayout_28")
        self.verticalLayout_28.setContentsMargins(-1, 0, 4, -1)
        self.guestInfoContentHeader_2 = QWidget(self.content_6)
        self.guestInfoContentHeader_2.setObjectName(u"guestInfoContentHeader_2")
        self.horizontalLayout_50 = QHBoxLayout(self.guestInfoContentHeader_2)
        self.horizontalLayout_50.setObjectName(u"horizontalLayout_50")
        self.horizontalLayout_50.setContentsMargins(-1, 0, -1, 0)
        self.avatrGuest_2 = QLabel(self.guestInfoContentHeader_2)
        self.avatrGuest_2.setObjectName(u"avatrGuest_2")
        self.avatrGuest_2.setMinimumSize(QSize(100, 100))
        self.avatrGuest_2.setMaximumSize(QSize(100, 100))
        self.avatrGuest_2.setStyleSheet(u"QLabel#avatrGuest_2 {\n"
"    background: transparent;\n"
"    border: 3px solid #2EF2B0;\n"
"    border-radius: 50px;\n"
"}")
        self.avatrGuest_2.setScaledContents(True)

        self.horizontalLayout_50.addWidget(self.avatrGuest_2)

        self.widget_45 = QWidget(self.guestInfoContentHeader_2)
        self.widget_45.setObjectName(u"widget_45")
        self.widget_45.setMinimumSize(QSize(0, 0))
        self.verticalLayout_6 = QVBoxLayout(self.widget_45)
        self.verticalLayout_6.setSpacing(0)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.guestInfoNameInput = QLineEdit(self.widget_45)
        self.guestInfoNameInput.setObjectName(u"guestInfoNameInput")
        self.guestInfoNameInput.setMinimumSize(QSize(150, 30))
        self.guestInfoNameInput.setStyleSheet(u"#guestInfoNameInput{\n"
"	border:none;\n"
"	font: 700 17pt \"Inter 28pt 28pt SemiBold\";\n"
"}")

        self.verticalLayout_6.addWidget(self.guestInfoNameInput)

        self.stackedStatusBadge_2 = QStackedWidget(self.widget_45)
        self.stackedStatusBadge_2.setObjectName(u"stackedStatusBadge_2")
        self.stackedStatusBadge_2.setMinimumSize(QSize(140, 50))
        self.stackedStatusBadge_2.setMaximumSize(QSize(160, 100))
        self.detectedPage_2 = QWidget()
        self.detectedPage_2.setObjectName(u"detectedPage_2")
        self.horizontalLayout_6 = QHBoxLayout(self.detectedPage_2)
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.faceStatusBadge_detected_2 = QPushButton(self.detectedPage_2)
        self.faceStatusBadge_detected_2.setObjectName(u"faceStatusBadge_detected_2")
        self.faceStatusBadge_detected_2.setStyleSheet(u"background-color : rgba(3, 40, 44, 150);\n"
"padding : 6px 10px;\n"
"border-radius : 16px;\n"
"font: 600 9pt \"Inter 18pt\";")
        self.faceStatusBadge_detected_2.setIcon(icon3)
        self.faceStatusBadge_detected_2.setIconSize(QSize(20, 20))

        self.horizontalLayout_6.addWidget(self.faceStatusBadge_detected_2)

        self.stackedStatusBadge_2.addWidget(self.detectedPage_2)
        self.noDetectedPage_2 = QWidget()
        self.noDetectedPage_2.setObjectName(u"noDetectedPage_2")
        self.horizontalLayout_7 = QHBoxLayout(self.noDetectedPage_2)
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.faceStatusBadge_NoDetected_2 = QPushButton(self.noDetectedPage_2)
        self.faceStatusBadge_NoDetected_2.setObjectName(u"faceStatusBadge_NoDetected_2")
        self.faceStatusBadge_NoDetected_2.setMinimumSize(QSize(150, 0))
        self.faceStatusBadge_NoDetected_2.setMaximumSize(QSize(140, 16777215))
        self.faceStatusBadge_NoDetected_2.setStyleSheet(u"background-color : rgba(244, 67, 54, 150);\n"
"padding : 6px 10px;\n"
"border-radius : 16px;\n"
"font: 600 9pt \"Inter 18pt\";")
        self.faceStatusBadge_NoDetected_2.setIcon(icon4)
        self.faceStatusBadge_NoDetected_2.setIconSize(QSize(20, 20))

        self.horizontalLayout_7.addWidget(self.faceStatusBadge_NoDetected_2)

        self.stackedStatusBadge_2.addWidget(self.noDetectedPage_2)

        self.verticalLayout_6.addWidget(self.stackedStatusBadge_2, 0, Qt.AlignmentFlag.AlignTop)


        self.horizontalLayout_50.addWidget(self.widget_45, 0, Qt.AlignmentFlag.AlignVCenter)


        self.verticalLayout_28.addWidget(self.guestInfoContentHeader_2, 0, Qt.AlignmentFlag.AlignLeft)

        self.widget_22 = QWidget(self.content_6)
        self.widget_22.setObjectName(u"widget_22")
        sizePolicy3.setHeightForWidth(self.widget_22.sizePolicy().hasHeightForWidth())
        self.widget_22.setSizePolicy(sizePolicy3)
        self.widget_22.setMinimumSize(QSize(0, 200))
        self.verticalLayout_44 = QVBoxLayout(self.widget_22)
        self.verticalLayout_44.setObjectName(u"verticalLayout_44")
        self.verticalLayout_44.setContentsMargins(-1, 0, -1, -1)
        self.emailItem_2 = QWidget(self.widget_22)
        self.emailItem_2.setObjectName(u"emailItem_2")
        self.emailItem_2.setStyleSheet(u"#emailItem{\n"
"	border-radius : 12px;\n"
"}\n"
"#emailItem:hover {\n"
"	background-color: qlineargradient(\n"
"       	 	x1:0, y1:0, x2:1, y2:1,\n"
"       		 stop:0   rgba(38, 30, 140, 185),\n"
"        	 stop:0.5 rgba(22, 22, 75, 185),\n"
"       		 stop:1   rgba(42, 33, 115, 185)\n"
"    );\n"
"}")
        self.horizontalLayout_52 = QHBoxLayout(self.emailItem_2)
        self.horizontalLayout_52.setSpacing(20)
        self.horizontalLayout_52.setObjectName(u"horizontalLayout_52")
        self.horizontalLayout_52.setContentsMargins(-1, -1, -1, 0)
        self.label_40 = QLabel(self.emailItem_2)
        self.label_40.setObjectName(u"label_40")
        self.label_40.setMinimumSize(QSize(25, 25))
        self.label_40.setMaximumSize(QSize(25, 25))
        self.label_40.setPixmap(QPixmap(u":/Images/Images/email_icon.png"))
        self.label_40.setScaledContents(True)

        self.horizontalLayout_52.addWidget(self.label_40)

        self.guestInfoEmailInput = QLineEdit(self.emailItem_2)
        self.guestInfoEmailInput.setObjectName(u"guestInfoEmailInput")
        self.guestInfoEmailInput.setMinimumSize(QSize(0, 30))
        self.guestInfoEmailInput.setStyleSheet(u"color : rgb(195, 197, 247);\n"
"font: 500 10pt \"Inter 18pt\";\n"
"border:none")

        self.horizontalLayout_52.addWidget(self.guestInfoEmailInput)


        self.verticalLayout_44.addWidget(self.emailItem_2)

        self.phoneItem_2 = QWidget(self.widget_22)
        self.phoneItem_2.setObjectName(u"phoneItem_2")
        self.phoneItem_2.setStyleSheet(u"#phoneItem{\n"
"	border-radius : 12px;\n"
"}\n"
"#phoneItem:hover {\n"
"	background-color: qlineargradient(\n"
"       	 	x1:0, y1:0, x2:1, y2:1,\n"
"       		 stop:0   rgba(38, 30, 140, 185),\n"
"        	 stop:0.5 rgba(22, 22, 75, 185),\n"
"       		 stop:1   rgba(42, 33, 115, 185)\n"
"    );\n"
"}")
        self.horizontalLayout_4 = QHBoxLayout(self.phoneItem_2)
        self.horizontalLayout_4.setSpacing(20)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.horizontalLayout_4.setContentsMargins(-1, -1, -1, 0)
        self.label_28 = QLabel(self.phoneItem_2)
        self.label_28.setObjectName(u"label_28")
        self.label_28.setMinimumSize(QSize(20, 20))
        self.label_28.setMaximumSize(QSize(20, 20))
        self.label_28.setPixmap(QPixmap(u":/Images/Images/call_icon.png"))
        self.label_28.setScaledContents(True)

        self.horizontalLayout_4.addWidget(self.label_28)

        self.guestInfoEmailInput_2 = QLineEdit(self.phoneItem_2)
        self.guestInfoEmailInput_2.setObjectName(u"guestInfoEmailInput_2")
        self.guestInfoEmailInput_2.setMinimumSize(QSize(0, 30))
        self.guestInfoEmailInput_2.setStyleSheet(u"color : rgb(195, 197, 247);\n"
"font: 500 10pt \"Inter 18pt\";\n"
"border:none")

        self.horizontalLayout_4.addWidget(self.guestInfoEmailInput_2)


        self.verticalLayout_44.addWidget(self.phoneItem_2)

        self.passportItem_2 = QWidget(self.widget_22)
        self.passportItem_2.setObjectName(u"passportItem_2")
        self.passportItem_2.setStyleSheet(u"#passportItem{\n"
"	border-radius : 12px;\n"
"\n"
"}\n"
"#passportItem:hover {\n"
"	background-color: qlineargradient(\n"
"       	 	x1:0, y1:0, x2:1, y2:1,\n"
"       		 stop:0   rgba(38, 30, 140, 185),\n"
"        	 stop:0.5 rgba(22, 22, 75, 185),\n"
"       		 stop:1   rgba(42, 33, 115, 185)\n"
"    );\n"
"}")
        self.horizontalLayout_5 = QHBoxLayout(self.passportItem_2)
        self.horizontalLayout_5.setSpacing(12)
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.horizontalLayout_5.setContentsMargins(-1, -1, -1, 0)
        self.label_41 = QLabel(self.passportItem_2)
        self.label_41.setObjectName(u"label_41")
        self.label_41.setMinimumSize(QSize(30, 30))
        self.label_41.setMaximumSize(QSize(25, 25))
        self.label_41.setPixmap(QPixmap(u":/Images/Images/international_passport_icon.png"))
        self.label_41.setScaledContents(True)

        self.horizontalLayout_5.addWidget(self.label_41)

        self.guestInfoEmailInput_3 = QLineEdit(self.passportItem_2)
        self.guestInfoEmailInput_3.setObjectName(u"guestInfoEmailInput_3")
        self.guestInfoEmailInput_3.setMinimumSize(QSize(0, 30))
        self.guestInfoEmailInput_3.setStyleSheet(u"color : rgb(195, 197, 247);\n"
"font: 500 10pt \"Inter 18pt\";\n"
"border:none")

        self.horizontalLayout_5.addWidget(self.guestInfoEmailInput_3)


        self.verticalLayout_44.addWidget(self.passportItem_2)

        self.currentReservationItem_2 = QWidget(self.widget_22)
        self.currentReservationItem_2.setObjectName(u"currentReservationItem_2")
        self.currentReservationItem_2.setStyleSheet(u"#currentReservationItem_2{\n"
"	border-top : 1px solid rgba(58, 52, 103,80);\n"
"}")
        self.horizontalLayout_55 = QHBoxLayout(self.currentReservationItem_2)
        self.horizontalLayout_55.setSpacing(20)
        self.horizontalLayout_55.setObjectName(u"horizontalLayout_55")
        self.label_58 = QLabel(self.currentReservationItem_2)
        self.label_58.setObjectName(u"label_58")
        self.label_58.setMinimumSize(QSize(25, 25))
        self.label_58.setMaximumSize(QSize(30, 30))
        self.label_58.setPixmap(QPixmap(u":/Images/Images/hotel_bell_icon.png"))
        self.label_58.setScaledContents(True)

        self.horizontalLayout_55.addWidget(self.label_58)

        self.label_59 = QLabel(self.currentReservationItem_2)
        self.label_59.setObjectName(u"label_59")
        self.label_59.setMinimumSize(QSize(0, 23))
        self.label_59.setStyleSheet(u"color : rgb(195, 197, 247);\n"
"font: 500 10pt \"Inter 18pt\";")

        self.horizontalLayout_55.addWidget(self.label_59, 0, Qt.AlignmentFlag.AlignBottom)


        self.verticalLayout_44.addWidget(self.currentReservationItem_2)

        self.roomCard_2 = QWidget(self.widget_22)
        self.roomCard_2.setObjectName(u"roomCard_2")
        sizePolicy3.setHeightForWidth(self.roomCard_2.sizePolicy().hasHeightForWidth())
        self.roomCard_2.setSizePolicy(sizePolicy3)
        self.roomCard_2.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.roomCard_2.setStyleSheet(u"#roomCard_2 {\n"
"    background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0,\n"
"        stop:0 #1B2766,\n"
"        stop:0.55 #222478,\n"
"        stop:1 #3C35C4);\n"
"    border: 1px solid #34489E;\n"
"    border-radius: 14px;\n"
"}\n"
"\n"
"#roomCard_2 QLabel {\n"
"    background: transparent;\n"
"    border: none;\n"
"    color: #C9CCFF;\n"
"}\n"
"\n"
"#roomCard_2:hover {\n"
"    background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0,\n"
"        stop:0 #243585,\n"
"        stop:0.55 #2E30A0,\n"
"        stop:1 #5248E8);\n"
"    border: 1px solid #7B8CFF;\n"
"}")
        self.horizontalLayout_56 = QHBoxLayout(self.roomCard_2)
        self.horizontalLayout_56.setSpacing(0)
        self.horizontalLayout_56.setObjectName(u"horizontalLayout_56")
        self.horizontalLayout_56.setContentsMargins(15, 10, 15, 10)
        self.widget_46 = QWidget(self.roomCard_2)
        self.widget_46.setObjectName(u"widget_46")
        sizePolicy3.setHeightForWidth(self.widget_46.sizePolicy().hasHeightForWidth())
        self.widget_46.setSizePolicy(sizePolicy3)
        self.horizontalLayout_57 = QHBoxLayout(self.widget_46)
        self.horizontalLayout_57.setObjectName(u"horizontalLayout_57")
        self.horizontalLayout_57.setContentsMargins(0, 0, 0, 0)
        self.label_60 = QLabel(self.widget_46)
        self.label_60.setObjectName(u"label_60")
        self.label_60.setMinimumSize(QSize(50, 50))
        self.label_60.setMaximumSize(QSize(50, 50))
        self.label_60.setStyleSheet(u"padding : 10px;\n"
"background-color : rgba(107, 180, 254, 20);\n"
"border : 1px solid rgba(107, 180, 254, 20);\n"
"border-radius : 25px")
        self.label_60.setPixmap(QPixmap(u":/Images/Images/bed2_icon.png"))
        self.label_60.setScaledContents(True)
        self.label_60.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_57.addWidget(self.label_60, 0, Qt.AlignmentFlag.AlignTop)

        self.widget_47 = QWidget(self.widget_46)
        self.widget_47.setObjectName(u"widget_47")
        self.widget_47.setStyleSheet(u"")
        self.verticalLayout_48 = QVBoxLayout(self.widget_47)
        self.verticalLayout_48.setSpacing(0)
        self.verticalLayout_48.setObjectName(u"verticalLayout_48")
        self.verticalLayout_48.setContentsMargins(13, 0, 0, 0)
        self.label_61 = QLabel(self.widget_47)
        self.label_61.setObjectName(u"label_61")
        self.label_61.setStyleSheet(u"font: 600 14pt \"Inter 24pt\";")

        self.verticalLayout_48.addWidget(self.label_61, 0, Qt.AlignmentFlag.AlignLeft)

        self.label_65 = QLabel(self.widget_47)
        self.label_65.setObjectName(u"label_65")
        self.label_65.setStyleSheet(u"font: 9pt \"Inter 24pt\";")

        self.verticalLayout_48.addWidget(self.label_65)


        self.horizontalLayout_57.addWidget(self.widget_47, 0, Qt.AlignmentFlag.AlignVCenter)


        self.horizontalLayout_56.addWidget(self.widget_46)

        self.pushButton_15 = QPushButton(self.roomCard_2)
        self.pushButton_15.setObjectName(u"pushButton_15")
        self.pushButton_15.setStyleSheet(u"border : none;")
        self.pushButton_15.setIcon(icon9)
        self.pushButton_15.setIconSize(QSize(20, 20))

        self.horizontalLayout_56.addWidget(self.pushButton_15, 0, Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignVCenter)


        self.verticalLayout_44.addWidget(self.roomCard_2, 0, Qt.AlignmentFlag.AlignTop)


        self.verticalLayout_28.addWidget(self.widget_22, 0, Qt.AlignmentFlag.AlignTop)


        self.verticalLayout_5.addWidget(self.content_6)

        self.stackedGuestInfo.addWidget(self.guestInfoEditPage)

        self.verticalLayout_22.addWidget(self.stackedGuestInfo)


        self.verticalLayout_47.addWidget(self.guestInfo, 0, Qt.AlignmentFlag.AlignTop)

        self.securityCard = CustomSecurityFrameBackground(self.block2)
        self.securityCard.setObjectName(u"securityCard")
        sizePolicy.setHeightForWidth(self.securityCard.sizePolicy().hasHeightForWidth())
        self.securityCard.setSizePolicy(sizePolicy)
        self.securityCard.setMinimumSize(QSize(300, 170))
        self.securityCard.setMaximumSize(QSize(999999, 16777215))
        self.securityCard.setStyleSheet(u"QFrame#securityCard  {\n"
"	background-color:transparent;\n"
"}\n"
"\n"
"QFrame#securityCard * {\n"
"	background-color:transparent;\n"
"}")
        self.securityCard.setFrameShape(QFrame.Shape.StyledPanel)
        self.securityCard.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_45 = QVBoxLayout(self.securityCard)
        self.verticalLayout_45.setObjectName(u"verticalLayout_45")
        self.verticalLayout_45.setContentsMargins(-1, 0, -1, 0)
        self.widget_40 = QWidget(self.securityCard)
        self.widget_40.setObjectName(u"widget_40")
        self.widget_40.setMaximumSize(QSize(300, 16777215))
        self.verticalLayout_46 = QVBoxLayout(self.widget_40)
        self.verticalLayout_46.setObjectName(u"verticalLayout_46")
        self.label_76 = QLabel(self.widget_40)
        self.label_76.setObjectName(u"label_76")
        self.label_76.setMaximumSize(QSize(70, 70))
        self.label_76.setPixmap(QPixmap(u":/Images/Images/neonSecurity_icon.png"))
        self.label_76.setScaledContents(True)

        self.verticalLayout_46.addWidget(self.label_76, 0, Qt.AlignmentFlag.AlignHCenter)

        self.label_75 = QLabel(self.widget_40)
        self.label_75.setObjectName(u"label_75")
        self.label_75.setStyleSheet(u"font: 600 12pt \"Inter 18pt 18pt SemiBold\";")

        self.verticalLayout_46.addWidget(self.label_75, 0, Qt.AlignmentFlag.AlignHCenter)

        self.label_77 = QLabel(self.widget_40)
        self.label_77.setObjectName(u"label_77")
        self.label_77.setStyleSheet(u"qproperty-alignment: AlignCenter;\n"
"font: 10pt \"Inter 24pt\";\n"
"color : #9d9ace;")
        self.label_77.setWordWrap(True)

        self.verticalLayout_46.addWidget(self.label_77)


        self.verticalLayout_45.addWidget(self.widget_40, 0, Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignVCenter)


        self.verticalLayout_47.addWidget(self.securityCard)


        self.horizontalLayout_40.addWidget(self.block2)


        self.horizontalLayout_11.addWidget(self.widget)


        self.retranslateUi(Form)

        self.stackedRecognitionResult.setCurrentIndex(2)
        self.stackedDetectedFacesList.setCurrentIndex(0)
        self.stackedGuestInfo.setCurrentIndex(2)


        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.label_17.setText("")
        self.searchClientTitle.setText(QCoreApplication.translate("Form", u"Face Recognition", None))
        self.searchClientDescription.setText(QCoreApplication.translate("Form", u"Detect and identify guests using the camera", None))
        self.pushButton_5.setText(QCoreApplication.translate("Form", u"Live", None))
        self.uploadFileButton.setText("")
        self.pushButton_6.setText("")
        self.faceStatusBadge_detected.setText(QCoreApplication.translate("Form", u"   Face detected", None))
        self.faceStatusBadge_NoDetected.setText(QCoreApplication.translate("Form", u"  No Face detected", None))
        self.label_3.setText("")
        self.label_4.setText(QCoreApplication.translate("Form", u"No Image Detected", None))
        self.label_5.setText(QCoreApplication.translate("Form", u"Please insert a photo or use the camera to start facee recognition", None))
        self.uploadFileButton_2.setText(QCoreApplication.translate("Form", u"  Import Image", None))
        self.label_21.setText("")
        self.label_22.setText(QCoreApplication.translate("Form", u"Face Recognized", None))
        self.label_23.setText(QCoreApplication.translate("Form", u"Guest found in database", None))
        self.label_2.setText(QCoreApplication.translate("Form", u"?", None))
        self.label_31.setText(QCoreApplication.translate("Form", u"Face Not Recognized", None))
        self.label_32.setText(QCoreApplication.translate("Form", u"This person is not found in our database", None))
        self.label.setText(QCoreApplication.translate("Form", u"you can choose one of the following actions :", None))
        self.iconLabel_3.setText("")
        self.titleLabel_3.setText(QCoreApplication.translate("Form", u"Register New Guest", None))
        self.subtitleLabel_3.setText(QCoreApplication.translate("Form", u"Add this person to the system", None))
        self.pushButton_14.setText("")
        self.iconLabel_2.setText("")
        self.titleLabel_2.setText(QCoreApplication.translate("Form", u"Create Reservation", None))
        self.subtitleLabel_2.setText(QCoreApplication.translate("Form", u"Book a room for this guest", None))
        self.pushButton_13.setText("")
        self.label_6.setText("")
        self.label_7.setText(QCoreApplication.translate("Form", u"Waiting for Input", None))
        self.label_8.setText(QCoreApplication.translate("Form", u"Insert a photo or start the camera to begin recognition", None))
        self.label_63.setText("")
        self.label_64.setText(QCoreApplication.translate("Form", u"Detected Faces", None))
        self.facesNumber.setText(QCoreApplication.translate("Form", u" 0 Face", None))
        self.label_12.setText("")
        self.label_13.setText(QCoreApplication.translate("Form", u"No faces detected yet", None))
        self.label_14.setText(QCoreApplication.translate("Form", u"Insert an image or use the camera", None))
        self.label_66.setText("")
        self.label_69.setText(QCoreApplication.translate("Form", u"Quick Actions", None))
        self.label_20.setText("")
        self.viewReservationDetailText.setText(QCoreApplication.translate("Form", u"View reservation details", None))
        self.label_70.setText("")
        self.viewReservationDetailText_2.setText(QCoreApplication.translate("Form", u"Add Notes", None))
        self.label_24.setText("")
        self.label_25.setText(QCoreApplication.translate("Form", u"Guest Information", None))
        self.pushButton_10.setText(QCoreApplication.translate("Form", u"View Profile  ", None))
        self.avatrGuest.setText("")
        self.guestInfoName.setText("")
        self.label_34.setText("")
        self.label_35.setText(QCoreApplication.translate("Form", u"In Database", None))
        self.label_37.setText("")
        self.guestInfoEmail.setText("")
        self.label_27.setText("")
        self.guestInfoPhone.setText("")
        self.label_39.setText("")
        self.guestInfoPassport.setText("")
        self.label_54.setText("")
        self.label_55.setText(QCoreApplication.translate("Form", u"Current Reservations", None))
        self.label_56.setText("")
        self.label_57.setText(QCoreApplication.translate("Form", u"Deluxe Room", None))
        self.label_62.setText(QCoreApplication.translate("Form", u"Apr 28 - Apr 30, 2026", None))
        self.pushButton_11.setText("")
        self.label_9.setText("")
        self.label_10.setText(QCoreApplication.translate("Form", u"No Guest Selected", None))
        self.label_11.setText(QCoreApplication.translate("Form", u"Insert a photo to recognize the guest and view their information", None))
        self.label_38.setText("")
        self.guestInfoEmail_2.setText(QCoreApplication.translate("Form", u"-", None))
        self.label_29.setText("")
        self.guestInfoPhone_2.setText(QCoreApplication.translate("Form", u"-", None))
        self.label_42.setText("")
        self.guestInfoPassport_2.setText(QCoreApplication.translate("Form", u"-", None))
        self.label_67.setText("")
        self.label_68.setText(QCoreApplication.translate("Form", u"-", None))
        self.pushButton.setText(QCoreApplication.translate("Form", u"   Room Not Assigned", None))
        self.pushButton_12.setText("")
        self.avatrGuest_2.setText("")
        self.guestInfoNameInput.setText("")
        self.guestInfoNameInput.setPlaceholderText(QCoreApplication.translate("Form", u"Guest Name ", None))
        self.faceStatusBadge_detected_2.setText(QCoreApplication.translate("Form", u"   Face detected", None))
        self.faceStatusBadge_NoDetected_2.setText(QCoreApplication.translate("Form", u"  No Face detected", None))
        self.label_40.setText("")
        self.guestInfoEmailInput.setPlaceholderText(QCoreApplication.translate("Form", u"guest.exemple@gmail.com", None))
        self.label_28.setText("")
        self.guestInfoEmailInput_2.setPlaceholderText(QCoreApplication.translate("Form", u"+216 54 879 654", None))
        self.label_41.setText("")
        self.guestInfoEmailInput_3.setPlaceholderText(QCoreApplication.translate("Form", u"A08961244", None))
        self.label_58.setText("")
        self.label_59.setText(QCoreApplication.translate("Form", u"Current reservations", None))
        self.label_60.setText("")
        self.label_61.setText(QCoreApplication.translate("Form", u"Deluxe Room", None))
        self.label_65.setText(QCoreApplication.translate("Form", u"Apr 28 - Apr 30, 2026", None))
        self.pushButton_15.setText("")
        self.label_76.setText("")
        self.label_75.setText(QCoreApplication.translate("Form", u"Your Security, Our Priority", None))
        self.label_77.setText(QCoreApplication.translate("Form", u"Advanced face recognition for a safer and smarter stay", None))
    # retranslateUi

