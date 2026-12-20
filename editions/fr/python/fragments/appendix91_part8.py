try:
    prix = int(ligne)
except ValueError as e:
    print("Pas un prix :", e)
finally:
    print("Toujours")
raise ValueError("pas de biscuits négatifs")
assert moyenne([7]) == 7, "une seule note"
