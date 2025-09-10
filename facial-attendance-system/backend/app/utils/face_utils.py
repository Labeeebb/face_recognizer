from typing import List, Tuple
import cv2
import numpy as np

class FaceUtils:
    @staticmethod
    def detect_faces(image: np.ndarray) -> List[Tuple[int, int, int, int]]:
        """Detect faces in an image using Haar cascades."""
        face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray_image, scaleFactor=1.1, minNeighbors=5)
        return faces

    @staticmethod
    def extract_face(image: np.ndarray, face_coordinates: Tuple[int, int, int, int]) -> np.ndarray:
        """Extract a face from an image given the coordinates."""
        x, y, w, h = face_coordinates
        return image[y:y+h, x:x+w]

    @staticmethod
    def preprocess_face(face_image: np.ndarray, size: Tuple[int, int] = (224, 224)) -> np.ndarray:
        """Preprocess the face image for model input."""
        face_image = cv2.resize(face_image, size)
        face_image = face_image.astype('float32') / 255.0  # Normalize to [0, 1]
        return face_image

    @staticmethod
    def draw_faces(image: np.ndarray, faces: List[Tuple[int, int, int, int]]) -> np.ndarray:
        """Draw rectangles around detected faces."""
        for (x, y, w, h) in faces:
            cv2.rectangle(image, (x, y), (x + w, y + h), (255, 0, 0), 2)
        return image