# Question 5 : les élèves d'un club scolaire

eleves = [
    {"nom": "Ava", "niveau": 12, "activites": ["programmation", "robotique", "mathématiques"]},
    {"nom": "Lucas", "niveau": 11, "activites": ["robotique", "échecs"]},
    {"nom": "Maya", "niveau": 12, "activites": ["programmation", "échecs", "robotique", "théâtre"]},
    {"nom": "Omar", "niveau": 10, "activites": ["mathématiques"]},
]

print("Noms :")
for eleve in eleves:
    print(eleve["nom"])

print("Élèves de 12e année :")
for eleve in eleves:
    if eleve["niveau"] == 12:
        print(eleve["nom"])

# Un set garde chaque activité une seule fois
activites = set()
for eleve in eleves:
    for activite in eleve["activites"]:
        activites.add(activite)
print(f"Activités offertes : {activites}")

# On garde l'élève qui a le plus d'activités
plus_actif = eleves[0]
for eleve in eleves:
    if len(eleve["activites"]) > len(plus_actif["activites"]):
        plus_actif = eleve
print(f"Élève le plus actif : {plus_actif['nom']}")

robotique = 0
for eleve in eleves:
    if "robotique" in eleve["activites"]:
        robotique += 1
print(f"Élèves en robotique : {robotique}")
