# Question 3 : modifier un tuple en passant par une liste

valeurs = (53, 23, 56, 74, 85, 22, 34)
print(f"Tuple de départ : {valeurs}")

# Un tuple ne peut pas être modifié, donc on le change en liste
liste = list(valeurs)

# Une liste peut être modifiée
liste[0] = 100

# On remet la liste en tuple
valeurs = tuple(liste)
print(f"Nouveau tuple : {valeurs}")
