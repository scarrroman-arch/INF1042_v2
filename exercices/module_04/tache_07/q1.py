# Question 1 : créer un dictionnaire

# Chaque clé (à gauche) est associée à une valeur (à droite)
élève = {"nom": "Roman", "age": 19, "programme": "Techniques des systèmes informatiques"}

print(élève)

# get() lit une valeur sans erreur, même si la clé n'existe pas
print(f"Nom : {élève.get('nom')}")
print(f"Âge : {élève.get('age')}")
print(f"Programme : {élève.get('programme')}")
