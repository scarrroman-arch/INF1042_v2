# Question 1 : les notes dans une liste

notes = [78, 85, 92, 67, 85, 74]

print(f"Liste complète : {notes}")
print(f"Première note : {notes[0]}")
print(f"Dernière note : {notes[-1]}")

notes.append(88)      # ajoute 88 à la fin
notes.remove(85)      # enlève le premier 85
print(f"Liste mise à jour : {notes}")

moyenne = sum(notes) / len(notes)

print(f"Total : {sum(notes)}")
print(f"Moyenne : {moyenne:.2f}")
print(f"Note la plus élevée : {max(notes)}")
print(f"Note la plus basse : {min(notes)}")
