from app import app


def test_home():
    client = app.test_client()
    r = client.get("/")
    assert r.status_code == 200
    assert b"Hello Azure CI/CD!" in r.data


def test_api():
    client = app.test_client()
    r = client.get("/api")
    assert r.status_code == 200
    data = r.get_json()
    assert data["status"] == "running"
    assert "version" in data
    assert "client_ip" in data


def test_health():
    client = app.test_client()
    r = client.get("/health")
    assert r.status_code == 200
    assert r.get_json()["status"] == "healthy"