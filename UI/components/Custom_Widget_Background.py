
from pathlib import Path

from PySide6.QtWidgets import (
    QWidget,
    QFrame,
    QGraphicsEffect,
    QGraphicsDropShadowEffect
)

from PySide6.QtGui import (
    QPen,
    QPixmap,
    QPainterPath,
    QColor,
    QTransform,
    QPainter
)

from PySide6.QtCore import (
    Qt,
    QObject,
    QEvent,
    QVariantAnimation,
    QEasingCurve,
    QRectF
)

# Centralized project paths
from config.paths import IMAGES_DIR


# =====================================================
# BACKGROUND PAINTER
# =====================================================

class BackgroundPainter:

    def setup_background(
        self,
        filename,
        borderRadius,
        borderWidth,
        borderColor=None
    ):

        image_path = IMAGES_DIR / filename

        self.background = QPixmap(str(image_path))

        if self.background.isNull():
            raise FileNotFoundError(
                f"Background image not found: {image_path}"
            )

        self.border_radius = borderRadius
        self.border_width = borderWidth

        if borderColor:
            self.border_color = QColor(borderColor)
        else:
            self.border_color = QColor("#643cbc")

    def paintEvent(self, event):

        painter = QPainter(self)

        painter.setRenderHint(
            QPainter.RenderHint.Antialiasing
        )

        painter.setRenderHint(
            QPainter.RenderHint.SmoothPixmapTransform
        )

        rect = QRectF(self.rect()).adjusted(
            self.border_width / 2,
            self.border_width / 2,
            -self.border_width / 2,
            -self.border_width / 2
        )

        path = QPainterPath()

        path.addRoundedRect(
            rect,
            self.border_radius,
            self.border_radius
        )

        painter.setClipPath(path)

        scaled = self.background.scaled(
            self.size(),
            Qt.AspectRatioMode.KeepAspectRatioByExpanding,
            Qt.TransformationMode.SmoothTransformation
        )

        x = (self.width() - scaled.width()) // 2
        y = (self.height() - scaled.height()) // 2

        painter.drawPixmap(x, y, scaled)

        painter.setClipping(False)

        pen = QPen(self.border_color)
        pen.setWidthF(self.border_width)

        painter.setPen(pen)
        painter.setBrush(Qt.BrushStyle.NoBrush)

        painter.drawPath(path)


# =====================================================
# CUSTOM BACKGROUND WIDGETS
# =====================================================

class CustomSideBarWidgetBackground(BackgroundPainter, QWidget):

    def __init__(self, parent=None):

        super().__init__(parent)

        self.setup_background(
            "sideBarBackground.png",
            0,
            1,
            "#5A5A4DDC"
        )


class CustomWidgetBackground(BackgroundPainter, QWidget):

    def __init__(self, parent=None):

        super().__init__(parent)

        self.setup_background(
            "face_recognition_hero_banner.png",
            18,
            1
        )


class CustomBellFrameBackground(BackgroundPainter, QFrame):

    def __init__(self, parent=None):

        super().__init__(parent)

        self.setup_background(
            "bell_banner_card.png",
            18,
            1
        )


class CustomCameraFrameBackground(BackgroundPainter, QFrame):

    def __init__(self, parent=None):

        super().__init__(parent)

        self.setup_background(
            "face_detection_photo.png",
            18,
            1
        )


class CustomResultCameraDetectionBackground(BackgroundPainter, QFrame):

    def __init__(self, parent=None):

        super().__init__(parent)

        self.setup_background(
            "succesResultDetection_photo.png",
            18,
            0,
            "transparent"
        )


class CustomSecurityFrameBackground(BackgroundPainter, QFrame):

    def __init__(self, parent=None):

        super().__init__(parent)

        self.setup_background(
            "securityBackground_photo.png",
            18,
            1
        )


# =====================================================
# FLIP ANIMATION EFFECT
# =====================================================

class FlipEffect(QGraphicsEffect):

    def __init__(self, widget):

        super().__init__(widget)

        self.angle = 0

        widget.setGraphicsEffect(self)

        self.anim = QVariantAnimation(self)

        self.anim.setStartValue(0.0)
        self.anim.setEndValue(360.0)

        self.anim.setDuration(1000)

        self.anim.setEasingCurve(
            QEasingCurve.InOutCubic
        )

        self.anim.valueChanged.connect(
            self.set_angle
        )

        widget.installEventFilter(self)

    def eventFilter(self, obj, event):

        if (
            event.type() == QEvent.Type.Enter
            and self.anim.state() != QVariantAnimation.State.Running
        ):

            self.anim.start()

        return False

    def set_angle(self, value):

        self.angle = value
        self.update()

    def draw(self, painter):

        if self.angle % 360 == 0:

            self.drawSource(painter)
            return

        pixmap = self.sourcePixmap(
            Qt.CoordinateSystem.LogicalCoordinates
        )

        if pixmap.isNull():
            return

        rect = self.sourceBoundingRect()
        center = rect.center()

        # Avoid mirrored text on the back side
        angle = (
            self.angle + 180
            if 90 < self.angle < 270
            else self.angle
        )

        transform = QTransform()

        transform.translate(
            center.x(),
            center.y()
        )

        transform.rotate(
            angle,
            Qt.Axis.YAxis
        )

        transform.translate(
            -center.x(),
            -center.y()
        )

        painter.setRenderHint(
            QPainter.RenderHint.SmoothPixmapTransform
        )

        painter.setTransform(transform, True)

        painter.drawPixmap(
            rect.topLeft().toPoint(),
            pixmap
        )


# =====================================================
# AVATAR MANAGER
# =====================================================

def set_avatar(
    label,
    filename,
    size=208,
    isRadius=True,
    radius=None
):

    # Load image from centralized Images directory
    image_path = IMAGES_DIR / filename
    print(image_path)
    src = QPixmap(str(image_path))

    if src.isNull():

        raise FileNotFoundError(
            f"Avatar image not found: {image_path}"
        )

    src = src.scaled(
        size,
        size,
        Qt.AspectRatioMode.KeepAspectRatioByExpanding,
        Qt.TransformationMode.SmoothTransformation
    )

    out = QPixmap(size, size)

    out.fill(Qt.GlobalColor.transparent)

    painter = QPainter(out)

    painter.setRenderHint(
        QPainter.RenderHint.Antialiasing
    )

    if isRadius:

        r = size / 2 if radius is None else radius

        shape = QPainterPath()

        shape.addRoundedRect(
            0,
            0,
            size,
            size,
            r,
            r
        )

        painter.setClipPath(shape)

    painter.drawPixmap(
        (size - src.width()) // 2,
        (size - src.height()) // 2,
        src
    )

    painter.end()

    label.setAlignment(
        Qt.AlignmentFlag.AlignCenter
    )

    label.setPixmap(out)

    # Avatar glow effect
    glow = QGraphicsDropShadowEffect(label)

    glow.setBlurRadius(30)
    glow.setOffset(0, 0)

    glow.setColor(
        QColor(46, 242, 176, 200)
    )

    label.setGraphicsEffect(glow)


# =====================================================
# CARD SELECTOR
# =====================================================

class Selector(QObject):

    def __init__(self, items, parent=None):

        super().__init__(parent)

        self.items = items

        for item in items:
            item.installEventFilter(self)

    def eventFilter(self, obj, event):

        if event.type() == QEvent.Type.MouseButtonPress:

            new_state = not obj.property("selected")

            for item in self.items:

                item.setProperty(
                    "selected",
                    new_state if item is obj else False
                )

                item.style().unpolish(item)
                item.style().polish(item)

        return False
