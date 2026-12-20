
from pathlib import Path
from tkinter import image_names
import cv2
from Recognition.CameraThreads import CaptureThread, DetectionThread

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
    QPainter,
    QImage
)

from PySide6.QtCore import (
    Qt,
    QObject,
    QEvent,
    QVariantAnimation,
    QEasingCurve,
    QRectF, Signal,QTimer
)

from Recognition.FaceRecognitionCamera import FaceRecognitionCamera
# Centralized project paths
from config.paths import IMAGES_DIR

from pathlib import Path
import numpy as np
from PySide6.QtGui import QImage, QPixmap

def to_pixmap(source):
    """Accepts a file name or path, a NumPy image, a QImage or a QPixmap."""
    if isinstance(source, QPixmap):
        return source
    if isinstance(source, QImage):
        return QPixmap.fromImage(source)
    if isinstance(source, np.ndarray):
        rgb = np.ascontiguousarray(source)   # needed for cropped faces
        h, w = rgb.shape[:2]
        image = QImage(rgb.data, w, h, 3 * w, QImage.Format_RGB888)
        return QPixmap.fromImage(image.copy())
    if isinstance(source, (str, Path)):
        return QPixmap(str(IMAGES_DIR / source))   # full paths work too
    raise TypeError(f"Unsupported image type: {type(source)}")


# =====================================================
# BACKGROUND PAINTER
# =====================================================

class BackgroundPainter:
    background = None
    border_radius = 0
    border_width = 0
    border_color = QColor("#643cbc")
    transform_mode = Qt.TransformationMode.SmoothTransformation

    def setup_background(self,filename,borderRadius,borderWidth,borderColor=None,isFilePathAbsolute=False,isOpenCVImage=False):

        if isOpenCVImage:

            # Convert OpenCV BGR image to RGB
            rgb_image = cv2.cvtColor(filename, cv2.COLOR_BGR2RGB)

            height, width, channels = rgb_image.shape

            # Convert NumPy array to QImage
            q_image = QImage(
                rgb_image.data,
                width,
                height,
                channels * width,
                QImage.Format.Format_RGB888
            )

            self.background = QPixmap.fromImage(q_image.copy())
            print(self.background)
        else:

            if isFilePathAbsolute:
                image_path = filename
            else:
                image_path = IMAGES_DIR / filename

            self.background = QPixmap(str(image_path))

        if self.background.isNull():
            raise FileNotFoundError("Could not load background image")

        self.border_radius = borderRadius
        self.border_width = borderWidth

        if borderColor:
            self.border_color = QColor(borderColor)
        else:
            self.border_color = QColor("#643cbc")

        self.update()


    def paintEvent(self, event):

        if self.background is None or self.background.isNull():
            return

        painter = QPainter(self)
        try:
            painter.setRenderHint(QPainter.RenderHint.Antialiasing)
            painter.setRenderHint(QPainter.RenderHint.SmoothPixmapTransform)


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
                self.transform_mode  # was SmoothTransformation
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
        finally:
            painter.end()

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
        self.background = QPixmap()

        self.border_radius = 0
        self.border_width = 0
        self.border_color = QColor("#643cbc")
        self.setup_background(
            "face_detection_photo.png",
            18,
            1
        )


class CustomCaptureVideoFrameBackground(BackgroundPainter, QFrame):

    detectedPersonesSignal = Signal(object, object, object)   # persons, faces, encodings
    transform_mode = Qt.TransformationMode.FastTransformation   # see section 4

    def __init__(self, parent=None):
        super().__init__(parent)
        self.border_radius = 20
        self.border_width = 2
        self.border_color = QColor("#643cbc")

        self.capture_thread = None
        self.detect_thread = None
        self.results = ([], [])        # (locations, persons)

    def start_camera(self):
        if self.capture_thread is not None:
            return
        self.capture_thread = CaptureThread(0, self)
        self.capture_thread.frameReady.connect(self.on_frame)

        self.detect_thread = DetectionThread(self.capture_thread, self)
        self.detect_thread.detectionReady.connect(self.on_detection)

        self.capture_thread.start()
        self.detect_thread.start()

    def stop_camera(self):
        if self.detect_thread:
            self.detect_thread.stop()
        if self.capture_thread:
            self.capture_thread.stop()
        self.detect_thread = self.capture_thread = None
        self.results = ([], [])

    def on_detection(self, locations, persons, faces, encodings):
        self.results = (locations, persons)
        self.detectedPersonesSignal.emit(persons, faces, encodings)

    def on_frame(self, frame):
        locations, persons = self.results
        for (top, right, bottom, left), person in zip(locations, persons):
            color = (0, 255, 0) if person else (0, 0, 255)
            label = person["full_name"] if person else "Unknown"
            cv2.rectangle(frame, (left, top), (right, bottom), color, 2)
            cv2.putText(frame, label, (left, max(top - 10, 15)),cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        h, w, ch = rgb.shape
        image = QImage(rgb.data, w, h, ch * w, QImage.Format.Format_RGB888)
        self.background = QPixmap.fromImage(image.copy())
        self.update()

    def closeEvent(self, event):
        self.stop_camera()
        super().closeEvent(event)


class CustomResultCameraDetectionBackground(BackgroundPainter, QFrame):

    def __init__(self, parent=None):

        super().__init__(parent)

        self.setup_background(
            "succesResultDetection_photo.png",
            18,
            0,
            "transparent"
        )

class CustomWaitingCameraDetectionBackground(BackgroundPainter, QFrame):

    def __init__(self, parent=None):

        super().__init__(parent)

        self.setup_background(
            "neonWaitingImageBackground_image.png",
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

def set_avatar(label, source, size=208, isRadius=True, radius=None,isGlowing=True):
    src = to_pixmap(source)

    if src.isNull():
        raise FileNotFoundError("Avatar image could not be loaded")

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

        shape.addRoundedRect(0,0,size,size,r,r)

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
    if isGlowing:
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

    selection_changed = Signal(object)

    def __init__(self, items, parent=None):
        super().__init__(parent)

        self.items = items
        self.selected_item = None

        for item in items:
            item.setProperty("selected", False)
            item.installEventFilter(self)

            for child in item.findChildren(QWidget):
                child.installEventFilter(self)

    def eventFilter(self, obj, event):

        if event.type() == QEvent.Type.MouseButtonPress:

            card = obj

            while card is not None and card not in self.items:
                card = card.parentWidget()

            if card is not None:

                if self.selected_item is card:
                    self.selected_item = None
                else:
                    self.selected_item = card

                for item in self.items:

                    selected = item is self.selected_item

                    item.setProperty("selected", selected)

                    visible_card = item.findChild( QWidget, "faceDetectedCard" )

                    if visible_card:
                        visible_card.setProperty("selected", selected)
                        visible_card.style().unpolish(visible_card)
                        visible_card.style().polish(visible_card)
                        visible_card.update()

                # Notify the main page
                self.selection_changed.emit(self.selected_item)

                return True

        return False

    def add_item(self, item):
        self.items.append(item)
        item.setProperty("selected", False)
        item.installEventFilter(self)
        for child in item.findChildren(QWidget):
            child.installEventFilter(self)

    def get_selected_item(self):
        return self.selected_item