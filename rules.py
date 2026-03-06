from typing import List
from dataclasses import dataclass

@dataclass
class RecommendationResult:
    paket: str
    testler: List[str]
    gerekce: str
    puan: int


def evaluate_rules(yas: int, cinsiyet: str, semptomlar: List[str], sigara: bool):
    results = []

    # Kardiyoloji mantığı
    if yas > 40 and "gogus_agrisi" in semptomlar:
        puan = 70
        if sigara:
            puan += 10

        results.append(
            RecommendationResult(
                paket="Kardiyoloji Check-Up",
                testler=["EKG", "EKO", "Efor Testi"],
                gerekce="Yaş ve göğüs ağrısı kardiyovasküler risk oluşturur.",
                puan=puan
            )
        )

    # Erkek Check-up
    if cinsiyet.lower() == "erkek":
        results.append(
            RecommendationResult(
                paket="Erkek Check-Up",
                testler=["PSA", "Prostat Muayenesi"],
                gerekce="Erkek hastalar için rutin ürolojik tarama önerilir.",
                puan=50
            )
        )

    return results