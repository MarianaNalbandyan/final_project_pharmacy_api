from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from app import models, schemas
from app.database import SessionLocal
from typing import List
from fastapi import HTTPException
from sqlalchemy import asc, desc
from sqlalchemy import func
from sqlalchemy import text

app = FastAPI(title="Pharmacy API")


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
def root():
    return {"message": "Pharmacy API is running"}


@app.get("/db-check")
def db_check(db: Session = Depends(get_db)):
    return {"status": "database connection OK"}

@app.post("/medicines", response_model=schemas.MedicineRead)
def create_medicine(
    medicine: schemas.MedicineCreate,
    db: Session = Depends(get_db)
):
    db_medicine = models.Medicine(**medicine.dict())
    db.add(db_medicine)
    db.commit()
    db.refresh(db_medicine)
    return db_medicine


@app.get("/medicines", response_model=List[schemas.MedicineRead])
def get_medicines(
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db)
):
    medicines = (
        db.query(models.Medicine)
        .offset(skip)
        .limit(limit)
        .all()
    )
    return medicines

@app.get("/medicines/{medicine_id}", response_model=schemas.MedicineRead)
def get_medicine(
    medicine_id: int,
    db: Session = Depends(get_db)
):
    medicine = (
        db.query(models.Medicine)
        .filter(models.Medicine.id == medicine_id)
        .first()
    )

    if not medicine:
        raise HTTPException(status_code=404, detail="Medicine not found")

    return medicine

@app.delete("/medicines/{medicine_id}")
def delete_medicine(
    medicine_id: int,
    db: Session = Depends(get_db)
):
    medicine = (
        db.query(models.Medicine)
        .filter(models.Medicine.id == medicine_id)
        .first()
    )

    if not medicine:
        raise HTTPException(status_code=404, detail="Medicine not found")

    db.delete(medicine)
    db.commit()

    return {"detail": "Medicine deleted"}

@app.put("/medicines/{medicine_id}/quantity")
def update_medicine_quantity(
    medicine_id: int,
    new_quantity: int,
    manufacturer: str,
    db: Session = Depends(get_db)
):
    medicine = (
        db.query(models.Medicine)
        .filter(
            models.Medicine.id == medicine_id,
            models.Medicine.manufacturer == manufacturer
        )
        .first()
    )

    if not medicine:
        raise HTTPException(
            status_code=404,
            detail="Medicine not found or manufacturer mismatch"
        )

    medicine.quantity_in_pack = new_quantity
    db.commit()
    db.refresh(medicine)

    return medicine

@app.get("/availability")
def get_medicine_availability(
    min_price: float = 0,
    sort_by_price: str = "asc",
    db: Session = Depends(get_db)
):
    query = (
        db.query(
            models.Medicine.name.label("medicine_name"),
            models.Pharmacy.name.label("pharmacy_name"),
            models.Availability.price,
            models.Availability.quantity
        )
        .join(models.Availability, models.Availability.medicine_id == models.Medicine.id)
        .join(models.Pharmacy, models.Availability.pharmacy_id == models.Pharmacy.id)
        .filter(models.Availability.price >= min_price)
    )

    if sort_by_price == "desc":
        query = query.order_by(desc(models.Availability.price))
    else:
        query = query.order_by(asc(models.Availability.price))

    return query.all()


@app.get("/medicines/stats", response_model=list[schemas.MedicineStats])
def get_medicine_stats(
    db: Session = Depends(get_db)
):
    stats = (
        db.query(
            models.Medicine.name.label("medicine_name"),
            func.avg(models.Availability.price).label("avg_price"),
            func.min(models.Availability.price).label("min_price"),
            func.max(models.Availability.price).label("max_price"),
            func.count(models.Availability.pharmacy_id).label("pharmacies_count")
        )
        .join(models.Availability, models.Availability.medicine_id == models.Medicine.id)
        .group_by(models.Medicine.name)
        .all()
    )

    return stats

@app.get("/medicines/search/json", response_model=list[schemas.MedicineRead])
def search_medicines_by_json(
    key: str,
    value: str,
    db: Session = Depends(get_db)
):
    results = (
        db.query(models.Medicine)
        .filter(
            text("extra_info ->> :key = :value")
        )
        .params(key=key, value=value)
        .all()
    )

    return results




