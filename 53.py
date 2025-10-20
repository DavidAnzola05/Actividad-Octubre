from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional

app_DAAC = FastAPI()

class Item_DAAC(BaseModel):
    id_DAAC: Optional[int] = None
    nombre_DAAC: str
    descripcion_DAAC: Optional[str] = None
    precio_DAAC: float
    impuesto_DAAC: Optional[float] = None

items_db_DAAC = []
next_id_DAAC = 1

@app_DAAC.post("/items_DAAC/", response_model=Item_DAAC, status_code=201)
async def create_item_DAAC(item: Item_DAAC):
    global next_id_DAAC
    item.id_DAAC = next_id_DAAC
    next_id_DAAC += 1
    items_db_DAAC.append(item)
    return item

@app_DAAC.get("/items_DAAC/", response_model=List[Item_DAAC])
async def read_items_DAAC():
    return items_db_DAAC

@app_DAAC.get("/items_DAAC/{item_id_DAAC}", response_model=Item_DAAC)
async def read_item_DAAC(item_id_DAAC: int):
    for item in items_db_DAAC:
        if item.id_DAAC == item_id_DAAC:
            return item
    raise HTTPException(status_code=404, detail="Item no encontrado DAAC")

@app_DAAC.put("/items_DAAC/{item_id_DAAC}", response_model=Item_DAAC)
async def update_item_DAAC(item_id_DAAC: int, item: Item_DAAC):
    for idx, stored_item in enumerate(items_db_DAAC):
        if stored_item.id_DAAC == item_id_DAAC:
            update_data = item.dict(exclude_unset=True)
            updated_item = stored_item.copy(update=update_data)
            items_db_DAAC[idx] = updated_item
            return updated_item
    raise HTTPException(status_code=404, detail="Item no encontrado DAAC")

@app_DAAC.delete("/items_DAAC/{item_id_DAAC}", status_code=204)
async def delete_item_DAAC(item_id_DAAC: int):
    global items_db_DAAC
    initial_len = len(items_db_DAAC)
    items_db_DAAC = [item for item in items_db_DAAC if item.id_DAAC != item_id_DAAC]
    if len(items_db_DAAC) == initial_len:
        raise HTTPException(status_code=404, detail="Item no encontrado DAAC")
    return {"mensaje_DAAC": "Item eliminado exitosamente"}
