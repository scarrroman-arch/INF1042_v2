# Question 3 : comparer deux listes de lecture

liste_a = ["Batterie", "Basse", "Piano", "Basse", "Guitare", "Batterie"]
liste_b = ["Piano", "Voix", "Guitare", "Synthé", "Piano"]

# set() enlève les doublons
set_a = set(liste_a)
set_b = set(liste_b)

print(f"Liste A sans doublons : {set_a}")
print(f"Liste B sans doublons : {set_b}")
print(f"Dans les deux listes : {set_a & set_b}")
print(f"Dans une seule liste : {set_a ^ set_b}")
print(f"Tous les instruments : {set_a | set_b}")
