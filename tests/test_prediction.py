from fastapi.testclient import TestClient
from api.main import app

client = TestClient(app)


def test_predict_without_file():

    response = client.post("/predict")

    assert response.status_code == 422

def test_invalid_file():

    with open("tests/sample_files/sample.txt", "rb") as file:

        response = client.post(
            "/predict",
            files={"file": ("sample.txt", file, "text/plain")}
        )

    assert response.status_code == 400    

def test_predict_image():

    with open("tests/sample_files/Melanoma.jpg", "rb") as file:

        response = client.post(
            "/predict",
            files={
                "file": ("melanoma.jpg", file, "image/jpeg")
            }
        )

    assert response.status_code == 200

    data = response.json()

    assert "prediction" in data
    assert "confidence" in data    