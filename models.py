from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from db import Base

class Patient(Base):
    __tablename__ = "patients"

    id = Column(Integer, primary_key=True, index=True)
    yas = Column(Integer)
    cinsiyet = Column(String)
    sigara = Column(Boolean)
    semptomlar = Column(String)

    recommendations = relationship("Recommendation", back_populates="patient")


class Recommendation(Base):
    __tablename__ = "recommendations"

    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey("patients.id"))
    onerilen_paketler = Column(String)
    doktor_onayi = Column(Boolean, default=False)

    patient = relationship("Patient", back_populates="recommendations")