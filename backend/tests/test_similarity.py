from fastapi.testclient import TestClient
from app.main import app

text_a = "cipollina puzzolente"
text_b = "marianno volante"

client = TestClient(app)

def test_similarity_correct():
    response = client.post("/similarity", json={"text_a": text_a, "text_b": text_b})
    print(response.json())
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

def test_similarity_missing():
    response = client.post("/similarity", json={"text_a": text_a})
    print(response.json())
    assert response.status_code == 422
    assert response.json()["detail"][0]["type"] == "missing"
    


def test_similarity_empty():
    response = client.post("/similarity", json={"text_a": "", "text_b": ""})
    print(response.json())
    assert response.status_code == 422
    assert response.json()["detail"][0]["type"] == "string_too_short"