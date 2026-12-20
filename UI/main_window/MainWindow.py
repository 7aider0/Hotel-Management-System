import faulthandler, sys
faulthandler.enable()
sys.excepthook = lambda *a: sys.__excepthook__(*a)

from PySide6.QtWidgets import QApplication, QMainWindow , QButtonGroup

from UI.pages.ClientSearch.ClientSearchPage import ClientSearchPage
from UI.pages.Home.HomePage import HomePage
from UI.pages.Reservations.ReservationsPage import ReservationsPage
from UI.pages.Guests.GuestsPage import GuestsPage
from UI.pages.CheckIn.CheckInPage import CheckInPage
from UI.pages.Reports.ReportsPage import ReportsPage
from UI.pages.Settings.SettingsPage import SettingsPage
from UI.main_window.MainWindow_UI import Ui_MainWindow



class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()


        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.homePage = HomePage()
        self.reservationPage = ReservationsPage()
        self.searchClient = ClientSearchPage()
        self.guestsPage = GuestsPage()
        self.checkInPage = CheckInPage()
        self.reportsPage = ReportsPage()
        self.settingsPage = SettingsPage()

        self.ui.stackedWidget.addWidget(self.homePage)
        self.ui.stackedWidget.addWidget(self.reservationPage)
        self.ui.stackedWidget.addWidget(self.searchClient)
        self.ui.stackedWidget.addWidget(self.guestsPage)
        self.ui.stackedWidget.addWidget(self.checkInPage)
        self.ui.stackedWidget.addWidget(self.reportsPage)
        self.ui.stackedWidget.addWidget(self.settingsPage)

        self.group = QButtonGroup(self)
        self.group.addButton(self.ui.homeBtn,0)
        self.group.addButton(self.ui.reservationBtn,1)
        self.group.addButton(self.ui.searchBtn,2)
        self.group.addButton(self.ui.guestsBtn,3)
        self.group.addButton(self.ui.checkInBtn,4)
        self.group.addButton(self.ui.reportsBtn,5)
        self.group.addButton(self.ui.settingsBtn,6)
        self.group.idClicked.connect(self.navigatePages)
        #self.group.idClicked.connect(self.ui.sta ckedWidget.setCurrentIndex)


    def navigatePages(self, index):
        match index:
            case 0 : self.ui.stackedWidget.setCurrentWidget(self.homePage)
            case 1: self.ui.stackedWidget.setCurrentWidget(self.reservationPage)
            case 2 : self.ui.stackedWidget.setCurrentWidget(self.searchClient)
            case 3: self.ui.stackedWidget.setCurrentWidget(self.guestsPage)
            case 4: self.ui.stackedWidget.setCurrentWidget(self.checkInPage)
            case 5: self.ui.stackedWidget.setCurrentWidget(self.reportsPage)
            case 6: self.ui.stackedWidget.setCurrentWidget(self.settingsPage)

#app = QApplication([])
#window = MainWindow()
#window.show()
#app.exec()