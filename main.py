from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

from db import engine, SessionLocal
from models import Base, Patient, Recommendation
from rules import evaluate_rules

app = FastAPI()

# Tabloları oluştur
Base.metadata.create_all(bind=engine)


class HastaBilgi(BaseModel):
    yas: int
    cinsiyet: str
    semptomlar: List[str]
    sigara: bool = False


@app.get("/")
def home():
    return {"mesaj": "Erdemir Check-Up Öneri Sistemi Çalışıyor"}


@app.post("/oner")
def checkup_oner(hasta: HastaBilgi):
    results = evaluate_rules(
        yas=hasta.yas,
        cinsiyet=hasta.cinsiyet,
        semptomlar=hasta.semptomlar,
        sigara=hasta.sigara
    )

    db = SessionLocal()
    try:
        patient = Patient(
            yas=hasta.yas,
            cinsiyet=hasta.cinsiyet,
            sigara=hasta.sigara,
            semptomlar=",".join(hasta.semptomlar),
        )
        db.add(patient)
        db.commit()
        db.refresh(patient)

        paketler = [r.paket for r in results]

        rec = Recommendation(
            patient_id=patient.id,
            onerilen_paketler=",".join(paketler),
            doktor_onayi=False
        )
        db.add(rec)
        db.commit()
        db.refresh(rec)

        patient_id = patient.id
        recommendation_id = rec.id

    finally:
        db.close()

    return {
        "patient_id": patient_id,
        "recommendation_id": recommendation_id,
        "oneriler": [
            {
                "paket": r.paket,
                "testler": r.testler,
                "gerekce": r.gerekce,
                "puan": r.puan
            }
            for r in results
        ]
    }