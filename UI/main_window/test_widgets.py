import sys
from PySide6.QtWidgets import QApplication

app = QApplication(sys.argv)

# only now import everything else
import cv2
import face_recognition   # or torch / insightface / etc.
from UI.main_window import MainWindow

window = MainWindow()
window.show()
sys.exit(app.exec())