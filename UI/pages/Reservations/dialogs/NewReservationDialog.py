from datetime import date, timedelta

from PySide6.QtCore import Qt, QDate, QLocale
from PySide6.QtWidgets import QComboBox, QDialog, QFileDialog, QMessageBox

from UI.pages.Reservations.dialogs.NewReservationDialog_UI import Ui_NewReservationDialog
from database.storage import upload_person_photo
from database.tables import Reservations as repo

FACE = {
    "missing":    ("Missing",    "254,193,58"),
    "photo_sent": ("Photo sent", "107,180,254"),
    "enrolled":   ("Enrolled",   "53,215,173"),
    "declined":   ("Declined",   "156,152,213"),
}


def badge_style(rgb):
    return (f'font: 600 8pt "Inter"; color: rgb({rgb}); '
            f'background-color: rgba({rgb},25); border: 1px solid rgba({rgb},90); '
            f'border-radius: 11px; padding: 0 8px;')


def to_qdate(d):
    return QDate(d.year, d.month, d.day)


def to_date(qd):
    return date(qd.year(), qd.month(), qd.day())


class NewReservationDialog(QDialog):
    def __init__(self, parent=None, guests=None):
        super().__init__(parent)
        self.locked_guests = guests or []   # guests recognized by the camera
        self.guests = []                    # all guests from the database
        self.ui = Ui_NewReservationDialog()
        self.ui.setupUi(self)

        self.created_id = None
        self.source = "phone"        # "phone" or "walk_in"
        self.photo_path = None       # path of the photo chosen with "Import", or None
        self.rooms = []
        self.free_rooms = []         # rooms of the chosen type that are free
        self.new_guest_mode = False  # True when the receptionist is typing a NEW guest
        self._new_guest_id = None    # guest already created if the reservation failed

        today = date.today()
        ui = self.ui
        ui.checkInDate.setMinimumDate(to_qdate(today))
        ui.checkInDate.setDate(to_qdate(today))
        ui.checkOutDate.setMinimumDate(to_qdate(today + timedelta(days=1)))
        ui.checkOutDate.setDate(to_qdate(today + timedelta(days=1)))

        # Dates
        english = QLocale(QLocale.English)
        for date_edit in (ui.checkInDate, ui.checkOutDate):
            date_edit.setLocale(english)
            date_edit.calendarWidget().setLocale(english)
            date_edit.calendarWidget().setFirstDayOfWeek(Qt.Monday)
        ui.photoLabel.setVisible(False)

        ui.guestCombo.setEditable(True)
        ui.guestCombo.setInsertPolicy(QComboBox.NoInsert)
        ui.guestCombo.lineEdit().setPlaceholderText("Search a guest by name or phone...")
        ui.guestCombo.completer().setFilterMode(Qt.MatchContains)
        ui.guestCombo.completer().setCaseSensitivity(Qt.CaseInsensitive)

        ui.phoneBtn.clicked.connect(lambda: self._set_source("phone"))
        ui.walkInBtn.clicked.connect(lambda: self._set_source("walk_in"))
        ui.newGuestBtn.clicked.connect(self._toggle_new_guest)
        ui.guestCombo.currentIndexChanged.connect(self._update_face)
        ui.checkInDate.dateChanged.connect(self._on_check_in_changed)
        ui.checkOutDate.dateChanged.connect(self._refresh_rooms)
        ui.roomTypeCombo.currentIndexChanged.connect(self._refresh_rooms)
        ui.roomCombo.currentIndexChanged.connect(self._update_summary)
        ui.captureBtn.clicked.connect(self._capture_info)
        ui.importBtn.clicked.connect(self._import_photo)
        ui.cancelBtn.clicked.connect(self.reject)  # reject() closes the window
        ui.closeBtn.clicked.connect(self.reject)
        ui.createBtn.clicked.connect(self._create)

        self._load_data()

        if self.locked_guests:
            ui.adultsSpin.setValue(len(self.locked_guests))
            self._set_source("walk_in")     # they are standing at the desk
        else:
            self._set_source("phone")

    def _load_data(self):
        ui = self.ui
        try:
            self.guests = repo.list_guests()
            self.rooms = repo.list_rooms()
        except Exception as error:
            print("New reservation load error:", error)
            self._error("Could not load guests and rooms. Check the connection and try again.")
            ui.createBtn.setEnabled(False)
            return

        ui.guestCombo.clear()
        if self.locked_guests:
            names = ", ".join(g["full_name"] for g in self.locked_guests)
            ui.guestCombo.addItem(names)
            ui.guestCombo.setCurrentIndex(0)
            ui.guestCombo.setToolTip(names)
            ui.guestCombo.setEnabled(False)
            ui.newGuestBtn.setEnabled(False)
            ui.newGuestFrame.setVisible(False)
        else:
            for guest in self.guests:
                text = guest["full_name"] + (f' · {guest["phone"]}' if guest.get("phone") else "")
                ui.guestCombo.addItem(text, guest["id"])
            ui.guestCombo.setCurrentIndex(-1)

        ui.roomTypeCombo.blockSignals(True)
        for room_type in sorted({r["type"] for r in self.rooms}):
            ui.roomTypeCombo.addItem(room_type)
        ui.roomTypeCombo.blockSignals(False)

        if not self.rooms:
            self._error("No room found. Add rooms in the Supabase table `rooms` first.")
            ui.createBtn.setEnabled(False)
        self._refresh_rooms()

    def _set_source(self, source):
        self.source = source
        ui = self.ui
        walk_in = source == "walk_in"
        ui.phoneBtn.setChecked(not walk_in)
        ui.walkInBtn.setChecked(walk_in)
        if walk_in:
            ui.checkInDate.setDate(to_qdate(date.today()))
        ui.checkInDate.setEnabled(not walk_in)
        ui.idCheck.setVisible(walk_in and not self.locked_guests)
        check_in_now = walk_in and not self.locked_guests
        ui.createBtn.setText("Create and check in" if check_in_now else "Create reservation")
        ui.importBtn.setText("Import a photo" if walk_in else "Import the photo he sent")
        self._update_face()
        self._refresh_rooms()

    def _toggle_new_guest(self):
        self.new_guest_mode = not self.new_guest_mode
        ui = self.ui
        ui.newGuestFrame.setVisible(self.new_guest_mode)
        ui.guestCombo.setEnabled(not self.new_guest_mode)
        ui.newGuestBtn.setText("✕  Existing guest" if self.new_guest_mode else "+  New guest")
        if self.new_guest_mode:
            ui.newGuestName.setFocus()
        self._update_face()

    def _selected_guest(self):
        guest_id = self.ui.guestCombo.currentData()
        return next((g for g in self.guests if g["id"] == guest_id), None)

    def _face_status(self):
        if self.photo_path:
            return "photo_sent"
        guest = None if self.new_guest_mode else self._selected_guest()
        return guest["face_status"] if guest else "missing"

    def _update_face(self, *_):
        ui = self.ui
        muted = 'font: 400 8pt "Inter"; color: #9c98d5; background: transparent; border: none;'
        warn = 'font: 500 8pt "Inter"; color: #fec13a; background: transparent; border: none;'

        if self.locked_guests:
            text, rgb = FACE["enrolled"]
            ui.faceBadge.setText("●  " + text)
            ui.faceBadge.setStyleSheet(badge_style(rgb))
            ui.captureBtn.setVisible(False)
            ui.importBtn.setVisible(False)
            ui.consentCheck.setVisible(False)
            ui.faceHint.setText("All guests were recognized by the camera.")
            ui.faceHint.setStyleSheet(muted)
            return

        walk_in = self.source == "walk_in"
        text, rgb = FACE[self._face_status()]
        ui.faceBadge.setText("●  " + text)
        ui.faceBadge.setStyleSheet(badge_style(rgb))

        guest = None if self.new_guest_mode else self._selected_guest()
        already = bool(guest) and guest["face_status"] == "enrolled"

        # The camera only makes sense when the guest is standing at the desk.
        ui.captureBtn.setVisible(walk_in and not already)
        ui.importBtn.setEnabled(not already)
        # Consent is asked only when we are going to keep a face.
        ui.consentCheck.setVisible(not already and (walk_in or bool(self.photo_path)))

        if already:
            hint, style = "Face already saved: nothing to do. The camera will recognise this guest.", muted
        elif self.photo_path:
            hint, style = ("Photo kept as 'Photo sent'. At arrival the camera compares it, "
                           "and the ID card is still checked."), muted
        elif walk_in:
            hint, style = ("Capture the face now with the guest's consent, "
                           "or leave it: it can be done at check-in."), muted
        else:
            hint, style = ("No photo sent? That's fine. The face will be captured with the camera "
                           "at check-in."), warn
        ui.faceHint.setText(hint)
        ui.faceHint.setStyleSheet(style)

    def _capture_info(self):
        # TODO
        QMessageBox.information(
            self, "Capture with camera",
            "Live face capture is done in the check-in window (next one we build).\n"
            "For now you can import a photo.")

    def _import_photo(self):
        path, _ = QFileDialog.getOpenFileName(
            self, "Select a photo", "", "Images (*.png *.jpg *.jpeg *.bmp *.webp)")
        if not path:
            return
        self.photo_path = path
        self.ui.photoLabel.setText("Photo: " + path.replace("\\", "/").split("/")[-1])
        self.ui.photoLabel.setVisible(True)
        self._update_face()

    def _on_check_in_changed(self, qdate):
        minimum = qdate.addDays(1)
        self.ui.checkOutDate.setMinimumDate(minimum)
        if self.ui.checkOutDate.date() < minimum:
            self.ui.checkOutDate.setDate(minimum)
        self._refresh_rooms()

    def _nights(self):
        return (to_date(self.ui.checkOutDate.date()) - to_date(self.ui.checkInDate.date())).days

    def _refresh_rooms(self, *_):
        ui = self.ui
        ui.roomCombo.blockSignals(True)
        ui.roomCombo.clear()
        self.free_rooms = []
        ui.availabilityLabel.setStyleSheet('font: 9pt "Inter"; color: #9c98d5; background: transparent;')

        if not self.rooms:
            ui.roomCombo.blockSignals(False)
            return
        if self._nights() < 1:
            ui.roomCombo.blockSignals(False)
            self._update_summary()
            return
        try:
            busy = repo.busy_room_ids(to_date(ui.checkInDate.date()).isoformat(),
                                      to_date(ui.checkOutDate.date()).isoformat())
        except Exception as error:
            print("Availability error:", error)
            ui.roomCombo.blockSignals(False)
            self._update_summary()
            # set after the summary, so that it is not overwritten
            ui.availabilityLabel.setText("Could not check availability.")
            ui.availabilityLabel.setStyleSheet('font: 9pt "Inter"; color: #f7565e; background: transparent;')
            return

        wanted = ui.roomTypeCombo.currentText()
        self.free_rooms = [r for r in self.rooms if r["type"] == wanted and r["id"] not in busy]
        for room in self.free_rooms:
            ui.roomCombo.addItem(room["number"])
        ui.roomCombo.blockSignals(False)
        self._update_summary()

    def _update_summary(self, *_):
        ui = self.ui
        nights = self._nights()
        index = ui.roomCombo.currentIndex()
        room = self.free_rooms[index] if 0 <= index < len(self.free_rooms) else None
        ok = 'font: 9pt "Inter"; color: #35d7ad; background: transparent;'
        bad = 'font: 9pt "Inter"; color: #fec13a; background: transparent;'

        if nights < 1:
            ui.summaryLabel.setText("Check-out must be after check-in")
            ui.availabilityLabel.setText("")
            ui.totalLabel.setText("0 TND")
        elif room is None:
            ui.summaryLabel.setText(f"{nights} night{'s' if nights > 1 else ''}")
            ui.availabilityLabel.setText(
                "No free room of this type for these dates. Try other dates or another room type.")
            ui.availabilityLabel.setStyleSheet(bad)
            ui.totalLabel.setText("0 TND")
        else:
            price = float(room["price_per_night"])
            ui.summaryLabel.setText(f"{nights} night{'s' if nights > 1 else ''} × {price:g} TND")
            ui.availabilityLabel.setText(f'Room {room["number"]} is available for these dates')
            ui.availabilityLabel.setStyleSheet(ok)
            ui.totalLabel.setText(f"{nights * price:g} TND")
        ui.createBtn.setEnabled(room is not None and nights >= 1)

    def _error(self, message):
        self.ui.errorLabel.setText(message)
        self.ui.errorLabel.show()

    def _validate(self):
        ui = self.ui
        if self.new_guest_mode:
            if not ui.newGuestName.text().strip():
                return "Enter the guest's full name."
            if self.source == "phone" and not ui.newGuestPhone.text().strip():
                return "Enter the guest's phone number (we need to reach him)."
        elif not self.locked_guests and self._selected_guest() is None:
            return "Select a guest, or create a new one."
        index = ui.roomCombo.currentIndex()
        if self._nights() < 1 or not (0 <= index < len(self.free_rooms)):
            return "Choose valid dates and an available room."
        if self.photo_path and not ui.consentCheck.isChecked():
            return "The guest must agree to the storage of their face before you add a photo."
        if self.source == "walk_in" and not self.locked_guests and not ui.idCheck.isChecked():
            return "Check the guest's ID card, then tick the box."
        return None

    def _create(self):
        ui = self.ui
        ui.errorLabel.hide()
        problem = self._validate()
        if problem:
            return self._error(problem)

        room = self.free_rooms[ui.roomCombo.currentIndex()]
        nights = self._nights()
        try:
            if self.locked_guests:
                person_ids = [g["id"] for g in self.locked_guests]
            elif self.new_guest_mode:
                if self._new_guest_id is None:
                    guest = repo.create_guest(ui.newGuestName.text().strip(),
                                              ui.newGuestPhone.text().strip(),
                                              ui.newGuestPassport.text().strip())
                    self._new_guest_id = guest["id"]
                person_ids = [self._new_guest_id]
            else:
                person_ids = [self._selected_guest()["id"]]

            reservation = repo.create_reservation(
                persons_id=[] if self.locked_guests else person_ids,
                room_id=room["id"],
                check_in=to_date(ui.checkInDate.date()).isoformat(),
                check_out=to_date(ui.checkOutDate.date()).isoformat(),
                adults=ui.adultsSpin.value(),
                children=ui.childrenSpin.value(),
                source=self.source,
                status="pending" if self.locked_guests else "checked_in" if self.source == "walk_in" else "confirmed",
                total=nights * float(room["price_per_night"]),
                notes=ui.notesInput.toPlainText().strip(),
            )
        except ValueError as error:          # room just taken
            self._error(str(error))
            self._refresh_rooms()
            return
        except Exception as error:
            print("Create reservation error:", error)
            return self._error(f"Could not create the reservation.\n{error}")

        self.created_id = reservation["id"]

        if self.photo_path:
            try:
                upload_person_photo(person_ids[0], self.photo_path)
                repo.set_face_status(person_ids[0], "photo_sent")
            except Exception as error:
                QMessageBox.warning(
                    self, "Photo not saved",
                    f"The reservation was created, but the photo could not be uploaded.\n\n{error}")
        self.accept()