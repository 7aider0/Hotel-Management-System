from datetime import date

from PySide6.QtCore import Qt, QLocale
from PySide6.QtGui import QColor, QPen, QTextCharFormat
from PySide6.QtWidgets import QCalendarWidget


class ReservationCalendar(QCalendarWidget):


    ARRIVAL = QColor(107, 180, 254)
    DEPARTURE = QColor(254, 193, 58)

    def __init__(self, parent=None):
        super().__init__(parent)
        self._arrivals = set()
        self._departures = set()
        self._filter_date = None

        self.setLocale(QLocale(QLocale.English))      # same language as the app
        self.setFirstDayOfWeek(Qt.Monday)
        self.setGridVisible(False)
        weekend = QTextCharFormat()
        weekend.setForeground(QColor("#b8b4e6"))
        self.setWeekdayTextFormat(Qt.Saturday, weekend)
        self.setWeekdayTextFormat(Qt.Sunday, weekend)

    def set_marks(self, arrivals, departures):
        self._arrivals = set(arrivals)
        self._departures = set(departures)
        self.updateCells()

    def set_filter_date(self, day):
        self._filter_date = day
        self.updateCells()

    def paintCell(self, painter, rect, qdate):
        day = date(qdate.year(), qdate.month(), qdate.day())
        in_month = qdate.month() == self.monthShown() and qdate.year() == self.yearShown()

        painter.save()
        painter.setRenderHint(painter.RenderHint.Antialiasing)
        box = rect.adjusted(3, 2, -3, -2)
        if day == self._filter_date:
            painter.setPen(Qt.NoPen)
            painter.setBrush(QColor("#7628FF"))
            painter.drawRoundedRect(box, 8, 8)
        elif day == date.today() and in_month:
            painter.setPen(QPen(QColor("#663BFF"), 1.5))
            painter.setBrush(Qt.NoBrush)
            painter.drawRoundedRect(box, 8, 8)
        painter.restore()

        super().paintCell(painter, rect, qdate)

        if not in_month:
            return
        dots = []
        if day in self._arrivals:
            dots.append(self.ARRIVAL)
        if day in self._departures:
            dots.append(self.DEPARTURE)
        painter.save()
        painter.setRenderHint(painter.RenderHint.Antialiasing)
        painter.setPen(Qt.NoPen)
        x = rect.center().x() - (len(dots) - 1) * 4
        y = rect.bottom() - 4
        for color in dots:
            painter.setBrush(color)
            painter.drawEllipse(int(x) - 2, y - 2, 4, 4)
            x += 8
        painter.restore()
