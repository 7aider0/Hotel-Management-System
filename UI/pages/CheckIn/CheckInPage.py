import numpy as np
import face_recognition
from PySide6.QtWidgets import QWidget

from UI.components.Custom_Widget_Background import set_avatar, Selector
from UI.components.Ui_Components.FaceCard import FaceCard
from UI.pages.CheckIn.CheckInPage_UI import Ui_Form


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

        self.ui.closeCamBtn.set_label("Close Camera")
        self.ui.closeCamBtn.EXPANDED = 150

        set_avatar(self.ui.avatarSelectedGuest, "guest_photo.png", isGlowing=False)
        set_avatar(self.ui.roomImage, "room123_image.png", isRadius=True, radius=15, isGlowing=False)

        self.ui.camera_frame.detectedPersonesSignal.connect(self.detectedPersonsRefresh)
        self.ui.turnOnCameraBtn.clicked.connect(self.open_camera)
        self.ui.closeCamBtn.clicked.connect(self.close_camera)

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

            data = {
                "id": guest["id"] if guest else "#000000",
                "full_name": guest["full_name"] if guest else "Unknown",
                "email": guest["email"] if guest else "Unknown@gmail.com",
                "phone": guest["phone"] if guest else "+216 00 000 000",
                "passport": guest["passport"] if guest else "A00000000",
                "created_at": guest["created_at"] if guest else "00/00/0000",
                "notes": guest["notes"] if guest else "Empty ...",
                "statusRecognition": "Recognized" if guest else "Unrecognized",
                "accuracy": f"{guest['distance']:.2f}" if guest else "-",
                "image": face,
            }
            self.detectedPersonsList.append(data)
            self.add_card(data)

        # Show the list as long as it has items, even after the face leaves the camera
        if self.detectedPersonsList:
            self.ui.stackedDetectedFacesList_2.setCurrentWidget(self.ui.detectedListPage_2)
        else:
            self.ui.stackedDetectedFacesList_2.setCurrentWidget(self.ui.detectedEmptyListPage_2)
            self.ui.stackedGuestInfo_2.setCurrentWidget(self.ui.guestInfoDefaultPage_2)

        self.selector.selection_changed.connect(self.update_selected_card)

    def update_selected_card(self, selected_card):

        if selected_card is None:
            print("No card selected")
            return

        self.ui.stackedGuestInfo_2.setCurrentWidget(self.ui.guestInfoShowPage_2)
        self.ui.guestInfo_fullName.setText(selected_card.faceData["full_name"])
        self.ui.guestInfo_email.setText(selected_card.faceData["email"])
        self.ui.guestInfo_phone.setText(selected_card.faceData["phone"])
        self.ui.guestInfo_passport.setText(selected_card.faceData["passport"])
        #print(selected_card.faceData)
        self.ui.guestInfo_notes.setText(selected_card.faceData["notes"])
        set_avatar(self.ui.avatarSelectedGuest, selected_card.faceData["image"], radius=50,size=86)

        #if selected_card.faceData["statusRecognition"]== "Recognized" :
        #    self.ui.stackedRecognitionResult.setCurrentWidget(self.ui.recognizedResultPage)
        #else :
        #    self.ui.stackedRecognitionResult.setCurrentWidget(self.ui.unRecognizedResultPage)

    def add_card(self, data):
        card = FaceCard(data)
        self.cardWidgets.append(card)
        self.ui.detectedFaces_layout_4.addWidget(card)
        self.selector.add_item(card)
        self.ui.facesNumber_2.setText(f"{len(self.cardWidgets)} Face(s)")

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
        self.ui.facesNumber_2.setText("0 Face(s)")