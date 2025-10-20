from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional

app_DAAC = FastAPI()
class Item_DAAC(BaseModel):
    id_DAAC: Optional[int] = None
    name_DAAC: str
    description_DAAC: Optional[str] = None
    price_DAAC: float
    tax_DAAC: Optional[float] = None

items_db_DAAC = []
next_id_DAAC = 1

@app_DAAC.post("/items_DAAC/", response_model=Item_DAAC, status_code=201)
async def create_item_DAAC(item_DAAC: Item_DAAC):
    global next_id_DAAC
    item_DAAC.id_DAAC = next_id_DAAC
    next_id_DAAC += 1
    items_db_DAAC.append(item_DAAC)
    return item_DAAC

@app_DAAC.get("/items_DAAC/", response_model=List[Item_DAAC])
async def read_items_DAAC():
    return items_db_DAAC

@app_DAAC.get("/items_DAAC/{item_id_DAAC}", response_model=Item_DAAC)
async def read_item_DAAC(item_id_DAAC: int):
    for item_DAAC in items_db_DAAC:
        if item_DAAC.id_DAAC == item_id_DAAC:
            return item_DAAC
    raise HTTPException(status_code=404, detail="Item not found")

@app_DAAC.put("/items_DAAC/{item_id_DAAC}", response_model=Item_DAAC)
async def update_item_DAAC(item_id_DAAC: int, item_DAAC: Item_DAAC):
    for idx_DAAC, stored_item_DAAC in enumerate(items_db_DAAC):
        if stored_item_DAAC.id_DAAC == item_id_DAAC:
            update_data_DAAC = item_DAAC.dict(exclude_unset=True)
            updated_item_DAAC = stored_item_DAAC.copy(update=update_data_DAAC)
            items_db_DAAC[idx_DAAC] = updated_item_DAAC
            return updated_item_DAAC
    raise HTTPException(status_code=404, detail="Item not found")

@app_DAAC.delete("/items_DAAC/{item_id_DAAC}", status_code=204)
async def delete_item_DAAC(item_id_DAAC: int):
    global items_db_DAAC
    initial_len_DAAC = len(items_db_DAAC)
    items_db_DAAC = [item_DAAC for item_DAAC in items_db_DAAC if item_DAAC.id_DAAC != item_id_DAAC]
    if len(items_db_DAAC) == initial_len_DAAC:
        raise HTTPException(status_code=404, detail="Item not found")
