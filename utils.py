
def afficher_types(**variables):
    print(f"--- Types des variables ---")
    for nom, valeur in variables.items():
        print(f"{nom} : {type(valeur)}")
