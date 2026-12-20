from PySide6.QtCore import QVariantAnimation, QEasingCurve
from PySide6.QtWidgets import QPushButton
from PySide6.QtWidgets import QWidget
from PySide6.QtCore import Signal
from PySide6.QtCore import Qt



class HoverCollapsedButton(QPushButton):

    COLLAPSED = 40
    EXPANDED = 130

    def __init__(self, parent=None):
        super().__init__(parent)

        self._label = "Upload File"
        self._hovered = False

        self._anim = QVariantAnimation(self)
        self._anim.setDuration(200)
        self._anim.setEasingCurve(QEasingCurve.OutCubic)
        self._anim.valueChanged.connect(self.setFixedWidth)
        self._anim.finished.connect(self._on_finished)

        self.setFixedWidth(self.COLLAPSED)

    def set_label(self, text):

        self._label = text

        if self._hovered:
            self.setText("  " + self._label)

    def enterEvent(self, event):

        self._hovered = True
        self.setText("  " + self._label)
        self._animate(self.EXPANDED)

        super().enterEvent(event)

    def leaveEvent(self, event):

        self._hovered = False
        self._animate(self.COLLAPSED)

        super().leaveEvent(event)

    def _animate(self, width):

        self._anim.stop()
        self._anim.setStartValue(self.width())
        self._anim.setEndValue(width)
        self._anim.start()

    def _on_finished(self):

        if not self._hovered:
            self.setText("")


class ClickableWidget(QWidget):
    clicked = Signal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setAttribute(Qt.WA_StyledBackground, True)   # lets QSS draw background + border
        self.setCursor(Qt.PointingHandCursor)             # optional: hand cursor on hover

    def mousePressEvent(self, event):
        self.clicked.emit()
        super().mousePressEvent(event)