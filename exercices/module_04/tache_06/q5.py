# Question 5 : comparer deux groupes d'élèves

eleves_A = {"Mia", "Noah", "Liam", "Zoe"}
eleves_B = {"Zoe", "Emma", "Liam", "Olivier"}

# - : les élèves du groupe A qui ne sont pas dans le groupe B
print(f"Seulement dans le groupe A : {eleves_A - eleves_B}")

# ^ : les élèves qui sont dans un seul des deux groupes (pas dans les deux)
print(f"Dans un seul groupe (différence symétrique) : {eleves_A ^ eleves_B}")
