# Question 1 : moyenne et valeur la plus fréquente

notes = [12, 15, 9, 18, 15, 12]

# sum() additionne la liste, len() compte les éléments
moyenne = sum(notes) / len(notes)
print(f"Moyenne : {moyenne}")

# count() dit combien de fois une valeur est dans la liste.
# On garde la valeur qui revient le plus souvent.
plus_frequente = notes[0]
nombre_fois = notes.count(notes[0])

for note in notes:
    if notes.count(note) > nombre_fois:
        plus_frequente = note
        nombre_fois = notes.count(note)

print(f"Valeur la plus fréquente : {plus_frequente} ({nombre_fois} fois)")
