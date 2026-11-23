# Question 3 : ajouter et modifier une note

notes = {"math": 78, "Français": 85, "science": 91}
print(f"Avant : {notes}")

# La clé "histoire" n'existe pas encore, donc elle est ajoutée
notes["histoire"] = 88

# La clé "math" existe déjà, donc sa valeur est remplacée
notes["math"] = 82

print(f"Après : {notes}")
