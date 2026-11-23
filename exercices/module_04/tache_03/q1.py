# Question 1 : enlever les doublons avec un set

import random

# Liste de 100 nombres au hasard entre 1 et 20 (il y aura des doublons)
liste = []
for i in range(100):
    liste.append(random.randint(1, 20))

print(f"Liste de départ ({len(liste)} éléments) : {liste}")

# Un set ne garde pas les doublons
ensemble = set(liste)

# On remet le set en liste, puis on la trie
liste_triee = list(ensemble)
liste_triee.sort()

print(f"Sans doublons et triée ({len(liste_triee)} éléments) : {liste_triee}")
