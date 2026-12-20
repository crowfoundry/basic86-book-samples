# Les biscuits d'Option : une journée
# entière en demande 3.
biscuits = 20
par_jour = 3
jour = 0

while biscuits >= par_jour:
    biscuits = biscuits - par_jour
    jour = jour + 1
    print(f"Jour {jour} : reste {biscuits}")

print("Il en reste", biscuits,
      "pour le week-end")
