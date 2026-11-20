# Question 2 : garder seulement les valeurs positives

L = [3, -1, 4, -2, 0, 5, -9]

positifs = []

# On regarde chaque valeur dans l'ordre.
# 0 n'est pas positif, donc on garde seulement les valeurs > 0.
for valeur in L:
    if valeur > 0:
        positifs.append(valeur)

print(f"Positifs : {positifs}")
