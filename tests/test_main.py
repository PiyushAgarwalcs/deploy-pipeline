from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


# ─── Health & Root ───────────────────────────────────────────────


def test_root():
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert "message" in data
    assert "docs" in data


def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ok"
    assert "version" in data
    assert "environment" in data


# ─── Get All Items ────────────────────────────────────────────────


def test_get_all_items_empty():
    response = client.get("/items/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


# ─── Create Item ──────────────────────────────────────────────────


def test_create_item():
    payload = {
        "name": "Laptop",
        "description": "A fast laptop",
        "price": 999.99,
        "in_stock": True,
    }
    response = client.post("/items/", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Laptop"
    assert data["price"] == 999.99
    assert "id" in data


def test_create_item_without_description():
    payload = {"name": "Mouse", "price": 29.99}
    response = client.post("/items/", json=payload)
    assert response.status_code == 201
    assert response.json()["name"] == "Mouse"


def test_create_item_invalid_missing_price():
    payload = {"name": "Keyboard"}  # price is required
    response = client.post("/items/", json=payload)
    assert response.status_code == 422  # Unprocessable Entity


# ─── Get Single Item ──────────────────────────────────────────────


def test_get_item_by_id():
    # First create one
    payload = {"name": "Monitor", "price": 299.99}
    create_resp = client.post("/items/", json=payload)
    item_id = create_resp.json()["id"]

    response = client.get(f"/items/{item_id}")
    assert response.status_code == 200
    assert response.json()["id"] == item_id
    assert response.json()["name"] == "Monitor"


def test_get_item_not_found():
    response = client.get("/items/99999")
    assert response.status_code == 404
    assert "not found" in response.json()["detail"]


# ─── Update Item ──────────────────────────────────────────────────


def test_update_item():
    payload = {"name": "Headphones", "price": 79.99}
    create_resp = client.post("/items/", json=payload)
    item_id = create_resp.json()["id"]

    updated = {"name": "Headphones Pro", "price": 149.99, "in_stock": False}
    response = client.put(f"/items/{item_id}", json=updated)
    assert response.status_code == 200
    assert response.json()["name"] == "Headphones Pro"
    assert response.json()["price"] == 149.99
    assert response.json()["in_stock"] is False


def test_update_item_not_found():
    payload = {"name": "Ghost", "price": 1.0}
    response = client.put("/items/99999", json=payload)
    assert response.status_code == 404


# ─── Delete Item ──────────────────────────────────────────────────


def test_delete_item():
    payload = {"name": "Webcam", "price": 59.99}
    create_resp = client.post("/items/", json=payload)
    item_id = create_resp.json()["id"]

    response = client.delete(f"/items/{item_id}")
    assert response.status_code == 200
    assert "deleted" in response.json()["message"]

    # Confirm it's gone
    get_resp = client.get(f"/items/{item_id}")
    assert get_resp.status_code == 404


def test_delete_item_not_found():
    response = client.delete("/items/99999")
    assert response.status_code == 404
