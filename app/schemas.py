from pydantic import BaseModel
from typing import Optional, Dict


class MedicineBase(BaseModel):
    name: str
    manufacturer: str
    quantity_in_pack: int
    indications: Optional[str] = None
    contraindications: Optional[str] = None
    extra_info: Optional[Dict] = None


class MedicineCreate(MedicineBase):
    pass


class MedicineRead(MedicineBase):
    id: int

    class Config:
        orm_mode = True

class MedicineAvailability(BaseModel):
    medicine_name: str
    pharmacy_name: str
    price: float
    quantity: int

    class Config:
        orm_mode = True

class MedicineStats(BaseModel):
    medicine_name: str
    avg_price: float
    min_price: float
    max_price: float
    pharmacies_count: int