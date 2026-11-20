# Question 6 : analyse des résultats d'un tournoi

matchs = (
    ("Tigres", "Lynx", 25, 18),
    ("Aigles", "Panthères", 22, 25),
    ("Tigres", "Panthères", 25, 23),
    ("Lynx", "Aigles", 19, 25),
    ("Tigres", "Aigles", 21, 25),
    ("Lynx", "Panthères", 25, 20),
)


# La fonction retourne un tuple de 4 valeurs :
# (gagnant, perdant, score du gagnant, score du perdant)
def resultat_match(match):
    equipe1, equipe2, score1, score2 = match
    if score1 > score2:
        return (equipe1, equipe2, score1, score2)
    else:
        return (equipe2, equipe1, score2, score1)


# Liste des équipes, sans doublon
equipes = []
for match in matchs:
    equipe1, equipe2, score1, score2 = match
    if equipe1 not in equipes:
        equipes.append(equipe1)
    if equipe2 not in equipes:
        equipes.append(equipe2)

# Une case par équipe, dans le même ordre que la liste equipes
victoires = [0] * len(equipes)
defaites = [0] * len(equipes)
points = [0] * len(equipes)

# 1) Le gagnant de chaque match
print("Résultats des matchs :")
for match in matchs:
    equipe1, equipe2, score1, score2 = match
    gagnant, perdant, score_gagnant, score_perdant = resultat_match(match)

    print(f"Les {gagnant} ont battu les {perdant} par {score_gagnant} à {score_perdant}.")

    # index() donne la case de l'équipe dans les listes
    victoires[equipes.index(gagnant)] += 1
    defaites[equipes.index(perdant)] += 1
    points[equipes.index(equipe1)] += score1
    points[equipes.index(equipe2)] += score2

# 2) Le nombre de victoires de chaque équipe
print()
print("Victoires :")
for i in range(len(equipes)):
    print(f"{equipes[i]} : {victoires[i]}")

# 3) L'équipe (ou les équipes) avec le plus de victoires
plus_victoires = max(victoires)
meilleures = []
for i in range(len(equipes)):
    if victoires[i] == plus_victoires:
        meilleures.append(equipes[i])
print(f"Plus de victoires : {' et '.join(meilleures)} ({plus_victoires} victoires)")

# 4) Le total de points de chaque équipe
print()
print("Points marqués :")
for i in range(len(equipes)):
    print(f"{equipes[i]} : {points[i]} points")

# 5) L'équipe (ou les équipes) avec le plus de points
plus_points = max(points)
meilleures = []
for i in range(len(equipes)):
    if points[i] == plus_points:
        meilleures.append(equipes[i])
print(f"Plus de points : {' et '.join(meilleures)} ({plus_points} points)")

# 6) Le bilan de chaque équipe
print()
print("Bilan du tournoi :")
for i in range(len(equipes)):
    if victoires[i] > defaites[i]:
        bilan = "plus de victoires que de défaites"
    elif victoires[i] == defaites[i]:
        bilan = "autant de victoires que de défaites"
    else:
        bilan = "plus de défaites que de victoires"
    print(f"Les {equipes[i]} ont terminé avec {bilan} ({victoires[i]} V, {defaites[i]} D).")
