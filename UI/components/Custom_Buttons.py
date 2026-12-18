from PySide6.QtCore import QVariantAnimation, QEasingCurve
from PySide6.QtWidgets import QPushButton
from PySide6.QtWidgets import QWidget
from PySide6.QtCore import Signal


class HoverCollapsedButton(QPushButton):
    COLLAPSED = 40   # width when not hovered (same as the height)
    EXPANDED = 130   # width when hovered

    def __init__(self, parent=None):
        super().__init__(parent)
        self._label = "Upload File"
        self._anim = QVariantAnimation(self)
        self._anim.setDuration(200)
        self._anim.setEasingCurve(QEasingCurve.OutCubic)
        self._anim.valueChanged.connect(self.setFixedWidth)
        self._anim.finished.connect(self._on_finished)
        self.setFixedWidth(self.COLLAPSED)

    def enterEvent(self, event):
        self.setText("  " + self._label)
        self._animate(self.EXPANDED)
        super().enterEvent(event)

    def leaveEvent(self, event):
        self._animate(self.COLLAPSED)
        super().leaveEvent(event)

    def _animate(self, width):
        self._anim.stop()
        self._anim.setStartValue(self.width())
        self._anim.setEndValue(width)
        self._anim.start()

    def _on_finished(self):
        if self.width() == self.COLLAPSED:
            self.setText("")

class ClickableWidget(QWidget):
    clicked = Signal()

    def mousePressEvent(self, event):
        self.clicked.emit()
        super().mousePressEvent(event)