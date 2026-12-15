import cv2
import cvzone
import face_recognition
import pickle
import os
import numpy as np
from database.auth import login_employee,get_session

capture = cv2.VideoCapture(0)
FacesKnowingEncoding = []
matcheIndex = -1
image = None

with open("../FacesData.pkl", "rb") as file:
    FacesKnowingEncoding = pickle.load(file)

user = login_employee(
    "hayderhajali53@gmail.com",
    "Admin Admin"
)

get_session()
# ------ The user is authenticated -----

#add_person("Zahran Mamdani","client","Faces/123458.png")

while True :
    ret,frame = capture.read()
    frame = cv2.cvtColor(frame,cv2.COLOR_BGR2RGB)
    faces_locations = face_recognition.face_locations(frame)
    facesUnkownEncoding = face_recognition.face_encodings(frame,faces_locations)

    for UnkownFace,location_face in zip(facesUnkownEncoding,faces_locations):
        y1, x2, y2, x1 = location_face
        frame = cvzone.cornerRect(frame, bbox=(x1, y1, x2 - x1, y2 - y1), rt=0)

        face_compare = face_recognition.compare_faces(FacesKnowingEncoding[0],UnkownFace)
        face_distance = face_recognition.face_distance(FacesKnowingEncoding[0],UnkownFace)

        matcheIndex = np.argmin(face_distance)
        if face_compare[matcheIndex]:
            print(matcheIndex)
            print(face_compare)
            print(face_distance)
            image = cv2.imread(os.path.join("../Faces", FacesKnowingEncoding[1][matcheIndex] + ".png"))
        else :
            print("I don't know him ...")
            image = None
        frame = cv2.cvtColor(frame,cv2.COLOR_RGB2BGR)
        if (image is not None):
            frame[0:200, 0:200] = cv2.resize(image, (200, 200))
    cv2.imshow("Camera",frame)

    cv2.waitKey(1)