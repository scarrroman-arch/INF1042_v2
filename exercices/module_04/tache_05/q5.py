# Question 5 : échanger deux variables

x = 10
y = 5
print(f"Avant : x = {x}, y = {y}")

# À droite, Python crée le tuple (y, x), donc (5, 10).
# Ensuite il le dépaquette : x reçoit 5 et y reçoit 10.
x, y = y, x

print(f"Après : x = {x}, y = {y}")
