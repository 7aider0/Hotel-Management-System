from datetime import date, datetime
from html import escape

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (QWidget, QLabel, QHBoxLayout, QTableWidgetItem,
                               QHeaderView, QMessageBox)

from UI.pages.Reservations.ReservationsPage_UI import Ui_Form
from UI.pages.Reservations.dialogs.NewReservationDialog import NewReservationDialog
from database.tables import Reservations as repo

ROW_HEIGHT = 58  # height of one table row (px)
TABLE_HEADER_HEIGHT = 40# height of the grey header line (px)

# status -> (label, rgb)
STATUS = {
    "pending":    ("Pending",    "254,193,58"),
    "confirmed":  ("Confirmed",  "53,215,173"),
    "checked_in": ("Checked in", "107,180,254"),
    "completed":  ("Completed",  "156,152,213"),
    "cancelled":  ("Cancelled",  "247,86,94"),
    "no_show":    ("No-show",    "247,86,94"),
}
FACE = {
    "missing":    ("Missing",    "254,193,58"),
    "photo_sent": ("Photo sent", "107,180,254"),
    "enrolled":   ("Enrolled",   "53,215,173"),
    "declined":   ("Declined",   "156,152,213"),
}
SOURCE = {"phone": "Phone", "walk_in": "Walk-in"}
ACTIVE = ("pending", "confirmed", "checked_in")


def badge_style(rgb):
    return (f'font: 600 8pt "Inter"; color: rgb({rgb}); '
            f'background-color: rgba({rgb},25); border: 1px solid rgba({rgb},90); '
            f'border-radius: 11px; padding: 0 8px;')


def to_date(text):
    return datetime.strptime(text, "%Y-%m-%d").date()

# worst first: the reservation shows the status that needs the most attention
FACE_PRIORITY = ("missing", "photo_sent", "declined", "enrolled")


def get_guests(r):
    """All the persons of a reservation (can be an empty list)."""
    return [item["person"] for item in r.get("reservation_persons") or []
            if item.get("person")]


def guests_title(guests):
    """'Hiba Slouma', 'Hiba Slouma +2' or 'No guest'."""
    if not guests:
        return "No guest"
    extra = f" +{len(guests) - 1}" if len(guests) > 1 else ""
    return guests[0]["full_name"] + extra


def face_summary(guests):
    """Returns (worst face status, how many guests have it)."""
    statuses = [p.get("face_status") or "missing" for p in guests]
    for status in FACE_PRIORITY:
        if status in statuses:
            return status, statuses.count(status)
    return "missing", 0

class ReservationsPage(QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)

        self.all_rows = []          # everything loaded from Supabase
        self.status_filter = "all"
        self.selected_date = None   # python date or None (= all dates)
        self.page = 0
        self.selected_id = None # id of the reservation
        self.load_failed = False

        self._setup_table()
        self._connect_signals()
        self.ui.detailsCard.hide() # the details panel only appears after a click on a row


    def _setup_table(self):
        header = self.ui.reservationsTable.horizontalHeader()
        header.setStretchLastSection(False)
        header.setDefaultAlignment(Qt.AlignLeft | Qt.AlignVCenter)   # headers aligned with the cells
        header.setSectionResizeMode(0, QHeaderView.Stretch)
        for col, width in ((1, 85), (2, 165), (3, 135), (4, 125)):
            header.setSectionResizeMode(col, QHeaderView.Fixed)
            self.ui.reservationsTable.setColumnWidth(col, width)

#Connect every button to a method
    def _connect_signals(self):
        ui = self.ui
        # Filter buttons
        filters = {
            ui.filterAllBtn: "all", ui.filterConfirmedBtn: "confirmed",
            ui.filterCheckedInBtn: "checked_in", ui.filterPendingBtn: "pending",
            ui.filterCompletedBtn: "completed", ui.filterCancelledBtn: "cancelled",
            ui.filterNoShowBtn: "no_show", ui.filterFaceMissingBtn: "face_missing",
        }
        for button, key in filters.items():
            button.setMinimumWidth(button.sizeHint().width() + 8)
            button.clicked.connect(lambda _=False, k=key: self._set_filter(k))

        ui.searchInput.textChanged.connect(self._reset_page_and_render)
        ui.calendar.clicked.connect(self._on_date_clicked)
        ui.dateBtn.clicked.connect(self._clear_date)
        ui.prevPageBtn.clicked.connect(lambda: self._change_page(-1))
        ui.nextPageBtn.clicked.connect(lambda: self._change_page(1))
        ui.retryBtn.clicked.connect(self.load)
        ui.reservationsTable.itemSelectionChanged.connect(self._on_row_selected)
        ui.closeDetailsBtn.clicked.connect(self._close_details)

        # Real actions (update the database)
        ui.confirmBtn.clicked.connect(lambda: self._change_status("confirmed", "Confirm this reservation?"))
        ui.checkOutBtn.clicked.connect(lambda: self._change_status("completed", "Check this guest out?"))
        ui.noShowBtn.clicked.connect(lambda: self._change_status("no_show", "Mark as no-show? The guest never came."))
        ui.cancelBookingBtn.clicked.connect(lambda: self._change_status("cancelled", "Cancel this reservation?"))


        ui.newReservationBtn.clicked.connect(self._new_reservation)
        ui.emptyCreateBtn.clicked.connect(self._new_reservation)

        for button, name in ((ui.cameraCheckInBtn, "Check-in with camera"), # ToDo needs face recognition
                             (ui.manualCheckInBtn, "Manual check-in"),
                             (ui.editBtn, "Edit reservation"),
                             (ui.extendStayBtn, "Extend stay")):
            button.clicked.connect(lambda _=False, n=name: self._todo(n))


    def showEvent(self, event):
        # Reload every time the user opens the page: data is always fresh
        super().showEvent(event)
        self.load()

    def load(self):
        try:
            self.all_rows = repo.list_reservations()
            self.load_failed = False
        except Exception as error:
            print("Reservations load error:", error)
            self.load_failed = True
        self._refresh_stats()
        self._refresh_calendar_marks()
        self.render()

    def _filtered(self):

        rows = self.all_rows
        key = self.status_filter

        # 1. Filter by status / face status
        if key == "face_missing":
            rows = [
                r for r in rows
                if any(
                    item.get("person")
                    and item["person"].get("face_status") == "missing"
                    for item in r.get("reservation_persons", [])
                )
                   and r["status"] in ("pending", "confirmed")
            ]

        elif key != "all":
            rows = [r for r in rows if r["status"] == key]

        # 2. Search by guest name, phone, room number or reservation code
        text = self.ui.searchInput.text().strip().lower()

        if text:
            filtered = []

            for r in rows:

                guests = [
                    item["person"]
                    for item in r.get("reservation_persons", [])
                    if item.get("person")
                ]

                searchable = [
                    r.get("code", ""),
                    str(r.get("rooms", {}).get("number", "")),
                ]

                for person in guests:
                    searchable.extend([
                        person.get("full_name", ""),
                        str(person.get("phone") or ""),
                    ])

                if text in " ".join(searchable).lower():
                    filtered.append(r)

            rows = filtered

        # 3. Filter by selected calendar date
        if self.selected_date:
            day = self.selected_date.isoformat()

            rows = [
                r for r in rows
                if r["check_in"] <= day <= r["check_out"]
            ]
        print(" -------------- _filtered  -----------------------")
        print(rows)
        return sorted(rows, key=self._sort_key)

    @staticmethod
    def _sort_key(r):

        today = date.today().isoformat()
        status, ci, co = r["status"], r["check_in"], r["check_out"]
        if status in ("pending", "confirmed"):
            if ci == today:
                return (0, ci, r["code"])
            if ci > today:
                return (2, ci, r["code"])
            return (3, ci, r["code"])
        if status == "checked_in":
            return (1, co, r["code"])
        # completed / cancelled / no-show: most recent first
        return (4, "".join(chr(255 - ord(c)) for c in ci), r["code"])


    def _refresh_stats(self):
        today = date.today().isoformat()
        rows = self.all_rows
        arrivals = sum(1 for r in rows if r["status"] in ("pending", "confirmed") and r["check_in"] == today)
        departures = sum(1 for r in rows if r["status"] == "checked_in" and r["check_out"] == today)
        in_house = sum(r["adults"] + r["children"] for r in rows if r["status"] == "checked_in")
        pending = sum(1 for r in rows if r["status"] == "pending")
        self.ui.arrivalsValue.setText(str(arrivals))
        self.ui.departuresValue.setText(str(departures))
        self.ui.inHouseValue.setText(str(in_house))
        self.ui.pendingValue.setText(str(pending))

    def _refresh_calendar_marks(self):
        active = [r for r in self.all_rows if r["status"] in ACTIVE]
        self.ui.calendar.set_marks({to_date(r["check_in"]) for r in active},
                                   {to_date(r["check_out"]) for r in active})


    def _per_page(self):
        height = self.ui.listStack.height() - TABLE_HEADER_HEIGHT
        return max(3, height // ROW_HEIGHT)

    def render(self):
        ui = self.ui
        ui.listTitle.setText("Reservations List" if not self.selected_date
                             else f"Reservations · {self.selected_date:%a %d %b}")
        if self.load_failed:
            ui.listStack.setCurrentWidget(ui.errorPage)
            ui.paginationInfo.setText("")
            return

        rows = self._filtered()
        if not self.all_rows:
            ui.emptyTitle.setText("No reservations yet")
            ui.emptyText.setText("Reservations you create will appear here.")
            ui.emptyCreateBtn.show()
            ui.listStack.setCurrentWidget(ui.emptyPage)
            ui.paginationInfo.setText("")
            ui.pageLabel.setText("Page 1 / 1")
            return
        if not rows:
            ui.emptyTitle.setText("No results")
            ui.emptyText.setText("Try another search, filter or date.")
            ui.emptyCreateBtn.hide()
            ui.listStack.setCurrentWidget(ui.emptyPage)
            ui.paginationInfo.setText("")
            ui.pageLabel.setText("Page 1 / 1")
            return

        per_page = self._per_page()
        pages = max(1, -(-len(rows) // per_page))
        self.page = min(self.page, pages - 1)
        start = self.page * per_page
        chunk = rows[start:start + per_page]

        self._fill_table(chunk)
        ui.listStack.setCurrentWidget(ui.tablePage)
        ui.paginationInfo.setText(f"Showing {start + 1}–{start + len(chunk)} of {len(rows)} reservations")
        ui.pageLabel.setText(f"Page {self.page + 1} / {pages}")
        ui.prevPageBtn.setEnabled(self.page > 0)
        ui.nextPageBtn.setEnabled(self.page < pages - 1)

    def _fill_table(self, rows):
        table = self.ui.reservationsTable
        table.blockSignals(True)
        table.clearContents()
        table.setRowCount(len(rows))
        today = date.today()
        select_row = None

        for i, r in enumerate(rows):
            guests, room = get_guests(r), r["rooms"]
            ci, co = to_date(r["check_in"]), to_date(r["check_out"])
            nights = (co - ci).days
            finished = r["status"] in ("completed", "cancelled", "no_show")

            # empty items carry the selection colour + the reservation id
            for col in range(5):
                table.setItem(i, col, QTableWidgetItem(""))
            table.item(i, 0).setData(Qt.UserRole, r["id"])

            phone = next((str(p["phone"]) for p in guests if p.get("phone")), "")
            table.setCellWidget(i, 0, self._text_cell(guests_title(guests), phone or "No phone"))
            table.setCellWidget(i, 1, self._text_cell(room["number"], room["type"]))

            hint, color = self._stay_hint(r, ci, co, today)
            second = f'{nights} night{"s" if nights > 1 else ""}'
            if hint:
                second += f' · <span style="color:{color}">{hint}</span>'
            table.setCellWidget(i, 2, self._text_cell(f"{ci:%d %b} → {co:%d %b}", second, raw_bottom=True))

            table.setCellWidget(i, 3, self._badge(*STATUS[r["status"]]))
            table.setCellWidget(i, 4, self._face_cell(guests, finished))
            table.setRowHeight(i, ROW_HEIGHT)
            if r["id"] == self.selected_id:
                select_row = i

        table.blockSignals(False)
        if select_row is not None:
            table.selectRow(select_row)
        else:
            table.clearSelection()

    @staticmethod
    def _stay_hint(r, ci, co, today):

        status = r["status"]
        if status in ("pending", "confirmed"):
            days = (ci - today).days
            if days == 0:
                return "Arrives today", "#35d7ad"
            if days == 1:
                return "Arrives tomorrow", "#dccef9"
            if days > 1:
                return f"In {days} days", "#9c98d5"
            return "Arrival overdue", "#f7565e"
        if status == "checked_in":
            days = (co - today).days
            if days == 0:
                return "Leaves today", "#fec13a"
            if days == 1:
                return "Leaves tomorrow", "#dccef9"
            if days < 0:
                return "Check-out overdue", "#f7565e"
        return "", ""

    @staticmethod
    def _text_cell(top, bottom, raw_bottom=False):
        bottom_html = bottom if raw_bottom else escape(bottom)
        label = QLabel(
            f'<div style="font-size:10pt; font-weight:600; color:white;">{escape(top)}</div>'
            f'<div style="font-size:8pt; color:#9c98d5;">{bottom_html}</div>')
        label.setTextFormat(Qt.RichText)
        label.setStyleSheet('background: transparent; padding-left: 8px; font-family: "Inter";')
        label.setAttribute(Qt.WA_TransparentForMouseEvents)
        return label

    def _face_cell(self, guests, finished):
        """All enrolled = a quiet green tick. Otherwise a badge."""
        status, count = face_summary(guests)
        if finished or not guests:
            text, color = "—", "#6d69a3"
        elif status == "enrolled":
            text, color = "✓  Enrolled", "#35d7ad"
        else:
            label_text, rgb = FACE[status]
            if len(guests) > 1:
                label_text += f" {count}/{len(guests)}"
            return self._badge(label_text, rgb)
        label = QLabel(text)
        label.setStyleSheet(f'background: transparent; color: {color}; padding-left: 8px; font: 600 8pt "Inter";')
        label.setAttribute(Qt.WA_TransparentForMouseEvents)
        return label

    @staticmethod
    def _badge(text, rgb):
        label = QLabel("●  " + text)
        label.setStyleSheet(badge_style(rgb))
        label.setFixedHeight(23)
        holder = QWidget()
        holder.setAttribute(Qt.WA_TransparentForMouseEvents)
        layout = QHBoxLayout(holder)
        layout.setContentsMargins(12, 0, 0, 0)
        layout.addWidget(label)
        layout.addStretch()
        return holder


    def _set_filter(self, key):
        self.status_filter = key
        self._reset_page_and_render()

    def _reset_page_and_render(self, *_):
        self.page = 0
        self.render()

    def _change_page(self, step):
        self.page += step
        self.render()

    def _on_date_clicked(self, qdate):
        day = date(qdate.year(), qdate.month(), qdate.day())
        if day == self.selected_date:       # click the same day again = remove the filter
            return self._clear_date()
        self.selected_date = day
        self.ui.calendar.set_filter_date(day)
        self.ui.dateBtn.setText(f"  {day:%a, %d %b %Y}  ✕")
        self._reset_page_and_render()

    def _clear_date(self):
        self.selected_date = None
        self.ui.calendar.set_filter_date(None)
        self.ui.dateBtn.setText("  All dates")
        self._reset_page_and_render()

    def _current(self):
        return next((r for r in self.all_rows if r["id"] == self.selected_id), None)

    def _on_row_selected(self):
        items = self.ui.reservationsTable.selectedItems()
        if not items:
            return
        self.selected_id = self.ui.reservationsTable.item(items[0].row(), 0).data(Qt.UserRole)
        self._show_details()

    def _close_details(self):
        self.selected_id = None
        self.ui.reservationsTable.clearSelection()
        self.ui.detailsCard.hide()
        self.ui.leftColumn.show()


    def _show_details(self):
        r = self._current()
        if not r:
            return self._close_details()
        ui = self.ui
        guests_list = get_guests(r)
        ci, co = to_date(r["check_in"]), to_date(r["check_out"])
        nights = (co - ci).days

        main = guests_list[0] if guests_list else None
        name = main["full_name"] if main else "No guest"
        ui.detailAvatar.setText("".join(w[0] for w in name.split()[:2]).upper())
        ui.detailName.setText(guests_title(guests_list))

        info = ""
        if main:
            stays = sum(1 for x in self.all_rows
                        if x["status"] in ("checked_in", "completed")
                        and any(p["id"] == main["id"] for p in get_guests(x)))
            info = f"{stays} stay{'s' if stays != 1 else ''}" if stays else "First visit"
            if len(guests_list) > 1:
                info += " · with " + ", ".join(p["full_name"] for p in guests_list[1:])
        ui.detailGuestInfo.setWordWrap(True)
        ui.detailGuestInfo.setText(info)

        face, _ = face_summary(guests_list)
        for label, (text, rgb) in ((ui.detailStatus, STATUS[r["status"]]),
                                   (ui.detailFace, FACE[face])):
            label.setText("●  " + text)
            label.setStyleSheet(badge_style(rgb))

        guests = f'{r["adults"]} adult{"s" if r["adults"] > 1 else ""}'
        if r["children"]:
            guests += f', {r["children"]} child{"ren" if r["children"] > 1 else ""}'
        ui.detailId.setText(r["code"])
        phone = next((str(p["phone"]) for p in guests_list if p.get("phone")), "—")
        ui.detailPhone.setText(phone)
        ui.detailSource.setText(SOURCE[r["source"]])
        ui.detailRoom.setText(f'{r["rooms"]["number"]} · {r["rooms"]["type"]}')
        ui.detailStay.setText(f"{ci:%d %b} – {co:%d %b %Y} · {nights} night{'s' if nights > 1 else ''}")
        ui.detailGuests.setText(guests)
        ui.detailTotal.setText(f'{float(r["total"]):g} TND')
        ui.detailPayment.setText("· Paid" if r["paid"] else "· Not paid")

        self._update_buttons(r, ci)
        ui.leftColumn.hide()
        ui.detailsCard.show()

    def _update_buttons(self, r, check_in):

        ui = self.ui
        status = r["status"]
        today = date.today()
        arrives_today = status == "confirmed" and check_in == today

        ui.confirmBtn.setVisible(status == "pending")
        ui.cameraCheckInBtn.setVisible(arrives_today)
        ui.manualCheckInBtn.setVisible(arrives_today)
        ui.noShowBtn.setVisible(status == "confirmed" and check_in < today)
        ui.checkOutBtn.setVisible(status == "checked_in")
        ui.extendStayBtn.setVisible(status == "checked_in")
        ui.editCancelRow.setVisible(status in ("pending", "confirmed"))

        guests = get_guests(r)
        face, _ = face_summary(guests)

        note = ""
        if not guests and status in ("pending", "confirmed"):
            note = "No guest is linked to this reservation."
            ui.cameraCheckInBtn.hide()
            ui.manualCheckInBtn.hide()
        elif arrives_today:
            if face == "enrolled":
                note = "Arrives today. The camera will recognise the guests. If it does not, check their ID and use manual check-in."
            else:
                note = "Arrives today. Some faces are not enrolled: check IDs, then capture faces (with consent) at check-in."
        elif status == "confirmed" and check_in < today:
            note = "The arrival date has passed and the guest never came."
        elif status in ("pending", "confirmed"):
            if face == "photo_sent":
                note = "Photo received. At arrival the camera compares it; the ID is still checked."
            elif face != "enrolled":
                note = "Some photos are missing. Faces will be captured with the camera at check-in."
        ui.detailNote.setText(note)
        ui.detailNote.setVisible(bool(note))


    def _change_status(self, new_status, question):
        r = self._current()
        if not r:
            return
        answer = QMessageBox.question(
            self, "Confirm",
            f'{question}\n\n{guests_title(get_guests(r))} · Room {r["rooms"]["number"]}')
        if answer != QMessageBox.Yes:
            return
        try:
            repo.update_status(r["id"], new_status)
        except Exception as error:
            QMessageBox.warning(self, "Error", f"Could not update the reservation.\n\n{error}")
            return
        self.load()
        self._show_details()

    def _new_reservation(self):
        dialog = NewReservationDialog(self)
        if dialog.exec():
            self.status_filter = "all"
            self.ui.filterAllBtn.setChecked(True)
            self.ui.searchInput.clear()
            self._clear_date()
            self.selected_id = dialog.created_id
            self.load()
            self._show_details()

    def _todo(self, name):
        QMessageBox.information(self, name, f'The "{name}" window is the next one we build.')


    def resizeEvent(self, event):
        super().resizeEvent(event)
        if self.all_rows and not self.load_failed:
            self.render()   # rows per page depends on the window height
