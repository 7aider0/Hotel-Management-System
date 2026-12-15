
import cv2
import face_recognition

from Recognition.face_index import FaceIndex
from database.tables.Persons import load_persons
from database.auth import login_employee

user = login_employee(
    "hayderhajali53@gmail.com",
    "Admin Admin"
)

# Load registered people once
face_index = FaceIndex()
face_index.load(load_persons())

capture = cv2.VideoCapture(0)

frame_count = 0
results = []

while True:

    ret, frame = capture.read()

    if not ret:
        break

    frame_count += 1

    # Process only every 3 frames
    if frame_count % 6 == 0:

        # Resize for faster detection
        small_frame = cv2.resize(
            frame, (0, 0), fx=0.25, fy=0.25
        )

        rgb_frame = cv2.cvtColor(
            small_frame, cv2.COLOR_BGR2RGB
        )

        locations = face_recognition.face_locations(
            rgb_frame, model="hog"
        )

        encodings = face_recognition.face_encodings(
            rgb_frame, locations
        )
        results = []

        # Recognize every detected face
        for location, encoding in zip(locations, encodings):

            person = face_index.recognize(encoding)

            results.append((location, person))

    # Display results
    for location, person in results:

        top, right, bottom, left = [
            value * 4 for value in location
        ]

        if person:
            label = person["full_name"]
            color = (0, 255, 0)
        else:
            label = "Unknown"
            color = (0, 0, 255)

        cv2.rectangle(frame,(left, top),(right, bottom),color,2)

        cv2.putText(frame,label,(left, top - 10),cv2.FONT_HERSHEY_SIMPLEX,0.7,color,2)

    cv2.imshow("Hotel Face Recognition", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

capture.release()
cv2.destroyAllWindows()
