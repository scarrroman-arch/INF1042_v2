# Question 2 : distance d'un point (x, y) au point (0, 0)

import math


# La fonction reçoit un tuple (x, y) et retourne la distance (Pythagore)
def distance(point):
    x, y = point
    return math.sqrt(x ** 2 + y ** 2)


print(f"Distance de (3, 4) : {distance((3, 4))}")
print(f"Distance de (6, 8) : {distance((6, 8))}")
print(f"Distance de (1, 1) : {distance((1, 1)):.2f}")
