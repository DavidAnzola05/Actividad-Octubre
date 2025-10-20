from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict
import requests
import pytest
import time

app_DAAC = FastAPI()

class Item_DAAC(BaseModel):
    name: str
    price: float
    is_offer: bool = None

items_db_DAAC: Dict[str, Item_DAAC] = {}

@app_DAAC.get("/")
async def read_root_DAAC():
    return {"message": "Welcome to the API!"}

@app_DAAC.post("/items/", response_model=Item_DAAC)
async def create_item_DAAC(item: Item_DAAC):
    if item.name in items_db_DAAC:
        raise HTTPException(status_code=400, detail="Item already exists")
    items_db_DAAC[item.name] = item
    return item

@app_DAAC.get("/items/{item_name}", response_model=Item_DAAC)
async def read_item_DAAC(item_name: str):
    if item_name not in items_db_DAAC:
        raise HTTPException(status_code=404, detail="Item not found")
    return items_db_DAAC[item_name]


BASE_URL_DAAC = "http://127.0.0.1:8000"

@pytest.fixture(scope="module", autouse=True)
def run_api_server_DAAC():
    print(f"\nPor favor, asegúrate de que la API esté corriendo en {BASE_URL_DAAC}")
    time.sleep(2)
    yield
    print("\nAPI tests finished.")

def test_read_root_DAAC(run_api_server_DAAC):
    response = requests.get(f"{BASE_URL_DAAC}/")
    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to the API!"}
    print("test_read_root_DAAC passed")

def test_create_item_success_DAAC(run_api_server_DAAC):
    item_data = {"name": "Laptop", "price": 1200.0, "is_offer": True}
    response = requests.post(f"{BASE_URL_DAAC}/items/", json=item_data)
    assert response.status_code == 200
    assert response.json() == item_data
    print("test_create_item_success_DAAC passed")

def test_create_item_already_exists_DAAC(run_api_server_DAAC):
    item_data = {"name": "Laptop", "price": 1200.0, "is_offer": True}
    response = requests.post(f"{BASE_URL_DAAC}/items/", json=item_data)
    assert response.status_code == 400
    assert response.json() == {"detail": "Item already exists"}
    print("test_create_item_already_exists_DAAC passed")

def test_read_non_existent_item_DAAC(run_api_server_DAAC):
    response = requests.get(f"{BASE_URL_DAAC}/items/NonExistentItem")
    assert response.status_code == 404
    assert response.json() == {"detail": "Item not found"}
    print("test_read_non_existent_item_DAAC passed")

if __name__ == "__main__":
    test_read_root_DAAC()
    test_create_item_success_DAAC()
    test_create_item_already_exists_DAAC()
    test_read_non_existent_item_DAAC()
