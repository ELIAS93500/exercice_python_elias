

def verifier_stock(stock: int, quantite: int):
    if quantite <= 0:
        print("Entrez un nombre positif.")
        exit()
    elif quantite > stock:
        print(" Désolé, pas assez de stock.")
        exit()
    else:
        print(f" Commande validée pour {quantite} paire(s).")

def verifier_etat_stock(stock: int, prix: float):
    if stock < 10:
        print("‼Stock bientôt épuisé !!")
    elif 10 < stock < 15 and prix > 5:
        print(" Attention produit presque en rupture !!")
