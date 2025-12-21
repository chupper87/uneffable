from fastapi.testclient import TestClient
from uneffable.main import app

client = TestClient(app)


def test_hello_world() -> None:
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == "Hello World"
