# Question 1 : écrire 1000 valeurs aléatoires dans un fichier

import random

# "w" ouvre le fichier en écriture (il est créé s'il n'existe pas)
# with ferme le fichier automatiquement à la fin du bloc
with open("valeurs.txt", "w", encoding="utf-8") as fichier:
    for i in range(1000):
        valeur = random.randint(0, 100000)
        # write() n'ajoute pas de saut de ligne, donc on met \n
        fichier.write(f"{valeur}\n")

print("Le fichier valeurs.txt a été créé avec 1000 valeurs.")
