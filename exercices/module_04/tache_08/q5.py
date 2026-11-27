# Question 5 : moyenne, maximum et minimum du salaire par position

import pandas as pd

df = pd.read_csv("basket.csv")

# groupby("position") fait un groupe par position.
# agg() calcule la moyenne, le max et le min du salaire dans chaque groupe.
stats = df.groupby("position")["salary"].agg(["mean", "max", "min"]).round(2)

print("Salaire par position :")
print(stats)
