# Question 1 : distance d'un point (x, y) au point (0, 0)

import math


# La fonction retourne un tuple (x, y)
def creer_point(x, y):
    return (x, y)


point = creer_point(3, 4)

# Dépaquetage : x reçoit 3 et y reçoit 4
x, y = point

distance = math.sqrt(x ** 2 + y ** 2)

print(f"Point : {point}")
print(f"Distance au point (0, 0) : {distance}")
