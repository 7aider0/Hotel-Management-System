from PySide6.QtWidgets import QWidget
from UI.pages.Home.HomePage_UI import Ui_Form

class HomePage(QWidget) :
    def __init__(self):
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)
