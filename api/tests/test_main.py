import pytest
from fastapi.testclient import TestClient
from io import BytesIO

from api.app.main import app


@pytest.fixture
def client():
    return TestClient(app)


def test_health_check(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_analyze_room_success(client):
    # Create a minimal test image
    image_data = b"\x89PNG\r\n\x1a\n" + b"\x00" * 100
    files = {"image": ("test.png", BytesIO(image_data), "image/png")}
    
    response = client.post("/analyze-room", files=files)
    assert response.status_code == 200
    
    data = response.json()
    assert "analysis" in data
    assert "id" in data["analysis"]
    assert "styleTags" in data["analysis"]
    assert "dimensions" in data["analysis"]


def test_recommendations_not_found(client):
    response = client.get("/recommendations?analysis_id=invalid-id")
    assert response.status_code == 404


def test_recommendations_success(client):
    # First upload a room
    image_data = b"\x89PNG\r\n\x1a\n" + b"\x00" * 100
    files = {"image": ("test.png", BytesIO(image_data), "image/png")}
    
    upload_response = client.post("/analyze-room", files=files)
    analysis_id = upload_response.json()["analysis"]["id"]
    
    # Then get recommendations
    response = client.get(f"/recommendations?analysis_id={analysis_id}")
    assert response.status_code == 200
    
    data = response.json()
    assert "recommendations" in data
    assert isinstance(data["recommendations"], list)


def test_assets_not_found(client):
    response = client.get("/assets?item_id=invalid-id")
    assert response.status_code == 404


def test_assets_success(client):
    response = client.get("/assets?item_id=sofa-001")
    assert response.status_code == 200
    
    data = response.json()
    assert "item" in data
    assert data["item"]["id"] == "sofa-001"
    assert "productLinks" in data
