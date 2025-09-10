import pytest
from backend.app.services.facial_recognition_service import FacialRecognitionService

@pytest.fixture
def facial_recognition_service():
    return FacialRecognitionService()

def test_recognize_face_success(facial_recognition_service):
    image_path = "path/to/test/image.jpg"  # Replace with a valid test image path
    result = facial_recognition_service.recognize_face(image_path)
    assert result is not None
    assert result['status'] == 'success'

def test_recognize_face_failure(facial_recognition_service):
    image_path = "path/to/invalid/image.jpg"  # Replace with an invalid test image path
    result = facial_recognition_service.recognize_face(image_path)
    assert result is not None
    assert result['status'] == 'failure'

def test_enroll_face_success(facial_recognition_service):
    user_id = "test_user"
    image_path = "path/to/enroll/image.jpg"  # Replace with a valid test image path
    result = facial_recognition_service.enroll_face(user_id, image_path)
    assert result is not None
    assert result['status'] == 'success'

def test_enroll_face_failure(facial_recognition_service):
    user_id = "test_user"
    image_path = "path/to/invalid/enroll/image.jpg"  # Replace with an invalid test image path
    result = facial_recognition_service.enroll_face(user_id, image_path)
    assert result is not None
    assert result['status'] == 'failure'