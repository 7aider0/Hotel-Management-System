
import cv2
import face_recognition

#from Recognition.Face_Camera import face_index
from Recognition.face_index import FaceIndex
from database.tables.Persons import load_persons

import cv2
from Recognition.face_index import FaceIndex
from database.tables.Persons import load_persons


class FaceRecognitionCamera:

    EMPTY = [[], [], []]   # locations, persons, faces

    def __init__(self, camera_index=0):
        self.camera_index = camera_index
        self.face_index = FaceIndex()
        self.face_index.load(load_persons())
        self.frame_count = 0
        self.results = []          # list of (location, person, face)
        self.last_frame = None     # last annotated frame
        self.capture = None

    def start(self):
        if self.capture is None or not self.capture.isOpened():
            self.capture = cv2.VideoCapture(self.camera_index, cv2.CAP_DSHOW)

    def _pack(self, frame):
        """Always returns (frame, [locations, persons, faces])."""
        locations = [r[0] for r in self.results]
        persons   = [r[1] for r in self.results]
        faces     = [r[2] for r in self.results]
        return frame, [locations, persons, faces]

    def get_frame(self):
        # Camera not open -> consistent empty shape
        if self.capture is None or not self.capture.isOpened():
            return None, [[], [], []]

        ret, frame = self.capture.read()
        if not ret:
            return None, [[], [], []]

        self.frame_count += 1

        # Run detection only every 6th frame
        if self.frame_count % 6 == 0:
            encodings, locations, annotated, faces = \
                self.face_index.EncodingImage(frame, True)

            self.results = []
            for loc, enc, face in zip(locations, encodings, faces):
                person = self.face_index.recognize(enc)
                self.results.append((loc, person, face))

            self.last_frame = annotated

        # Frames without detection reuse the last annotated frame
        display = self.last_frame if self.last_frame is not None else frame

        # Draw names (locations are in the 0.25-scale image, so *4)
        for loc, person, _face in self.results:
            top, right, bottom, left = [v * 4 for v in loc]
            label = person["full_name"] if person else "Unknown"
            color = (0, 255, 0) if person else (0, 0, 255)
            cv2.putText(display, label, (left, max(top - 10, 15)),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)

        return self._pack(display)

    def release(self):
        if self.capture is not None and self.capture.isOpened():
            self.capture.release()
        self.capture = None