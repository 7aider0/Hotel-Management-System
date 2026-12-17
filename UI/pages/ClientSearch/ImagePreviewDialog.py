import os
import shutil
import tempfile

from PySide6.QtCore import Qt, QRectF, QPointF, Signal
from PySide6.QtGui import (QColor, QFont, QImage, QImageReader, QLinearGradient,
                           QPainter, QPainterPath, QPen, QRadialGradient)
from PySide6.QtWidgets import (QAbstractButton, QDialog, QFileDialog, QFrame,
                               QGraphicsDropShadowEffect, QPushButton,
                               QScrollArea, QWidget)


def rounded(rect, radius):
    path = QPainterPath()
    path.addRoundedRect(rect, radius, radius)
    return path


def font(px, weight=QFont.Medium):
    f = QFont()
    f.setFamilies(["Inter", "Segoe UI", "Arial"])
    f.setPixelSize(px)
    f.setWeight(weight)
    return f


def icon_pen(color="#E8E6FF", width=1.8):
    return QPen(QColor(color), width, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin)


class Button(QPushButton):
    """Rounded button that paints its own background, icon and text."""

    def __init__(self, parent, rect, text="", icon=None, kind="normal"):
        super().__init__(text, parent)
        self.icon_name, self.kind = icon, kind
        self.setGeometry(*rect)
        self.setAutoDefault(False)
        self.setCursor(Qt.PointingHandCursor)
        if kind == "primary":
            glow = QGraphicsDropShadowEffect(self)
            glow.setBlurRadius(22)
            glow.setOffset(0, 0)
            glow.setColor(QColor("#5B2BFF"))
            self.setGraphicsEffect(glow)

    def paintEvent(self, event):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        r = QRectF(self.rect()).adjusted(0.5, 0.5, -0.5, -0.5)

        if self.kind == "primary":
            fill = QLinearGradient(r.topLeft(), r.bottomRight())
            fill.setColorAt(0, QColor("#3A0BE0"))
            fill.setColorAt(0.5, QColor("#4310F5"))
            fill.setColorAt(1, QColor("#3511C4"))
            border = QColor("#8B6CFF")
        else:
            fill = QColor("#1B1C55" if self.kind != "tool" else "#0C0E35")
            border = QColor("#282A68" if self.kind != "tool" else "#181A48")
        p.setPen(QPen(border, 1))
        p.setBrush(fill)
        p.drawRoundedRect(r, 10, 10)
        if self.underMouse():
            p.setBrush(QColor(255, 255, 255, 40 if self.isDown() else 20))
            p.drawRoundedRect(r, 10, 10)

        p.setFont(font(12))
        text_w = p.fontMetrics().horizontalAdvance(self.text())
        icon_w = 16 if self.icon_name else 0
        gap = 9 if self.text() and self.icon_name else 0
        x = (self.width() - icon_w - gap - text_w) / 2
        if self.icon_name:
            self.draw_icon(p, QRectF(x, self.height() / 2 - 8, 16, 16))
        p.setPen(QColor("#EDEBFF"))
        p.drawText(QRectF(x + icon_w + gap, 0, text_w + 2, self.height()),
                   Qt.AlignVCenter, self.text())

    def draw_icon(self, p, b):
        p.setPen(icon_pen())
        p.setBrush(Qt.NoBrush)
        c = b.center()
        x, y = c.x(), c.y()
        line = lambda x1, y1, x2, y2: p.drawLine(QPointF(x + x1, y + y1),
                                                 QPointF(x + x2, y + y2))
        if self.icon_name == "plus":
            line(-7, 0, 7, 0)
            line(0, -7, 0, 7)
        elif self.icon_name == "minus":
            line(-7, 0, 7, 0)
        elif self.icon_name == "close":
            line(-6, -6, 6, 6)
            line(-6, 6, 6, -6)
        elif self.icon_name == "check":
            line(-7, 0, -2, 5)
            line(-2, 5, 7, -5)
        elif self.icon_name == "reset":
            p.drawArc(QRectF(x - 7, y - 7, 14, 14), 150 * 16, -300 * 16)
            line(-6, -4, -7, -8)
            line(-6, -4, -2, -5)
        elif self.icon_name == "fit":
            for sx in (-1, 1):
                for sy in (-1, 1):
                    line(sx * 8, sy * 8, sx * 3, sy * 8)
                    line(sx * 8, sy * 8, sx * 8, sy * 3)


class Thumbnail(QAbstractButton):
    """One photo in the sidebar. The selected one gets a border and badge."""

    def __init__(self, parent, image):
        super().__init__(parent)
        self.setFixedSize(98, 95)
        self.setCheckable(True)
        self.setCursor(Qt.PointingHandCursor)
        # center-crop once, so repainting stays fast with large photos
        ratio = 86 / 83
        w = int(min(image.width(), image.height() * ratio))
        h = int(w / ratio)
        square = image.copy((image.width() - w) // 2,
                            (image.height() - h) // 2, w, h)
        self.preview = square.scaled(172, 166, Qt.IgnoreAspectRatio,
                                     Qt.SmoothTransformation)

    def paintEvent(self, event):
        p = QPainter(self)
        p.setRenderHints(QPainter.Antialiasing | QPainter.SmoothPixmapTransform)
        thumb = QRectF(6, 9, 86, 83)
        p.save()
        p.setClipPath(rounded(thumb, 8))
        p.drawImage(thumb, self.preview)
        p.restore()
        if not self.isChecked():
            p.setPen(QPen(QColor("#8B6CFF" if self.underMouse()
                                 else "#3A3D80"), 1.5))
            p.drawRoundedRect(thumb, 8, 8)
            return
        p.setPen(QPen(QColor(123, 92, 255, 70), 5))
        p.drawRoundedRect(thumb, 8, 8)
        p.setPen(QPen(QColor("#8B6CFF"), 2))
        p.drawRoundedRect(thumb, 8, 8)
        p.setPen(Qt.NoPen)
        p.setBrush(QColor("#10E58C"))
        p.drawEllipse(QPointF(84, 13), 11, 11)
        p.setPen(icon_pen("#FFFFFF", 2.2))
        p.drawLine(QPointF(79, 13), QPointF(82.5, 16.5))
        p.drawLine(QPointF(82.5, 16.5), QPointF(89, 10))


class AddTile(QAbstractButton):
    """The dashed "Add photos" box at the end of the list."""

    def __init__(self, parent):
        super().__init__(parent)
        self.setFixedSize(98, 101)
        self.setCursor(Qt.PointingHandCursor)

    def paintEvent(self, event):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        color = "#8B6CFF" if self.underMouse() else "#3A3D80"
        p.setPen(QPen(QColor(color), 1, Qt.DashLine))
        p.drawRoundedRect(QRectF(5.5, 4.5, 87, 93), 8, 8)
        p.setPen(icon_pen("#AFAEE0"))
        p.drawLine(QPointF(41, 33), QPointF(57, 33))
        p.drawLine(QPointF(49, 25), QPointF(49, 41))
        p.setPen(QColor("#BDBCE8"))
        p.setFont(font(12, QFont.Normal))
        p.drawText(QRectF(5, 50, 88, 36), Qt.AlignCenter, "Add\nPhotos")


class Canvas(QWidget):
    """Checkerboard area with the photo and a movable, resizable crop box."""

    zoomChanged = Signal(int)
    HOME = QRectF(59, 16, 251, 220)   # default crop box, canvas coordinates
    AREA = QRectF(59, 0, 305, 248)    # area the photo fills at 100%

    def __init__(self, parent):
        super().__init__(parent)
        self.setGeometry(128, 6, 512, 248)
        self.setMouseTracking(True)
        self.image = QImage()
        self.zoom = 100
        self.box = QRectF(self.HOME)
        self.drag = None

    def image_rect(self):
        if self.image.isNull():
            return QRectF()
        scale = max(self.AREA.width() / self.image.width(),
                    self.AREA.height() / self.image.height()) * self.zoom / 100
        w, h = self.image.width() * scale, self.image.height() * scale
        c = self.AREA.center()
        return QRectF(c.x() - w / 2, c.y() - h / 2, w, h)

    def set_zoom(self, value):
        self.zoom = max(50, min(300, value))
        self.zoomChanged.emit(self.zoom)
        self.update()

    def reset(self):
        self.box = QRectF(self.HOME)
        self.set_zoom(100)

    def cropped(self):
        if self.image.isNull():
            return QImage()
        img = self.image_rect()
        scale = self.image.width() / img.width()
        area = self.box.intersected(img).translated(-img.topLeft())
        return self.image.copy(QRectF(area.topLeft() * scale,
                                      area.size() * scale).toRect())

    def handles(self):
        b = self.box
        return [b.topLeft(), b.topRight(), b.bottomLeft(), b.bottomRight(),
                QPointF(b.left(), b.center().y()),
                QPointF(b.right(), b.center().y())]

    def handle_at(self, pos):
        for i, h in enumerate(self.handles()):
            if (h - pos).manhattanLength() < 14:
                return i
        return "move" if self.box.contains(pos) else None

    def mousePressEvent(self, event):
        hit = self.handle_at(event.position())
        if hit is not None:
            self.drag = (hit, event.position(), QRectF(self.box))

    def mouseMoveEvent(self, event):
        pos = event.position()
        if not self.drag:
            cursors = [Qt.SizeFDiagCursor, Qt.SizeBDiagCursor,
                       Qt.SizeBDiagCursor, Qt.SizeFDiagCursor,
                       Qt.SizeHorCursor, Qt.SizeHorCursor]
            hit = self.handle_at(pos)
            self.setCursor(Qt.ArrowCursor if hit is None else
                           Qt.SizeAllCursor if hit == "move" else cursors[hit])
            return
        hit, start, box = self.drag
        d = pos - start
        box = QRectF(box)    # copy, so the starting box stays unchanged
        W, H = self.width(), self.height()
        if hit == "move":
            box.moveLeft(max(0, min(W - box.width(), box.left() + d.x())))
            box.moveTop(max(0, min(H - box.height(), box.top() + d.y())))
        else:
            if hit in (0, 2, 4):
                box.setLeft(max(0, min(box.right() - 30, box.left() + d.x())))
            else:
                box.setRight(min(W, max(box.left() + 30, box.right() + d.x())))
            if hit in (0, 1):
                box.setTop(max(0, min(box.bottom() - 30, box.top() + d.y())))
            elif hit in (2, 3):
                box.setBottom(min(H, max(box.top() + 30, box.bottom() + d.y())))
        self.box = box
        self.update()

    def mouseReleaseEvent(self, event):
        self.drag = None

    def wheelEvent(self, event):
        self.set_zoom(self.zoom + (10 if event.angleDelta().y() > 0 else -10))

    def paintEvent(self, event):
        p = QPainter(self)
        p.setRenderHints(QPainter.Antialiasing | QPainter.SmoothPixmapTransform)
        p.setClipPath(rounded(QRectF(self.rect()), 8))
        for y in range(0, self.height(), 8):
            for x in range(0, self.width(), 8):
                dark = (x // 8 + y // 8) % 2
                p.fillRect(x, y, 8, 8, QColor("#1D1E33" if dark else "#27283D"))

        if not self.image.isNull():
            p.drawImage(self.image_rect(), self.image)
            # darken everything outside the crop box
            outside = QPainterPath()
            outside.addRect(QRectF(self.rect()))
            inside = QPainterPath()
            inside.addRect(self.box)
            p.fillPath(outside.subtracted(inside), QColor(8, 9, 30, 110))

        b = self.box
        p.setPen(QPen(QColor(255, 255, 255, 80), 1))
        for i in (1, 2):
            x = b.left() + b.width() * i / 3
            y = b.top() + b.height() * i / 3
            p.drawLine(QPointF(x, b.top()), QPointF(x, b.bottom()))
            p.drawLine(QPointF(b.left(), y), QPointF(b.right(), y))
        p.setPen(QPen(QColor("#8F78FF"), 1.5))
        p.setBrush(Qt.NoBrush)
        p.drawRect(b)

        p.setClipping(False)
        p.setPen(QPen(QColor("#7B5CFF"), 1))
        p.setBrush(QColor("#F4F2FF"))
        for h in self.handles():
            p.drawRoundedRect(QRectF(h.x() - 4.5, h.y() - 4.5, 9, 9), 1.5, 1.5)


class ImagePreviewDialog(QDialog):
    """Preview and crop. After exec() succeeds, read cropped_paths."""

    def __init__(self, path, parent=None):
        super().__init__(parent)
        self.cropped_paths = []
        self.photos = []     # one dict per photo: path, image, box, zoom, thumb
        self.current = -1
        self.setWindowTitle("Crop photo")
        self.setFixedSize(653, 320)

        self.canvas = Canvas(self)

        # scrollable photo list (mouse wheel scrolls it)
        self.scroll = QScrollArea(self)
        self.scroll.setGeometry(17, 9, 98, 292)
        self.scroll.setFrameShape(QFrame.NoFrame)
        self.scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.scroll.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.scroll.setStyleSheet("background:transparent")
        self.strip = QWidget()
        self.scroll.setWidget(self.strip)
        self.scroll.viewport().setAutoFillBackground(False)
        self.strip.setAutoFillBackground(False)
        self.add_tile = AddTile(self.strip)
        self.add_tile.clicked.connect(self.choose_images)
        self.layout_strip()

        plus = Button(self, (598, 85, 32, 33), icon="plus", kind="tool")
        minus = Button(self, (598, 146, 32, 33), icon="minus", kind="tool")
        fit = Button(self, (598, 199, 32, 32), icon="fit", kind="tool")
        plus.clicked.connect(lambda: self.canvas.set_zoom(self.canvas.zoom + 10))
        minus.clicked.connect(lambda: self.canvas.set_zoom(self.canvas.zoom - 10))
        fit.clicked.connect(lambda: self.canvas.set_zoom(100))

        # children of the window that sit on top of the canvas
        self.zoom_label = QPushButton("100%", self)
        self.zoom_label.setGeometry(594, 123, 40, 18)
        self.zoom_label.setAutoDefault(False)
        self.zoom_label.setFont(font(11))
        self.zoom_label.setAttribute(Qt.WA_TransparentForMouseEvents)
        self.zoom_label.setStyleSheet(
            "QPushButton{background:transparent;border:none;color:#EDEBFF}")
        self.canvas.zoomChanged.connect(
            lambda z: self.zoom_label.setText(f"{z}%"))

        reset = Button(self, (122, 267, 93, 39), "Reset", "reset")
        cancel = Button(self, (225, 267, 97, 39), "Cancel", "close")
        confirm = Button(self, (499, 267, 141, 39), "Confirm Selection",
                         "check", "primary")
        reset.clicked.connect(self.canvas.reset)
        cancel.clicked.connect(self.reject)
        confirm.clicked.connect(self.confirm)

        self.add_photo(path)

    def add_photo(self, path):
        """Add a photo to the list (or find it) and select it."""
        for i, photo in enumerate(self.photos):
            if photo["path"] == path:
                self.select(i)
                return
        reader = QImageReader(path)
        reader.setAutoTransform(True)    # respect phone photo rotation
        image = reader.read()
        if image.isNull():
            return
        index = len(self.photos)
        thumb = Thumbnail(self.strip, image)
        thumb.clicked.connect(lambda _=False, i=index: self.select(i))
        thumb.show()
        self.photos.append({"path": path, "image": image, "thumb": thumb,
                            "box": QRectF(Canvas.HOME), "zoom": 100})
        self.layout_strip()
        self.select(index)

    def layout_strip(self):
        y = 0
        for photo in self.photos:
            photo["thumb"].move(0, y)
            y += photo["thumb"].height()
        self.add_tile.move(0, y)
        self.strip.resize(98, y + self.add_tile.height())

    def select(self, index):
        # remember the crop and zoom of the photo we are leaving
        if self.current >= 0:
            old = self.photos[self.current]
            old["box"] = QRectF(self.canvas.box)
            old["zoom"] = self.canvas.zoom
        self.current = index
        photo = self.photos[index]
        for i, other in enumerate(self.photos):
            other["thumb"].setChecked(i == index)
        self.canvas.image = photo["image"]
        self.canvas.box = QRectF(photo["box"])
        self.canvas.set_zoom(photo["zoom"])
        self.scroll.ensureWidgetVisible(photo["thumb"], 0, 0)

    def choose_images(self):
        paths, _ = QFileDialog.getOpenFileNames(
            self, "Choose photos", "",
            "Images (*.png *.jpg *.jpeg *.bmp *.webp)")
        for path in paths:
            self.add_photo(path)

    def confirm(self):
        """Save a cropped copy of every photo in the list, then close."""
        if not self.photos:
            return
        shown = self.current
        crops = []
        for i in range(len(self.photos)):
            self.select(i)          # loads this photo's own crop and zoom
            crop = self.canvas.cropped()
            if crop.isNull():       # crop box is off the photo: show it
                return
            crops.append(crop)

        folder = tempfile.mkdtemp(prefix="faces_")
        paths = []
        for i, crop in enumerate(crops):
            path = os.path.join(folder, f"photo_{i + 1}.png")
            if not crop.save(path):
                shutil.rmtree(folder, ignore_errors=True)
                self.select(shown)
                return
            paths.append(path)
        self.cropped_paths = paths    # same order as the sidebar
        self.accept()

    def paintEvent(self, event):
        p = QPainter(self)
        p.setRenderHints(QPainter.Antialiasing)
        p.fillRect(self.rect(), QColor("#07082A"))

        # main panel
        panel = QRectF(3.5, -8, 646, 326)
        fill = QLinearGradient(0, 0, 653, 320)
        fill.setColorAt(0, QColor("#141650"))
        fill.setColorAt(0.5, QColor("#0D0F3A"))
        fill.setColorAt(1, QColor("#171468"))
        p.setPen(QPen(QColor("#3B2FA8"), 1))
        p.setBrush(fill)
        p.drawRoundedRect(panel, 12, 12)

        glow = QRadialGradient(570, 290, 140)
        glow.setColorAt(0, QColor(70, 30, 255, 70))
        glow.setColorAt(1, QColor(70, 30, 255, 0))
        p.fillPath(rounded(panel, 12), glow)

        # sidebar and canvas frame
        p.setPen(QPen(QColor("#24276A"), 1))
        p.setBrush(QColor(22, 24, 72, 150))
        p.drawRoundedRect(QRectF(12.5, 3.5, 108, 303), 10, 10)
        p.setPen(QPen(QColor("#4A62A8"), 1))
        p.setBrush(Qt.NoBrush)
        p.drawRoundedRect(QRectF(127.5, 5.5, 513, 249), 9, 9)