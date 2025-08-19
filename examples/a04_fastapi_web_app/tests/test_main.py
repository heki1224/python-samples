from fastapi.testclient import TestClient
from examples.a04_fastapi_web_app.main import app

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to the FastAPI sample"}

def test_read_item_not_found():
    response = client.get("/items/2000")
    assert response.status_code == 404
    assert response.json() == {"detail": "Item not found"}

def test_update_item():
    response = client.put(
        "/items/10",
        json={"name": "Test Item", "price": 9.99}
    )
    assert response.status_code == 200
    assert response.json() == {"item_name": "Test Item", "item_id": 10}