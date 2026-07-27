from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

import models
import schemas
from database import engine, get_db

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome"}

# Create
@app.post("/headphones", response_model=schemas.HeadphoneResponse)
def create_headphone(headphone: schemas.HeadphoneCreate, db: Session = Depends(get_db)):
    db_headphone = models.Headphone(**headphone.model_dump())
    db.add(db_headphone)
    db.commit()
    db.refresh(db_headphone)
    return db_headphone

# Read
@app.get("/headphones", response_model=list[schemas.HeadphoneResponse])
def get_headphones(db: Session = Depends(get_db)):
    return db.query(models.Headphone).all()

# Read by ID
@app.get("/headphones/{id}", response_model=schemas.HeadphoneResponse)
def get_headphone(id: int, db: Session = Depends(get_db)):
    headphone = db.query(models.Headphone).filter(models.Headphone.id == id).first()
    if not headphone:
        raise HTTPException(status_code=404, detail="Headphone not found")
    return headphone

# Update
@app.put("/headphones/{id}", response_model=schemas.HeadphoneResponse)
def update_headphone(id: int, data: schemas.HeadphoneCreate, db: Session = Depends(get_db)):
    headphone = db.query(models.Headphone).filter(models.Headphone.id == id).first()
    if not headphone:
        raise HTTPException(status_code=404, detail="Headphone not found")

    headphone.brand = data.brand
    headphone.model = data.model
    headphone.price = data.price
    headphone.type = data.type

    db.commit()
    db.refresh(headphone)
    return headphone

# Delete
@app.delete("/headphones/{id}")
def delete_headphone(id: int, db: Session = Depends(get_db)):
    headphone = db.query(models.Headphone).filter(models.Headphone.id == id).first()
    if not headphone:
        raise HTTPException(status_code=404, detail="Headphone not found")

    db.delete(headphone)
    db.commit()

    return {"message": "Headphone deleted successfully"}
