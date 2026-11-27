# Question 3 : joueurs avec moins de 5 points par match

import pandas as pd

df = pd.read_csv("basket.csv")

# df["ppg"] < 5 donne True ou False pour chaque ligne.
# df[...] garde seulement les lignes où c'est True.
low_scorers = df[df["ppg"] < 5]

print(f"Joueurs avec moins de 5 points par match : {len(low_scorers)}")
print(low_scorers[["Player", "Team", "ppg"]])

# index=False évite d'écrire les numéros de ligne de pandas dans le fichier
low_scorers.to_csv("low_scorers.csv", index=False)
print("Fichier créé : low_scorers.csv")
