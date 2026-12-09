from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_add_two_positive_numbers() -> None:
    response = client.post("/api/v1/addition", json={"a": 10, "b": 5})

    assert response.status_code == 200
    assert response.json() == {"result": 15.0}


def test_add_negative_and_decimal_numbers() -> None:
    response = client.post("/api/v1/addition", json={"a": -2.5, "b": 1.25})

    assert response.status_code == 200
    assert response.json() == {"result": -1.25}


def test_reject_missing_number() -> None:
    response = client.post("/api/v1/addition", json={"a": 10})

    assert response.status_code == 422
