# Question 1 : charger le CSV et afficher les 5 premières lignes

import pandas as pd

# read_csv() lit le fichier et crée un DataFrame (un tableau)
df = pd.read_csv("basket.csv")

# head(5) donne les 5 premières lignes.
# to_string() affiche toutes les colonnes (sinon pandas en cache avec "...")
print(df.head(5).to_string())
