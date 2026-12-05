# Question 6 : les achats d'un magasin de jeux vidéo
# Chaque achat : (client, jeu, plateforme, prix)

achats = [
    ("Liam", "Galaxy Battle", "PC", 59.99),
    ("Emma", "Speed Zone", "PlayStation", 49.99),
    ("Liam", "Pixel Quest", "Switch", 39.99),
    ("Noah", "Galaxy Battle", "PC", 59.99),
    ("Emma", "Sky Builder", "PC", 29.99),
    ("Olivia", "Speed Zone", "Xbox", 54.99),
    ("Liam", "Sky Builder", "PC", 29.99),
    ("Noah", "Pixel Quest", "Switch", 39.99)
]

jeux = set()          # titres uniques
plateformes = set()   # plateformes uniques
total = 0             # argent dépensé en tout
depenses = {}         # client : argent dépensé
ventes = {}           # jeu : nombre d'achats

print("Achats :")
for client, jeu, plateforme, prix in achats:
    print(f"{client} - {jeu} - {plateforme} - {prix} $")

    jeux.add(jeu)
    plateformes.add(plateforme)
    total += prix

    # get(clé, 0) donne 0 si la clé n'existe pas encore
    depenses[client] = depenses.get(client, 0) + prix
    ventes[jeu] = ventes.get(jeu, 0) + 1

# max(dict, key=dict.get) donne la clé avec la plus grande valeur
meilleur_client = max(depenses, key=depenses.get)
meilleur_jeu = max(ventes, key=ventes.get)

print(f"Montant total : {total:.2f} $")
print(f"Dépenses par client : {depenses}")
print(f"Achats par jeu : {ventes}")

print("Achats sur PC :")
for client, jeu, plateforme, prix in achats:
    if plateforme == "PC":
        print(f"{client} - {jeu} - {prix} $")

print("--- Résumé ---")
print(f"Nombre d'achats : {len(achats)}")
print(f"Jeux uniques : {jeux}")
print(f"Plateformes uniques : {plateformes}")
print(f"Meilleur client : {meilleur_client} ({depenses[meilleur_client]:.2f} $)")
print(f"Jeu le plus acheté : {meilleur_jeu} ({ventes[meilleur_jeu]} achats)")
