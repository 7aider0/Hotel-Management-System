from PySide6.QtWidgets import QWidget
from UI.pages.Reports.ReportsPage_UI import Ui_Form


class ReportsPage(QWidget) :
    def __init__(self):
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)