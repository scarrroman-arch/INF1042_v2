# Question 4 : les équipes des 10 plus hauts salaires

import pandas as pd

df = pd.read_csv("basket.csv")

# nlargest(10, "salary") garde les 10 lignes avec le plus grand salaire
top_salaires = df.nlargest(10, "salary")

print("Les 10 plus hauts salaires :")
print(top_salaires[["Team", "salary"]])
