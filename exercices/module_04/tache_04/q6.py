# Question 6 : afficher les mots dans l'ordre inverse

phrase = "Le petit ordinateur triste oublia ses rêves et pleura dans le silence."

# split() coupe la phrase à chaque espace et donne une liste de mots
mots = phrase.split()

# reverse() inverse l'ordre des mots dans la liste
mots.reverse()

# join() recolle les mots avec un espace entre chacun
print(" ".join(mots))
