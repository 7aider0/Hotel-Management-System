import cv2
import face_recognition
import numpy as np
import json

class FaceIndex:

    def __init__(self):
        self.encodings = np.empty((0, 128), dtype=np.float32)
        self.people = []


    def load(self, persons):
        self.people = []

        encodings = []

        for person in persons:
            embedding_data = person["embedding"]

            if isinstance(embedding_data, str):
                embedding_data = json.loads(embedding_data)

            embedding = np.asarray(embedding_data,dtype=np.float32)

            if embedding.shape != (128,):
                print("Invalid embedding:", person["id"])
                continue

            encodings.append(embedding)

            self.people.append({
                "id": person["id"],
                "full_name": person["full_name"],
                "email": person["email"],
                "phone": person["phone"],
                "passport": person["passport"],
                "category": person["category"],
                "status": person["status"],
                "notes": person["notes"],
                "created_at": person["created_at"],
            })
        if encodings:
            self.encodings = np.stack(encodings)
        else:
            self.encodings = np.empty((0, 128), dtype=np.float32)


    def recognize(self, encoding, tolerance=0.60):

        if len(self.encodings) == 0:
            return None

        encoding = np.asarray(encoding, dtype=np.float32)
        # Compare with all cached embeddings locally
        distances = face_recognition.face_distance(self.encodings,encoding)
        best_index = np.argmin(distances)
        best_distance = float(distances[best_index])

        if best_distance < tolerance:
            return {**self.people[best_index],"distance": best_distance}

        return None

    def EncodingImage(self, image,isImageCv2=False):
        frame = cv2.imread(image) if not isImageCv2 else image
        small_image = cv2.resize(frame, (0, 0), fx=0.25, fy=0.25)
        rgb_image = cv2.cvtColor(small_image, cv2.COLOR_BGR2RGB)
        face_locations = face_recognition.face_locations(rgb_image, model="hog")
        face_encodings = face_recognition.face_encodings(rgb_image, face_locations)

        annotated = frame.copy()  # rectangles go here, crops stay clean
        faces = []

        for top, right, bottom, left in face_locations:
            top, right, bottom, left = top * 4, right * 4, bottom * 4, left * 4

            padding_x = int((right - left) * 0.15)
            padding_y = int((bottom - top) * 0.20)

            left = max(0, left - padding_x)
            right = min(frame.shape[1], right + padding_x)
            top = max(0, top - padding_y)
            bottom = min(frame.shape[0], bottom + padding_y)

            crop = frame[top:bottom, left:right]
            faces.append(cv2.cvtColor(crop, cv2.COLOR_BGR2RGB))

            cv2.rectangle(annotated, (left, top), (right, bottom), (0, 255, 0), 2)

        return [face_encodings, face_locations, annotated, faces]

    def add_person(self, person, encoding):

        self.encodings = np.vstack([
            self.encodings,
            np.asarray(encoding, dtype=np.float32)
        ])

        self.people.append({
            "id": person["id"],
            "full_name": person["full_name"],
            "category": person["category"],
            "status": person["status"]
        })

    def detect(self, frame, scale=0.5):
        small = cv2.resize(frame, (0, 0), fx=scale, fy=scale)
        rgb = cv2.cvtColor(small, cv2.COLOR_BGR2RGB)

        small_locations = face_recognition.face_locations(rgb, model="hog")
        encodings = face_recognition.face_encodings(rgb, small_locations)

        inv = 1.0 / scale
        h, w = frame.shape[:2]
        locations, faces = [], []

        for top, right, bottom, left in small_locations:
            top, right, bottom, left = [int(v * inv) for v in (top, right, bottom, left)]
            locations.append((top, right, bottom, left))

            px = int((right - left) * 0.15)
            py = int((bottom - top) * 0.20)
            crop = frame[max(0, top - py):min(h, bottom + py),
            max(0, left - px):min(w, right + px)]
            faces.append(cv2.cvtColor(crop, cv2.COLOR_BGR2RGB))

        return encodings, locations, faces