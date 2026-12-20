from app import app

def test_home():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert b"Hello Azure CI/CD!" in response.data

def test_api():
    client = app.test_client()
    response = client.get("/api")
    assert response.status_code == 200
    assert response.json["status"] == "running"
