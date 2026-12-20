from PySide6.QtWidgets import QWidget
from PySide6.QtWidgets import QFileDialog
from PySide6.QtGui import QPixmap
from PySide6.QtCore import Qt

from Recognition.face_index import FaceIndex
from UI.components.Custom_Widget_Background import FlipEffect, set_avatar, Selector
from UI.pages.ClientSearch.ClientSearchPage_UI import Ui_Form
from UI.pages.ClientSearch.ImagePreviewDialog import ImagePreviewDialog
from UI.components.Ui_Components.FaceCard import FaceCard
from database.auth import login_employee
from database.tables.Persons import load_persons

#faces = [
#    {
#        "name": "Haider Haj Ali",
#        "status": "Recognized",
#        "accuracy": "99.2%",
#        "image": "haider.png",
#        "email": "haider@example.com",
#        "phone": "+216  XX XXX XXX",
#        "passport": "A123456"
#    },
#    {
#        "name": "Raed Jlassi",
#        "status": "Recognized",
#        "accuracy": "72%",
#        "image": "haider.png",
#        "email": "raedJlassi@example.com",
#        "phone": "+216  54 897 548",
#        "passport": "A021554"
#    },
#    {
#        "name": "Baha Mannai",
#        "status": "Recognized",
#        "accuracy": "92.2%",
#        "image": "haider.png",
#        "email": "baha@example.com",
#        "phone": "+216  22 548 963",
#        "passport": "A1458963"
#    },
#    {
#        "name": "Khalil chaffar",
#        "status": "Recognized",
#        "accuracy": "89.1%",
#        "image": "haider.png",
#        "email": "khalil@example.com",
#        "phone": "+216 45 589 965",
#        "passport": "A256987"
#    }
#]
class ClientSearchPage(QWidget) :
    def __init__(self):
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)
        self.selectedFace = {}
        self.facesDetected = []
        self.cardWidgets = []
        self.selector = None

        user = login_employee(
            "hayderhajali53@gmail.com",
            "Admin Admin"
        )

        # Add animation Flip Card when i hover on it
        FlipEffect(self.ui.result_detection_camera)
        FlipEffect(self.ui.WaitingInputCard)

        set_avatar(self.ui.avatrGuest, "guest_photo.png")

        self.ui.uploadFileButton.clicked.connect(self.upload_image)
        self.ui.uploadFileButton_2.clicked.connect(self.upload_image)

        self.face_index = FaceIndex()
        self.face_index.load(load_persons())

        self.ui.registreGuestButton.clicked.connect(lambda:self.ui.stackedGuestInfo.setCurrentWidget(self.ui.guestInfoEditPage))
        self.ui.stackedImageDetection.setCurrentWidget(self.ui.NoImageInsertedPage)

        self.refresh_cards()

    def upload_image(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Select Image",
            "",
            "Images (*.png *.jpg *.jpeg *.bmp *.webp)"
        )

        if not file_path:
            return

        # Open preview dialog
        dialog = ImagePreviewDialog(file_path, self)

        # Wait for confirmation
        if dialog.exec():
            self.ui.stackedImageDetection.setCurrentWidget(self.ui.ImageInsertedPage)

            self.selected_image_path = dialog.cropped_paths

            print("Image confirmed:", self.selected_image_path)
            self.facesDetected = []  # forget the previous results

            for number, path in enumerate(dialog.cropped_paths):
                encodings, locations, annotated, faces = self.face_index.EncodingImage(path)

                for encoding, face_image in zip(encodings, faces):
                    guest = self.face_index.recognize(encoding)

                    self.facesDetected.append({
                        "id":guest["id"] if guest else "#000000",
                        "full_name": guest["full_name"] if guest else "Unknown",
                        "email": guest["email"] if guest else "Unknown@gmail.com",
                        "phone": guest["phone"] if guest else "+216 00 000 000",
                        "passport": guest["passport"] if guest else "A00000000",
                        "created_at": guest["created_at"] if guest else "00/00/0000",
                        "notes": guest["notes"] if guest else "Empty ...",
                        "statusRecognition": "Recognized" if guest else "Unrecognized",
                        "accuracy": f"{guest['distance']:.2f}" if guest else "-",
                        "image": face_image,
                    })

                if number == 0:  # show the first photo
                    self.ui.camera_frame.setup_background(
                        filename=annotated,
                        borderRadius=18,
                        borderWidth=1,
                        isOpenCVImage=True
                    )

            self.refresh_cards()

    def update_selected_card(self, selected_card):

        if selected_card is None:
            print("No card selected")
            return

        self.ui.guestInfoName.setText(selected_card.faceData["full_name"])
        self.ui.guestInfoEmail.setText(selected_card.faceData["email"])
        self.ui.guestInfoPhone.setText(selected_card.faceData["phone"])
        self.ui.guestInfoPassport.setText(selected_card.faceData["passport"])
        set_avatar(self.ui.avatrGuest, selected_card.faceData["image"], radius=50,size=86)
        set_avatar(self.ui.avatrGuest_2, selected_card.faceData["image"], radius=50,size=86)

        if(selected_card.faceData["statusRecognition"]== "Recognized"):
            self.ui.stackedRecognitionResult.setCurrentWidget(self.ui.recognizedResultPage)
        else :
            self.ui.stackedRecognitionResult.setCurrentWidget(self.ui.unRecognizedResultPage)

    def refresh_cards(self):
        # remove the old cards
        for card in self.cardWidgets:
            self.ui.detectedFaces_layout_3.removeWidget(card)
            card.hide()
            card.deleteLater()

        # create the new ones
        self.cardWidgets = []
        for index,face in enumerate(self.facesDetected):
            card = FaceCard(face)
            self.cardWidgets.append(card)
            self.ui.detectedFaces_layout_3.addWidget(card)

            if index == 0 :
                self.update_selected_card(card)


        self.ui.facesNumber.setText(f"{len(self.facesDetected)} Face(s)")

        if len(self.facesDetected) == 0 :
            self.ui.stackedDetectedFacesList.setCurrentWidget(self.ui.detectedEmptyListPage)
            self.ui.stackedStatusBadge.setCurrentWidget(self.ui.detectedPage)
            self.ui.stackedGuestInfo.setCurrentWidget(self.ui.guestInfoDefaultPage)
        else :
            self.ui.stackedDetectedFacesList.setCurrentWidget(self.ui.detectedListPage)
            self.ui.stackedStatusBadge.setCurrentWidget(self.ui.noDetectedPage)
            self.ui.stackedGuestInfo.setCurrentWidget(self.ui.guestInfoShowPage)

        self.selector = Selector(self.cardWidgets)
        self.selector.selection_changed.connect(self.update_selected_card)