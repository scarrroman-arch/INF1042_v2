# Question 2 : nombre de joueurs par position

import pandas as pd

df = pd.read_csv("basket.csv")

# value_counts() compte combien de fois chaque valeur apparaît dans la colonne
par_position = df["position"].value_counts()

print("Nombre de joueurs par position :")
print(par_position)
