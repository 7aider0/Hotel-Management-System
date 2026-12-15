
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

            embedding = np.asarray(
                embedding_data,
                dtype=np.float32
            )

            if embedding.shape != (128,):
                print("Invalid embedding:", person["id"])
                continue

            encodings.append(embedding)

            self.people.append({
                "id": person["id"],
                "full_name": person["full_name"],
                "category": person["category"],
                "status": person["status"]
            })

        if encodings:
            self.encodings = np.stack(encodings)
        else:
            self.encodings = np.empty((0, 128), dtype=np.float32)

    def recognize(self, encoding, tolerance=0.50):

        if len(self.encodings) == 0:
            return None

        encoding = np.asarray(encoding, dtype=np.float32)

        # Compare with all cached embeddings locally
        distances = np.linalg.norm(
            self.encodings - encoding,
            axis=1
        )

        best_index = np.argmin(distances)
        best_distance = float(distances[best_index])

        if best_distance < tolerance:
            return {
                **self.people[best_index],
                "distance": best_distance
            }

        return None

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
