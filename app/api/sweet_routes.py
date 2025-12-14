from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from app.sweets.service import (
    add_sweet,
    list_sweets,
    purchase_sweet,
    search_sweets,
)
from app.auth.dependencies import get_current_user, require_admin

router = APIRouter()


class SweetCreate(BaseModel):
    name: str
    category: str
    price: float
    quantity: int


@router.get("/")
def get_sweets(user=Depends(get_current_user)):
    return list_sweets()


@router.post("/")
def create_sweet(data: SweetCreate, user=Depends(require_admin)):
    return add_sweet(
        data.name,
        data.category,
        data.price,
        data.quantity
    )


@router.post("/{sweet_id}/purchase")
def purchase(sweet_id: int, user=Depends(get_current_user)):
    try:
        return purchase_sweet(sweet_id)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/search")
def search(
    name: str | None = None,
    category: str | None = None,
    min_price: float | None = None,
    max_price: float | None = None,
    user=Depends(get_current_user),
):
    return search_sweets(name, category, min_price, max_price)
