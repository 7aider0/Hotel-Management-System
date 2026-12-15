from PySide6.QtWidgets import QWidget

from UI.components.Custom_Widget_Background import FlipEffect, set_avatar, Selector
from UI.pages.ClientSearch.ClientSearchPage_UI import Ui_Form


class ClientSearchPage(QWidget) :
    def __init__(self):
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)

        # Add animation Flip Card when i hover on it
        FlipEffect(self.ui.result_detection_camera)

        set_avatar(self.ui.avatrGuest, "guest_photo.png")
        set_avatar(self.ui.guestDetectedFace1, "guest_photo.png", radius=23)
        self.selector = Selector([self.ui.guestCard1])