import numpy as np
import face_recognition
from PySide6.QtWidgets import QWidget, QMessageBox

from UI.components.Custom_Widget_Background import set_avatar, Selector
from UI.components.Ui_Components.FaceCard import FaceCard
from UI.pages.CheckIn.CheckInPage_UI import Ui_Form
from UI.pages.Reservations.dialogs.NewReservationDialog import NewReservationDialog
from database.tables.Reservations import get_reservation, delete_reservation, confirm_reservation


class CheckInPage(QWidget):
    UNKNOWN_TOLERANCE = 0.5   # lower = stricter (treats more faces as different people)

    def __init__(self):
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)

        self.detectedPersonsList = []
        self.cardWidgets = []
        self.seen_ids = set()            # recognized people already in the list
        self.unknown_encodings = []      # encodings of unknown faces already in the list
        self.selector = Selector([], self)
        self.reservationData = None

        self.ui.closeCamBtn.set_label("Close Camera")
        self.ui.closeCamBtn.EXPANDED = 150

        set_avatar(self.ui.avatarSelectedGuest, "guest_photo.png", isGlowing=False)
        set_avatar(self.ui.roomImage, "room123_image.png", isRadius=True, radius=15, isGlowing=False)

        self.ui.camera_frame.detectedPersonesSignal.connect(self.detectedPersonsRefresh)
        self.ui.turnOnCameraBtn.clicked.connect(self.open_camera)
        self.ui.closeCamBtn.clicked.connect(self.close_camera)
        self.ui.createReservationBtn.clicked.connect(self.new_reservation)
        self.ui.cancelReservationBtn.clicked.connect(self.cancelReservation)
        self.selector.selection_changed.connect(self.update_selected_card)
        self.ui.pushButton_10.clicked.connect(self.confirm_current_reservation)
        self._update_create_button()

    # ---------- camera ----------
    def open_camera(self):
        self.ui.stackedImageDetection.setCurrentWidget(self.ui.ImageInsertedPage)
        self.ui.camera_frame.start_camera()
        self.ui.stackedCameraStatus.setCurrentWidget(self.ui.cameraOnPage)

    def close_camera(self):
        self.ui.stackedImageDetection.setCurrentWidget(self.ui.NoImageInsertedPage)
        self.ui.camera_frame.stop_camera()
        self.ui.stackedCameraStatus.setCurrentWidget(self.ui.cameraOffPage)

    # ---------- new-face logic ----------
    def _is_new(self, guest, encoding):
        if guest:
            return guest["id"] not in self.seen_ids
        if not self.unknown_encodings:
            return True
        distances = face_recognition.face_distance(self.unknown_encodings, encoding)
        return float(np.min(distances)) > self.UNKNOWN_TOLERANCE

    def _remember(self, guest, encoding):
        if guest:
            self.seen_ids.add(guest["id"])
        else:
            self.unknown_encodings.append(encoding)

    def detectedPersonsRefresh(self, detectedPersons, faces, encodings):
        for guest, face, encoding in zip(detectedPersons, faces, encodings):
            if not self._is_new(guest, encoding):
                continue
            self._remember(guest, encoding)

            info = guest or {}
            data = {
                "id": info.get("id", "#000000"),
                "full_name": info.get("full_name", "Unknown"),
                "email": info.get("email") or "—",
                "phone": str(info.get("phone") or "—"),
                "passport": info.get("passport") or "—",
                "created_at": info.get("created_at") or "—",
                "notes": info.get("notes") or "",
                "statusRecognition": "Recognized" if guest else "Unrecognized",
                "accuracy": f"{guest['distance']:.2f}" if guest else "-",
                "image": face,
                "encoding": encoding,
            }
            self.detectedPersonsList.append(data)
            self.add_card(data)

        self._update_list_page()

    # ---------- cards ----------
    def add_card(self, data):
        card = FaceCard(data)
        card.add_requested.connect(self.register_face)
        card.delete_requested.connect(self.delete_face)
        self.cardWidgets.append(card)
        self.ui.detectedFaces_layout_4.addWidget(card)
        self.selector.add_item(card)
        self._update_create_button()

    def delete_face(self, card):
        # the face stays "remembered", so the camera does not add it again
        self.detectedPersonsList = [
            d for d in self.detectedPersonsList if d["image"] is not card.faceData["image"]]
        self.cardWidgets.remove(card)
        self.selector.items.remove(card)
        if self.selector.selected_item is card:
            self.selector.selected_item = None
            self.ui.stackedGuestInfo_2.setCurrentWidget(self.ui.guestInfoDefaultPage_2)
        self.ui.detectedFaces_layout_4.removeWidget(card)
        card.deleteLater()
        self._update_list_page()
        self._update_create_button()

    def register_face(self, card):
        # Not connected yet: needs your Persons table code
        QMessageBox.information(self, "Add person", "Saving a new person is not connected yet.")

    def clear_detected(self):
        """Call this for a 'Clear list' button or when a new check-in starts."""
        for card in self.cardWidgets:
            self.ui.detectedFaces_layout_4.removeWidget(card)
            card.deleteLater()
        self.cardWidgets.clear()
        self.detectedPersonsList.clear()
        self.seen_ids.clear()
        self.unknown_encodings.clear()
        self.selector.items.clear()
        self.selector.selected_item = None
        self._update_list_page()
        self._update_create_button()

    def _update_list_page(self):
        if self.detectedPersonsList:
            self.ui.stackedDetectedFacesList_2.setCurrentWidget(self.ui.detectedListPage_2)
        else:
            self.ui.stackedDetectedFacesList_2.setCurrentWidget(self.ui.detectedEmptyListPage_2)
            self.ui.stackedGuestInfo_2.setCurrentWidget(self.ui.guestInfoDefaultPage_2)

    def update_selected_card(self, selected_card):
        if selected_card is None:
            return
        data = selected_card.faceData
        self.ui.stackedGuestInfo_2.setCurrentWidget(self.ui.guestInfoShowPage_2)
        self.ui.guestInfo_fullName.setText(data["full_name"])
        self.ui.guestInfo_email.setText(data["email"])
        self.ui.guestInfo_phone.setText(data["phone"])
        self.ui.guestInfo_passport.setText(data["passport"])
        self.ui.guestInfo_notes.setText(data["notes"])
        set_avatar(self.ui.avatarSelectedGuest, data["image"], radius=50, size=86)

    # ---------- reservation ----------
    def _all_recognized(self):
        return bool(self.detectedPersonsList) and all(
            d["statusRecognition"] == "Recognized" for d in self.detectedPersonsList)

    def _update_create_button(self):
        self.ui.facesNumber_2.setText(f"{len(self.cardWidgets)} Face(s)")
        self.ui.createReservationBtn.setEnabled(self._all_recognized())

    def new_reservation(self):
        if self.reservationData:
            QMessageBox.information(self, "Reservation", "Confirm or cancel the current reservation first.")
            return

        if not self._all_recognized():
            return
        dialog = NewReservationDialog(self, guests=list(self.detectedPersonsList))
        if not dialog.exec():
            return
        self.reservationData = get_reservation(dialog.created_id)
        r = self.reservationData
        self.ui.stackedReservationInfo.setCurrentWidget(self.ui.ReservationInfoShowPage)
        self.ui.reservationInfo_ID.setText(f"Reservation {r.get('code') or r['id']}")
        self.ui.reservationInfo_CheckIn.setText(r["check_in"])
        self.ui.reservationInfo_CheckOut.setText(r["check_out"])
        self.ui.reservationInfo_Notes.setText(r["notes"] or "")
        self.ui.reservationInfo_adults.setText(str(r["adults"]))
        self.ui.reservationInfo_children.setText(str(r["children"]))

    def cancelReservation(self):
        if not self.reservationData:
            return
        delete_reservation(self.reservationData["id"])
        self.reservationData = None
        self.ui.stackedReservationInfo.setCurrentWidget(self.ui.ReservationInfoDefaultPage)

    def confirm_current_reservation(self):
        if not self.reservationData:
            QMessageBox.warning(self, "Confirm", "Create a reservation first.")
            return
        if not self._all_recognized():
            QMessageBox.warning(self, "Confirm", "All detected faces must be recognized.")
            return
        names = ", ".join(d["full_name"] for d in self.detectedPersonsList)
        answer = QMessageBox.question(
            self, "Check ID",
            f"Did you check the ID card of each guest?\n\n{names}")
        if answer != QMessageBox.Yes:
            return

        try:
            confirm_reservation(self.reservationData["id"],
                                [d["id"] for d in self.detectedPersonsList])
        except Exception as error:
            QMessageBox.warning(self, "Error", f"Could not confirm the reservation.\n\n{error}")
            return

        QMessageBox.information(self, "Confirm", "Reservation confirmed and guests checked in.")
        self.reservationData = None
        self.ui.stackedReservationInfo.setCurrentWidget(self.ui.ReservationInfoDefaultPage)
        self.clear_detected()