from fastapi import HTTPException
from typing import List
import cv2
import numpy as np

class FacialRecognitionService:
    def __init__(self, model_path: str):
        self.face_cascade = cv2.CascadeClassifier(model_path)

    def detect_faces(self, image: np.ndarray) -> List[np.ndarray]:
        gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        faces = self.face_cascade.detectMultiScale(gray_image, scaleFactor=1.1, minNeighbors=5)
        return [image[y:y+h, x:x+w] for (x, y, w, h) in faces]

    def recognize_face(self, face_image: np.ndarray) -> str:
        # Placeholder for face recognition logic
        # This should return the recognized user's ID or name
        return "recognized_user_id"

    def process_image(self, image_path: str) -> str:
        image = cv2.imread(image_path)
        faces = self.detect_faces(image)

        if not faces:
            raise HTTPException(status_code=404, detail="No faces detected")

        recognized_users = []
        for face in faces:
            user_id = self.recognize_face(face)
            recognized_users.append(user_id)

        return recognized_users