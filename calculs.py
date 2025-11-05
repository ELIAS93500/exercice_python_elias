

def calcul_ht(prix_unitaire: float, quantite: int) -> float:
    return round(prix_unitaire * quantite, 2)

def calcul_ttc(montant_ht: float, tva: float) -> float:
    return round(montant_ht * (1 + tva), 2)
