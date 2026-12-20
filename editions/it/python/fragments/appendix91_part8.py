try:
    prezzo = int(riga)
except ValueError as e:
    print("Non è un prezzo:", e)
finally:
    print("Sempre")
raise ValueError("niente biscotti negativi")
assert media([7]) == 7, "un voto solo"
