# Question 6 : pour chaque équipe, combien de joueurs viennent de chaque pays

import pandas as pd

df = pd.read_csv("basket.csv")

# On groupe par équipe ET par pays.
# size() compte le nombre de joueurs dans chaque groupe.
par_pays = df.groupby(["Team", "country"]).size()

# to_string() affiche toutes les lignes (sinon pandas en cache une partie)
print(par_pays.to_string())
