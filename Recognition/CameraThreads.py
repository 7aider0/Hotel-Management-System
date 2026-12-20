import threading
import cv2
from PySide6.QtCore import QThread, Signal

from Recognition.face_index import FaceIndex
from database.tables.Persons import load_persons


class CaptureThread(QThread):
    frameReady = Signal(object)          # BGR numpy frame

    def __init__(self, camera_index=0, parent=None):
        super().__init__(parent)
        self.camera_index = camera_index
        self._running = True
        self._lock = threading.Lock()
        self._latest = None
        self._frame_id = 0

    def run(self):
        cap = cv2.VideoCapture(self.camera_index, cv2.CAP_DSHOW)
        cap.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*"MJPG"))  # much higher FPS on DSHOW
        cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
        cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)

        while self._running:
            ok, frame = cap.read()
            if not ok:
                self.msleep(10)
                continue
            with self._lock:
                self._latest = frame
                self._frame_id += 1
            self.frameReady.emit(frame)

        cap.release()

    def get_latest(self):
        with self._lock:
            if self._latest is None:
                return None, -1
            return self._latest.copy(), self._frame_id

    def stop(self):
        self._running = False
        self.wait()


class DetectionThread(QThread):
    detectionReady = Signal(object, object, object, object)  # locations, persons, faces, encodings

    def __init__(self, capture_thread, parent=None):
        super().__init__(parent)
        self.capture_thread = capture_thread
        self.face_index = FaceIndex()
        self.face_index.load(load_persons())
        self._running = True

    def run(self):
        last_id = -1
        while self._running:
            frame, frame_id = self.capture_thread.get_latest()
            if frame is None or frame_id == last_id:
                self.msleep(10)
                continue
            last_id = frame_id

            encodings, locations, faces = self.face_index.detect(frame, scale=0.5)
            persons = [self.face_index.recognize(e) for e in encodings]
            self.detectionReady.emit(locations, persons, faces, encodings)

    def stop(self):
        self._running = False
        self.wait()