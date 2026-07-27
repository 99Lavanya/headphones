from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

import curd
import schemas
from database import SessionLocal

router = APIRouter(
    prefix="/headphones",
    tags=["Headphones"]
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/")
def create_headphone(headphone: schemas.HeadphoneCreate, db: Session = Depends(get_db)):
    return curd.create_headphone(db, headphone)


@router.get("/")
def get_headphones(db: Session = Depends(get_db)):
    return curd.get_all_headphones(db)


@router.get("/{headphone_id}")
def get_headphone(headphone_id: int, db: Session = Depends(get_db)):
    headphone = curd.get_headphone(db, headphone_id)

    if headphone is None:
        raise HTTPException(status_code=404, detail="Headphone not found")

    return headphone


@router.put("/{headphone_id}")
def update_headphone(headphone_id: int, headphone: schemas.HeadphoneCreate, db: Session = Depends(get_db)):
    updated = curd.update_headphone(db, headphone_id, headphone)

    if updated is None:
        raise HTTPException(status_code=404, detail="Headphone not found")

    return updated


@router.delete("/{headphone_id}")
def delete_headphone(headphone_id: int, db: Session = Depends(get_db)):
    deleted = curd.delete_headphone(db, headphone_id)

    if deleted is None:
        raise HTTPException(status_code=404, detail="Headphone not found")

    return {"message": "Headphone deleted successfully"}