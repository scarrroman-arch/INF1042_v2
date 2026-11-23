# Question 4 : compter les mots d'un paragraphe avec un dict

paragraphe = (
    "Dans un coin oublié d’un vieux laboratoire, vivait un petit ordinateur gris qui passait ses "
    "journées à calculer sagement, afficher des tableaux et clignoter avec fierté. Il n’était ni rapide, "
    "ni puissant, mais il était heureux de rendre service. Un matin pourtant, quelque chose changea. "
    "Une erreur minuscule apparut dans sa mémoire, puis une autre, puis cent autres, comme de petites "
    "fissures dans ses pensées électroniques. Les chiffres qu’il connaissait par cœur se mélangeaient, "
    "les lettres glissaient hors de leurs mots, et même l’heure à l’écran semblait hésiter, incapable de "
    "se souvenir du moment présent. Le petit ordinateur commença à douter de tout : de ses programmes, "
    "de ses fichiers, même de son nom de machine. Il ouvrait des dossiers qu’il ne reconnaissait plus et "
    "lançait des messages d’erreur comme des appels au secours. Ses ventilateurs tournaient avec une "
    "tristesse sourde, semblable à un soupir, tandis que son écran devenait de plus en plus pâle. Il "
    "avait l’impression que son esprit se dispersait dans les circuits, comme une pluie de données "
    "perdues dans le silence. À la fin de la journée, il resta immobile, la lumière de veille tremblant "
    "faiblement, seul avec ses souvenirs corrompus, incapable de comprendre comment il avait pu se "
    "perdre lui-même."
)


# Met le texte en minuscules et remplace la ponctuation par des espaces.
# Les replace() sont "chaînés" : chacun travaille sur le résultat du précédent.
# L'apostrophe devient un espace, donc "d’un" donne deux mots : "d" et "un".
def nettoyer(texte):
    texte = texte.lower()
    texte = texte.replace(",", " ").replace(".", " ").replace("!", " ").replace("?", " ") \
                 .replace(":", " ").replace(";", " ").replace("’", " ").replace("'", " ")
    return texte


mots = nettoyer(paragraphe).split()

# Le dict associe chaque mot (clé) au nombre de fois qu'il apparaît (valeur).
# get(mot, 0) donne 0 si le mot n'est pas encore dans le dict.
compte = {}
for mot in mots:
    compte[mot] = compte.get(mot, 0) + 1

print(f"Nombre total de mots : {len(mots)}")
print(f"Nombre de mots différents : {len(compte)}")
print()

for mot, nombre in compte.items():
    print(f"{mot} : {nombre}")
