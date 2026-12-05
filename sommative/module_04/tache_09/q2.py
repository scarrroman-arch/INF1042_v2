# Question 2 : un produit dans un tuple (nom, prix, quantité)

produit = ("Clavier", 49.99, 12)

print(f"Nom : {produit[0]}")
print(f"Prix : {produit[1]}")
print(f"Quantité : {produit[2]}")

# Déballage : chaque valeur va dans sa variable
nom, prix, quantite = produit
print(f"Le produit {nom} coûte {prix} $ et il y en a {quantite} en stock.")

# Un deuxième produit
produit2 = ("Souris", 24.99, 30)
print(f"Deuxième produit : {produit2}")
