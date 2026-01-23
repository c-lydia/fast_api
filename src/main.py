from typing import Optional, Dict
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title = "FastAPI")
class Item(BaseModel):
    name: str
    price: float = Field(..., gt = 0)
    is_offer: Optional[bool] = False

class ItemUpdate(BaseModel):
    name: Optional[str] = None
    price: Optional[float] = Field(None, gt = 0)
    is_offer: Optional[bool] = None

items_db: Dict[int, Item] = {}
item_id_counter = 1

@app.get("/")
async def root():
    return {"status": "API running 🚀"}

@app.post("/items", response_model=Item)
async def create_item(item: Item):
    global item_id_counter
    item_id = item_id_counter
    items_db[item_id] = item
    item_id_counter += 1
    return {
        "item_id": item_id,
        "item": item
    }

@app.get("/items")
async def get_items():
    return items_db

@app.get("/items/{item_id}", response_model=Item)
async def get_item(item_id: int):
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item not found")
    return items_db[item_id]

@app.put("/items/{item_id}", response_model=Item)
async def update_item(item_id: int, item: ItemUpdate):
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item not found")

    stored_item = items_db[item_id]

    updated_data = item.model_dump(exclude_unset=True)
    updated_item = stored_item.model_copy(update=updated_data)

    items_db[item_id] = updated_item
    return updated_item

@app.delete("/items/{item_id}")
async def delete_item(item_id: int):
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item not found")

    del items_db[item_id]
    return {"deleted": item_id}
