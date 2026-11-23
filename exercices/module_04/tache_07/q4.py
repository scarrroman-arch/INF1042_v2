# Question 4 : parcourir un dictionnaire avec une boucle for

notes = {"math": 78, "Français": 85, "science": 91}

# items() donne chaque paire (clé, valeur) : ici (matière, note)
for matiere, note in notes.items():
    print(f"Matière: {matiere} | Note: {note}")
