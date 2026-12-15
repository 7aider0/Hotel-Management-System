from PySide6.QtWidgets import QWidget

from UI.pages.CheckIn.CheckInPage_UI import Ui_Form


class CheckInPage(QWidget) :
    def __init__(self):
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)