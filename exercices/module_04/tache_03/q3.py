# Question 3 : union, intersection et différence de deux sets

import random

# Deux sets de nombres au hasard entre 1 et 20.
# add() ajoute un élément; un doublon n'est pas ajouté une 2e fois.
A = set()
B = set()
for i in range(8):
    A.add(random.randint(1, 20))
    B.add(random.randint(1, 20))

# sorted() affiche les nombres dans l'ordre (un set n'a pas d'ordre)
print(f"A : {sorted(A)}")
print(f"B : {sorted(B)}")

# | : tous les nombres de A et de B
print(f"Union (A | B) : {sorted(A | B)}")

# & : les nombres qui sont dans A et aussi dans B
print(f"Intersection (A & B) : {sorted(A & B)}")

# - : les nombres de A qui ne sont pas dans B
print(f"Différence (A - B) : {sorted(A - B)}")
