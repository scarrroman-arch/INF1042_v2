# Question 3 : slices

n = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

# [::2] prend un élément sur deux, en commençant à l'index 0
pairs = n[::2]

# [::-1] lit la liste de la fin vers le début
inverse = n[::-1]

print(f"Pairs : {pairs}")
print(f"Inverse : {inverse}")
