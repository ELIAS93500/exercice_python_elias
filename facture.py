
def afficher_facture(nom_boutique, produit, quantite, montant_ht, tva, montant_ttc):
    print("--------------------------------------------------")
    print(f"{nom_boutique}")
    print("--------------------------------------------------")
    print("Produit\t\tQté\tHT")
    print(f"{produit.capitalize()} ........................... {quantite}\t{montant_ht}")
    print("--------------------------------------------------")
    print(f"Total HT : {montant_ht} €")
    print(f"TVA : {round(montant_ht * tva, 2)} €")
    print(f"Total TTC : {montant_ttc} €")
    print("--------------------------------------------------")
