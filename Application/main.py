import sys
import faulthandler
faulthandler.enable()

from PySide6.QtWidgets import QApplication

def main():
    app = QApplication(sys.argv)

    # import pages only after QApplication exists
    from UI.main_window.MainWindow import MainWindow

    window = MainWindow()
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()