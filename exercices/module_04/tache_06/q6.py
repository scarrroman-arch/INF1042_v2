# Question 6 : choisir les noms au hasard, un à la fois

import random

eleves = {"Alexandre", "Lorenzo", "Yonas", "Sebastian", "Liam", "Joshua", "Ben",
          "Hansel", "Elisee", "Verlaine", "Miguel", "Roman", "Edwin", "Alexander"}

# On copie le set pour ne pas vider l'original
restants = set(eleves)
numero = 1

while len(restants) > 0:
    # random.choice() a besoin d'une liste (un set n'a pas d'index)
    nom = random.choice(list(restants))

    # On enlève le nom pour qu'il ne soit pas choisi deux fois
    restants.remove(nom)

    print(f"{numero}. {nom}")
    numero += 1

print(f"Tous les {len(eleves)} noms ont été choisis.")
