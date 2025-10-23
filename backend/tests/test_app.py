
from fastapi.testclient import TestClient
from app import app

client = TestClient(app)

def test_genes_search():
    r = client.get("/api/genes?q=brca")
    assert r.status_code == 200
    data = r.json()
    assert any(g["symbol"] == "BRCA1" for g in data)

def test_analyze_valid_seq():
    r = client.post("/api/analyze", json={"sequence": "ATGGGCCCTAA"})
    assert r.status_code == 200
    data = r.json()
    assert data["length"] == 11
    assert "reverse_complement" in data
    assert data["gc_content"] >= 0

def test_analyze_invalid_seq():
    r = client.post("/api/analyze", json={"sequence": "AXTG"})
    assert r.status_code == 400
