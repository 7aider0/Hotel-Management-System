import os
import cv2
import pickle
import face_recognition
import numpy as np

Faces_IDs = []
Faces_Images = []
Faces = []
FacesKnowingEncoding = []

FACES_IMAGES_DIRECTORY = "Faces"


faces_images_list = os.listdir(FACES_IMAGES_DIRECTORY)
for face_image in faces_images_list :
    image = cv2.imread(os.path.join(FACES_IMAGES_DIRECTORY,face_image))
    image = cv2.cvtColor(image,cv2.COLOR_BGR2RGB)
    Faces_Images.append(image)
    Faces_IDs.append(os.path.splitext(face_image)[0])


# List of images
def Encoding_Images_Face(faces_list):
    encoding_list = []
    for face in faces_list:
        face_location = face_recognition.face_locations(face)

        if len(face_location) == 0:
            print("No face detected!")
            encoding_list.append(None)
            continue

        face_encoding = face_recognition.face_encodings(face,face_location)[0]
        encoding_list.append(face_encoding)

    return encoding_list

# One single image may contain many faces
def Encoding_Image_Faces(face_image) :

    face_location = face_recognition.face_locations(face_image)

    if len(face_location) == 0:
        print("No face detected!")

    face_encoding = face_recognition.face_encodings(face_image, face_location)

    return face_encoding

def CheckUnkownFaces(unkown_faces) :
    with open("FacesData.pkl", "rb") as file:
        facesKnowingEncoding = pickle.load(file)
        for unkown_face in unkown_faces:
            face_compare = face_recognition.compare_faces(facesKnowingEncoding[0],unkown_face)
            face_distance = face_recognition.face_distance(facesKnowingEncoding[0],unkown_face)

            matchIndex = np.argmin(face_distance)
            if(face_compare[matchIndex]):
                print(facesKnowingEncoding[1][matchIndex])
            else :
                print("I don't know him !!!")

Faces = [Encoding_Images_Face(Faces_Images),Faces_IDs]

with open("FacesData.pkl","wb") as file :
    pickle.dump(Faces,file)