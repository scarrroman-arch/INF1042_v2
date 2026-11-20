# Question 4 : insert, remove et pop

panier = ["pomme", "banane", "orange", "banane"]

# insert() ajoute "kiwi" à l'index 1
panier.insert(1, "kiwi")

# remove() enlève la première "banane".
# On vérifie avec "in" avant, sinon remove() donne une erreur.
if "banane" in panier:
    panier.remove("banane")

# pop() enlève le dernier élément et le donne à la variable "dernier".
# On vérifie que la liste n'est pas vide avant.
dernier = None
if len(panier) > 0:
    dernier = panier.pop()

print(f"Panier : {panier}")
print(f"Dernier : {dernier}")
