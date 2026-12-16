import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from fastapi.testclient import TestClient
from app import app

client = TestClient(app)


def test_root_endpoint():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["service"] == "order-service"
    assert response.json()["status"] == "running"


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_orders_endpoint():
    response = client.get("/orders")
    assert response.status_code == 200
    orders = response.json()
    assert len(orders) == 3
    assert orders[0]["id"] == 101
    assert orders[0]["product"] == "Laptop"
