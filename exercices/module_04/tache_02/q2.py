# Question 2 : trouver le maximum, le minimum et la moyenne des valeurs

try:
    # Les valeurs sont entre 0 et 100000, donc on part des deux extrêmes
    maximum = 0
    minimum = 100000
    total = 0
    nombre_valeurs = 0

    # "r" ouvre le fichier en lecture
    with open("valeurs.txt", "r", encoding="utf-8") as fichier:
        for ligne in fichier:
            # strip() enlève le saut de ligne, int() change le texte en nombre
            valeur = int(ligne.strip())

            if valeur > maximum:
                maximum = valeur
            if valeur < minimum:
                minimum = valeur

            total += valeur
            nombre_valeurs += 1

    if nombre_valeurs > 0:
        moyenne = total / nombre_valeurs
        print(f"Nombre de valeurs : {nombre_valeurs}")
        print(f"Valeur maximale : {maximum}")
        print(f"Valeur minimale : {minimum}")
        print(f"Moyenne : {moyenne:.2f}")
    else:
        print("Le fichier valeurs.txt est vide.")

except FileNotFoundError:
    print("Erreur : le fichier valeurs.txt est introuvable. Exécutez q1.py d'abord.")
