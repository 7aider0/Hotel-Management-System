from PySide6.QtWidgets import QWidget

from UI.components.Custom_Widget_Background import set_avatar, Selector
from UI.components.Ui_Components.FaceDetectedCard_UI import Ui_Form

class FaceCard(QWidget) :
    def __init__(self,faceData , parent=None):
        super().__init__(parent)
        self.ui = Ui_Form()
        self.ui.setupUi(self)
        self.faceData = faceData

        set_avatar(self.ui.avatar_label, faceData["image"], radius=23)
        self.ui.name_label.setText(faceData["full_name"])
        self.ui.accuracy_label.setText(faceData["accuracy"])

