from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_search_basic():
    response = client.get("/search?term=rick&limit=5")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    for item in data:
        assert "name" in item and "type" in item and "url" in item

def test_top_pairs_basic():
    response = client.get("/top-pairs?min=1&limit=5")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    for pair in data:
        assert "character1" in pair and "character2" in pair and "episodes" in pair

def test_search_no_results():
    response = client.get("/search?term=thisdoesnotexist")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) == 0

def test_search_limit_greater_than_results():
    response = client.get("/search?term=earth&limit=1000")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0

def test_search_strip_spaces():
    response1 = client.get("/search?term=rick")
    response2 = client.get("/search?term=rick ")
    assert response1.json() == response2.json()

def test_top_pairs_min_too_high():
    response = client.get("/top-pairs?min=9999&limit=5")
    assert response.status_code == 200
    data = response.json()
    assert data == []

def test_top_pairs_max_too_low():
    response = client.get("/top-pairs?min=0&max=0&limit=5")
    assert response.status_code == 200
    data = response.json()
    assert data == []

def test_top_pairs_limit_greater_than_available():
    response = client.get("/top-pairs?min=1&limit=1000")
    assert response.status_code == 200
    data = response.json()
    assert len(data) <= 1000
    for pair in data:
        assert "character1" in pair and "character2" in pair and "episodes" in pair