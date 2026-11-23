# Question 5 : compter les mots avec un dictionnaire

mots = ["chat", "chien", "chat", "oiseau", "chien", "chat"]

compte = {}

# get(mot, 0) donne 0 si le mot n'est pas encore dans le dict,
# puis on ajoute 1
for mot in mots:
    compte[mot] = compte.get(mot, 0) + 1

print(compte)
