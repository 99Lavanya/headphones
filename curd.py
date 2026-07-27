from sqlalchemy.orm import Session
import models
import schemas


def create_headphone(db: Session, headphone: schemas.HeadphoneCreate):
    new_headphone = models.Headphone(**headphone.model_dump())
    db.add(new_headphone)
    db.commit()
    db.refresh(new_headphone)
    return new_headphone


def get_all_headphones(db: Session):
    return db.query(models.Headphone).all()


def get_headphone(db: Session, headphone_id: int):
    return db.query(models.Headphone).filter(
        models.Headphone.id == headphone_id
    ).first()


def update_headphone(db: Session, headphone_id: int, headphone: schemas.HeadphoneCreate):
    db_headphone = get_headphone(db, headphone_id)

    if db_headphone:
        db_headphone.brand = headphone.brand
        db_headphone.model = headphone.model
        db_headphone.price = headphone.price
        db_headphone.type = headphone.type

        db.commit()
        db.refresh(db_headphone)

    return db_headphone


def delete_headphone(db: Session, headphone_id: int):
    db_headphone = get_headphone(db, headphone_id)

    if db_headphone:
        db.delete(db_headphone)
        db.commit()

    return db_headphone