from PySide6.QtWidgets import QWidget

from UI.components.Custom_Widget_Background import set_avatar, Selector
from UI.components.Ui_Components.FaceDetectedCard_UI import Ui_Form
from PySide6.QtCore import Signal

class FaceCard(QWidget) :
    add_requested = Signal(object)  # sends the card itself
    delete_requested = Signal(object)
    def __init__(self,faceData , parent=None):
        super().__init__(parent)
        self.ui = Ui_Form()
        self.ui.setupUi(self)
        self.faceData = faceData

        set_avatar(self.ui.avatar_label, faceData["image"], radius=23)
        self.ui.name_label.setText(faceData["full_name"])
        self.ui.accuracy_label.setText(faceData["accuracy"])

        self.ui.AddToDatabaseFaceDetectedItem.clicked.connect(
            lambda: self.add_requested.emit(self))
        self.ui.deleteFaceDetectedItem.clicked.connect(
            lambda: self.delete_requested.emit(self))
        # only unknown faces can be added
        self.ui.AddToDatabaseFaceDetectedItem.setVisible(
            faceData["statusRecognition"] != "Recognized")

