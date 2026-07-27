from pydantic import BaseModel, Field

class HeadphoneCreate(BaseModel):
    brand: str
    model: str
    price: float = Field(gt=0)
    type: str

class HeadphoneResponse(HeadphoneCreate):
    id: int

    class Config:
        from_attributes = True

   