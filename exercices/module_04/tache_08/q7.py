# Question 7 (défi) : coût de chaque point marqué

import pandas as pd

df = pd.read_csv("basket.csv")

# Total de points = points par match x matchs joués
df["total_points"] = df["ppg"] * df["games played"]

# Un joueur qui n'a joué aucun match a 0 point.
# On l'enlève, sinon on diviserait par 0.
joueurs = df[df["total_points"] > 0].copy()

# Coût d'un point = salaire / total de points
joueurs["cout_par_point"] = (joueurs["salary"] / joueurs["total_points"]).round(2)

# Les 5 joueurs dont chaque point coûte le plus cher
plus_chers = joueurs.nlargest(5, "cout_par_point")

print(f"Joueurs sans match (enlevés) : {len(df) - len(joueurs)}")
print("Les 5 points les plus chers :")
# to_string() affiche toutes les colonnes (sinon pandas en cache avec "...")
print(plus_chers[["Player", "Team", "salary", "total_points", "cout_par_point"]].to_string())
