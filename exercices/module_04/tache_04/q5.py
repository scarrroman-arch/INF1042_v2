# Question 5 : somme de chaque ligne d'une grille

grille = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

sommes = []

# Chaque "ligne" est une petite liste, comme [1, 2, 3]
for ligne in grille:
    somme = 0
    for valeur in ligne:
        somme += valeur
    sommes.append(somme)

print(f"Sommes : {sommes}")
