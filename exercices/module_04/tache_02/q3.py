# Question 3 : séparer les valeurs dans bas.txt et haut.txt

try:
    # readlines() donne une liste : chaque élément est une ligne du fichier
    with open("valeurs.txt", "r", encoding="utf-8") as fichier:
        lignes = fichier.readlines()

    nombre_bas = 0
    nombre_haut = 0

    with open("bas.txt", "w", encoding="utf-8") as bas:
        with open("haut.txt", "w", encoding="utf-8") as haut:
            for ligne in lignes:
                valeur = int(ligne.strip())

                # 0 à 49 999 va dans bas.txt, 50 000 à 100 000 va dans haut.txt
                if valeur < 50000:
                    bas.write(f"{valeur}\n")
                    nombre_bas += 1
                else:
                    haut.write(f"{valeur}\n")
                    nombre_haut += 1

    print(f"bas.txt : {nombre_bas} valeurs (0 à 49 999)")
    print(f"haut.txt : {nombre_haut} valeurs (50 000 à 100 000)")

except FileNotFoundError:
    print("Erreur : le fichier valeurs.txt est introuvable. Exécutez q1.py d'abord.")
