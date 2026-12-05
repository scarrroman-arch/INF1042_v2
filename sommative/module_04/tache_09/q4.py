# Question 4 : l'inventaire d'un magasin (produit : quantité)

inventaire = {"stylos": 24, "cahiers": 15, "gommes": 10}

print(f"Cahiers : {inventaire.get('cahiers')}")

inventaire["marqueurs"] = 18   # nouveau produit
inventaire["stylos"] = 30      # nouvelle quantité
inventaire.pop("gommes")       # enlève les gommes

for produit, quantite in inventaire.items():
    print(f"{produit} : {quantite}")

print(f"Total en stock : {sum(inventaire.values())}")
