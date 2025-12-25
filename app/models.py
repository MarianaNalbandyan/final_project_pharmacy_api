from sqlalchemy import Column, Integer, String, Text, ForeignKey, Date, Numeric
from sqlalchemy.orm import declarative_base, relationship
from sqlalchemy.dialects.postgresql import JSONB

Base = declarative_base()

class Medicine(Base):
    __tablename__ = "medicine" #имя таблицы в postgresSql

    id = Column(Integer, primary_key=True) #аналог SERIAL PRIMARY KEY
    name = Column(String(255), nullable=False)
    manufacturer = Column(String(255), nullable=False)
    quantity_in_pack = Column(Integer, nullable=False)

    indications = Column(Text)
    contraindications = Column(Text)

    extra_info = Column(JSONB)


class Pharmacy(Base):
    __tablename__ = "pharmacy"

    id = Column(Integer, primary_key=True)
    name = Column(String(255), nullable=False)

    address = Column(String(255), nullable=False)
    phone = Column(String(50))
    specialization = Column(String(255))


class Availability(Base):
    __tablename__ = "availability"

    id = Column(Integer, primary_key=True)

    pharmacy_id = Column(
        Integer,
        ForeignKey("pharmacy.id"),
        nullable=False
    )

    medicine_id = Column(
        Integer,
        ForeignKey("medicine.id"),
        nullable=False
    )

    price = Column(Numeric(10, 2), nullable=False)
    quantity = Column(Integer, nullable=False)

    arrival_date = Column(Date)
    expiration_date = Column(Date)

    pharmacy = relationship("Pharmacy")
    medicine = relationship("Medicine")