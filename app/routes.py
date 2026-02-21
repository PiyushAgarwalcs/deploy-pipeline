from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional

router = APIRouter(prefix="/items", tags=["items"])

# In-memory store (good enough for hackathon demo)
items_db: dict = {}
counter: int = 0


class Item(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    in_stock: bool = True


class ItemResponse(BaseModel):
    id: int
    name: str
    description: Optional[str] = None
    price: float
    in_stock: bool


@router.get("/", response_model=List[ItemResponse])
def get_all_items():
    """Return all items in the store."""
    return list(items_db.values())


@router.post("/", response_model=ItemResponse, status_code=201)
def create_item(item: Item):
    """Create a new item."""
    global counter
    counter += 1
    new_item = ItemResponse(id=counter, **item.model_dump())
    items_db[counter] = new_item
    return new_item


@router.get("/{item_id}", response_model=ItemResponse)
def get_item(item_id: int):
    """Get a single item by ID."""
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail=f"Item {item_id} not found")
    return items_db[item_id]


@router.put("/{item_id}", response_model=ItemResponse)
def update_item(item_id: int, item: Item):
    """Update an existing item."""
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail=f"Item {item_id} not found")
    updated = ItemResponse(id=item_id, **item.model_dump())
    items_db[item_id] = updated
    return updated


@router.delete("/{item_id}")
def delete_item(item_id: int):
    """Delete an item."""
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail=f"Item {item_id} not found")
    del items_db[item_id]
    return {"message": f"Item {item_id} deleted successfully"}
