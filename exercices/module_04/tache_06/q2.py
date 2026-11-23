# Question 2 : ajouter et enlever un élément

couleurs = {"rouge", "vert", "bleu"}
print(f"Avant : {couleurs}")

# add() ajoute un élément au set
couleurs.add("jaune")

# discard() enlève l'élément, sans erreur s'il n'est pas dans le set
couleurs.discard("vert")

print(f"Après : {couleurs}")
