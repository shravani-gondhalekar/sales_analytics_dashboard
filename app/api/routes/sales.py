"""Simple CRUD routes for individual sales rows."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.sales import UploadedSale
from app.schemas.sales import SaleUpdate


router = APIRouter(prefix="/api/sales", tags=["sales"])


@router.get("/{sale_id}")
def get_sale(sale_id: int, db: Session = Depends(get_db)) -> dict:
    sale = get_sale_or_404(db, sale_id)
    return sale.to_dict()


@router.put("/{sale_id}")
def update_sale(sale_id: int, payload: SaleUpdate, db: Session = Depends(get_db)) -> dict:
    sale = get_sale_or_404(db, sale_id)
    updates = payload.model_dump(exclude_unset=True)

    for field, value in updates.items():
        setattr(sale, field, value)

    db.commit()
    db.refresh(sale)
    return sale.to_dict()


@router.delete("/{sale_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_sale(sale_id: int, db: Session = Depends(get_db)) -> None:
    sale = get_sale_or_404(db, sale_id)
    db.delete(sale)
    db.commit()


def get_sale_or_404(db: Session, sale_id: int) -> UploadedSale:
    sale = db.get(UploadedSale, sale_id)
    if sale is None:
        raise HTTPException(status_code=404, detail="Sales row not found.")
    return sale

