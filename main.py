
from variables import *
from calculs import calcul_ht, calcul_ttc
from verification import verifier_stock, verifier_etat_stock
from facture import afficher_facture
from utils import afficher_types

print(f"Bienvenue chez {nom_boutique} ! Nous vendons des {produit} à {prix_unitaire} € l’unité avec une TVA de {tva*100}%.")
print(f"Stock actuel : {quantite_stock}, solde client : {compte_client} €, solde boutique : {compte_boutique} €.\n")

try:
    chaussettes_achetees = int(input("Combien de paires de chaussettes voulez-vous acheter ? "))
except ValueError:
    print("Veuillez entrer un nombre valide.")
    exit()

verifier_stock(quantite_stock, chaussettes_achetees)

montant_ht = calcul_ht(prix_unitaire, chaussettes_achetees)
montant_ttc = calcul_ttc(montant_ht, tva)
stock_restant = quantite_stock - chaussettes_achetees

if montant_ttc > compte_client:
    print(" Fonds insuffisants.")
    exit()

compte_client -= montant_ttc
compte_boutique += montant_ttc

verifier_etat_stock(stock_restant, prix_unitaire)

montant_ttc_str = f"{montant_ttc} €"
print(f"Le montant TTC de la vente est : {montant_ttc_str}")

afficher_facture(nom_boutique, produit, chaussettes_achetees, montant_ht, tva, montant_ttc)

afficher_types(
    nom_boutique = nom_boutique,
    produit = produit,
    prix_unitaire = prix_unitaire,
    quantite_stock = quantite_stock,
    tva = tva,
    compte_client = compte_client,
    compte_boutique = compte_boutique,
    chaussettes_achetees = chaussettes_achetees,
    montant_ht = montant_ht,
    montant_ttc = montant_ttc,
    stock_restant = stock_restant
)
